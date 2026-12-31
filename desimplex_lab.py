"""Census các tuyên bố định lượng trong abstract DeSimplex (arXiv:2612.47515).

Abstract (Tao/Kim/Zeng/Ogawa/Che/Wang/Wang/Hovakimyan, nộp 30/12/2026):
- Giảm tỉ lệ va chạm HOẶC can thiệp an toàn bay bên ngoài 86-100% so với
  learned policy đơn lẻ (mô phỏng + phần cứng: ground/aerial/manipulation).
- Mean completion time trên successful trials ngắn hơn 12-51% so với
  uncertainty-aware stack đơn lẻ.
Abstract không in: tỉ lệ tuyệt đối hai phía, n trial, ánh xạ đầu khoảng
ứng domain/sim-hardware nào, giá trị prescribed collision-risk bound,
success rate, thời gian so với learned policy, va chạm so với stack,
median/độ phân tán, CI.

Mọi phép tính dùng Fraction để chính xác tuyệt đối; phần thống kê
(rule of three, cỡ mẫu) dùng float và ghi rõ là xấp xỉ.
"""
from fractions import Fraction
import math

REDUCTION_LO = Fraction(86, 100)   # giảm va chạm/can thiệp: đầu thấp
REDUCTION_HI = Fraction(100, 100)  # đầu cao = 0 sự kiện quan sát được
TIME_CUT_LO = Fraction(12, 100)    # thời gian ngắn hơn: đầu thấp
TIME_CUT_HI = Fraction(51, 100)    # đầu cao


def remaining_rate(baseline_rate: Fraction, reduction: Fraction) -> Fraction:
    """Tỉ lệ sự kiện còn lại sau khi giảm tương đối `reduction`."""
    return baseline_rate * (1 - reduction)


def absolute_reduction_pp(baseline_rate: Fraction, reduction: Fraction) -> Fraction:
    """Mức giảm tuyệt đối (điểm phần trăm nếu baseline tính theo tỉ lệ)."""
    return baseline_rate * reduction


def zero_event_upper_bound(n: int, alpha: float = 0.05) -> float:
    """Cận trên một phía (1-alpha) cho tỉ lệ thật khi quan sát 0/n sự kiện.

    Giải (1-p)^n = alpha  =>  p = 1 - alpha^(1/n). Xấp xỉ rule of three: 3/n.
    """
    if n <= 0:
        raise ValueError("n phai duong")
    return 1.0 - alpha ** (1.0 / n)


def mean_bounds_from_range(lo: Fraction, hi: Fraction, k: int):
    """Khoảng [min, max] có thể của mean qua k ô khi chỉ biết min=lo, max=hi.

    Một ô đạt lo, một ô đạt hi, k-2 ô còn lại nằm trong [lo, hi].
    """
    if k < 2:
        raise ValueError("can it nhat 2 o de co khoang")
    mean_min = (lo * (k - 1) + hi) / k
    mean_max = (lo + hi * (k - 1)) / k
    return mean_min, mean_max


def composite_reduction(coll_before, interv_before, coll_after, interv_after):
    """Giảm tương đối của endpoint gộp (va chạm HOẶC can thiệp), giả định rời nhau."""
    before = coll_before + interv_before
    after = coll_after + interv_after
    return 1 - Fraction(after, before)


def time_factor(cut: Fraction) -> Fraction:
    """Hệ số thời gian còn lại khi ngắn hơn `cut`."""
    return 1 - cut


def throughput_factor(cut: Fraction) -> Fraction:
    """Hệ số thông lượng (trial/giờ) tương ứng nếu mọi trial đều thành công."""
    return 1 / (1 - cut)


def expected_time_per_success(mean_time_success: Fraction, success_rate: Fraction,
                              mean_time_failure: Fraction = Fraction(0)) -> Fraction:
    """Thời gian kỳ vọng cho mỗi thành công, tính cả trial thất bại.

    E[T moi trial] / p_success, với E[T] = p*T_s + (1-p)*T_f.
    Abstract chỉ báo T_s (successful trials), không báo p hay T_f.
    """
    expected = success_rate * mean_time_success + (1 - success_rate) * mean_time_failure
    return expected / success_rate


def sample_size_two_proportions(p1: float, p2: float, z: float = 1.96) -> float:
    """n mỗi phía (xấp xỉ chuẩn, không hiệu chỉnh liên tục) để tách p1 khỏi p2."""
    if p1 == p2:
        return math.inf
    var = p1 * (1 - p1) + p2 * (1 - p2)
    return z * z * var / (p1 - p2) ** 2


def rounding_interval_percent(reported_int: int):
    """Khoảng giá trị thật (%) làm tròn thành số nguyên đã báo."""
    return Fraction(2 * reported_int - 1, 2), Fraction(2 * reported_int + 1, 2)
