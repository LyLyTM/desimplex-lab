"""In 6 bảng census cho abstract DeSimplex (arXiv:2612.47515)."""
from fractions import Fraction

from desimplex_lab import (
    REDUCTION_LO, REDUCTION_HI, TIME_CUT_LO, TIME_CUT_HI,
    remaining_rate, absolute_reduction_pp, zero_event_upper_bound,
    mean_bounds_from_range, composite_reduction, time_factor,
    throughput_factor, expected_time_per_success,
    sample_size_two_proportions,
)


def pct(fr: Fraction) -> str:
    return f"{float(fr) * 100:.2f}%"


print("Bang 1: Giam tuong doi 86-100% khong neo baseline (ti le su kien)")
print(f"{'baseline':>10} {'con lai @-86%':>14} {'giam tuyet doi':>15} {'con lai @-100%':>15}")
for base in (Fraction(1, 100), Fraction(5, 100), Fraction(10, 100),
             Fraction(25, 100), Fraction(50, 100)):
    print(f"{pct(base):>10} {pct(remaining_rate(base, REDUCTION_LO)):>14} "
          f"{float(absolute_reduction_pp(base, REDUCTION_LO)) * 100:>13.2f}pp "
          f"{pct(remaining_rate(base, REDUCTION_HI)):>15}")

print("\nBang 2: Dau 100% = 0 su kien quan sat; can tren 95% cua ti le that theo n")
for n in (5, 10, 20, 30, 50, 100, 300):
    print(f"n={n:>4}: 0/{n} van tuong thich ti le that toi "
          f"{zero_event_upper_bound(n) * 100:.2f}% (rule of three ~{300 / n:.2f}%)")

print("\nBang 3: Khoang [min, max] chi chan mean qua k o (3 domain x sim/hardware)")
for k in (3, 6):
    lo, hi = mean_bounds_from_range(REDUCTION_LO, REDUCTION_HI, k)
    tlo, thi = mean_bounds_from_range(TIME_CUT_LO, TIME_CUT_HI, k)
    print(f"k={k}: mean giam su kien trong [{pct(lo)}, {pct(hi)}]; "
          f"mean cat thoi gian trong [{pct(tlo)}, {pct(thi)}]")

print("\nBang 4: Endpoint gop (va cham HOAC can thiep) co the do can thiep ganh")
for cb, ib, ca, ia in ((10, 90, 10, 4), (5, 95, 10, 4), (50, 50, 7, 7)):
    print(f"va cham {cb}->{ca}, can thiep {ib}->{ia}: gop giam "
          f"{pct(composite_reduction(cb, ib, ca, ia))}")

print("\nBang 5: Thoi gian ngan hon 12-51% chi tren successful trials, vs stack")
for cut in (TIME_CUT_LO, TIME_CUT_HI):
    print(f"cat {pct(cut)}: con {pct(time_factor(cut))} thoi gian, "
          f"thong luong x{float(throughput_factor(cut)):.3f} neu success 100%")
stack = expected_time_per_success(Fraction(100), Fraction(90, 100), Fraction(100))
for p in (Fraction(90, 100), Fraction(70, 100), Fraction(40, 100)):
    d = expected_time_per_success(Fraction(49), p, Fraction(100))
    print(f"DeSimplex T_s=49 success {pct(p)}: {float(d):.1f}/thanh cong "
          f"vs stack {float(stack):.1f} (T_s=100, success 90%)")

print("\nBang 6: n moi phia (z=1,96, xap xi chuan) de tach muc giam tuong doi 86%")
for base in (0.50, 0.25, 0.10, 0.05, 0.02):
    n = sample_size_two_proportions(base, base * 0.14)
    print(f"baseline {base * 100:.0f}% -> {base * 14:.2f}%: n ~ {n:.1f}/phia")
