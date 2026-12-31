"""Test cho desimplex_lab — mọi số đều suy ra từ abstract arXiv:2612.47515."""
from fractions import Fraction
import math
import unittest

from desimplex_lab import (
    REDUCTION_LO, REDUCTION_HI, TIME_CUT_LO, TIME_CUT_HI,
    remaining_rate, absolute_reduction_pp, zero_event_upper_bound,
    mean_bounds_from_range, composite_reduction, time_factor,
    throughput_factor, expected_time_per_success,
    sample_size_two_proportions, rounding_interval_percent,
)


class TestRemainingRate(unittest.TestCase):
    def test_headline_remaining(self):
        # Giảm 86% còn 14% của baseline; giảm 100% còn 0.
        self.assertEqual(remaining_rate(Fraction(1), REDUCTION_LO), Fraction(14, 100))
        self.assertEqual(remaining_rate(Fraction(1), REDUCTION_HI), Fraction(0))

    def test_absolute_depends_on_baseline(self):
        # Baseline 1% -> giảm tuyệt đối 0,86 điểm; baseline 50% -> 43 điểm.
        self.assertEqual(absolute_reduction_pp(Fraction(1, 100), REDUCTION_LO),
                         Fraction(86, 10000))
        self.assertEqual(absolute_reduction_pp(Fraction(50, 100), REDUCTION_LO),
                         Fraction(43, 100))

    def test_weak_baseline_still_loses(self):
        # Policy yếu va chạm 50%, giảm 86% còn 7% — vẫn tệ hơn policy mạnh
        # va chạm 5% không cần giám sát. Abstract không in baseline.
        self.assertEqual(remaining_rate(Fraction(50, 100), REDUCTION_LO), Fraction(7, 100))
        self.assertGreater(remaining_rate(Fraction(50, 100), REDUCTION_LO), Fraction(5, 100))


class TestZeroEvents(unittest.TestCase):
    def test_rule_of_three_scale(self):
        # 0 sự kiện trong n trial vẫn tương thích tỉ lệ thật đáng kể khi n nhỏ.
        self.assertAlmostEqual(zero_event_upper_bound(10), 0.2589, places=3)
        self.assertAlmostEqual(zero_event_upper_bound(30), 0.0950, places=3)
        self.assertAlmostEqual(zero_event_upper_bound(100), 0.0295, places=3)

    def test_zero_is_not_zero_risk(self):
        for n in (5, 10, 20, 50):
            self.assertGreater(zero_event_upper_bound(n), 0.0)


class TestRangeMean(unittest.TestCase):
    def test_six_cells(self):
        # 3 domain x {sim, hardware} = tối đa 6 ô; chỉ biết min 86, max 100.
        lo, hi = mean_bounds_from_range(REDUCTION_LO, REDUCTION_HI, 6)
        self.assertEqual(lo, Fraction(530, 600))   # 88,33%
        self.assertEqual(hi, Fraction(586, 600))   # 97,67%

    def test_time_range_mean(self):
        lo, hi = mean_bounds_from_range(TIME_CUT_LO, TIME_CUT_HI, 6)
        self.assertEqual(lo, Fraction(111, 600))   # 18,5%
        self.assertEqual(hi, Fraction(267, 600))   # 44,5%


class TestCompositeEndpoint(unittest.TestCase):
    def test_interventions_can_carry_headline(self):
        # Trước: 10 va chạm + 90 can thiệp. Sau: 10 va chạm + 4 can thiệp.
        # Endpoint gộp giảm đúng 86% trong khi va chạm không đổi.
        self.assertEqual(composite_reduction(10, 90, 10, 4), Fraction(86, 100))

    def test_collisions_can_worsen(self):
        # Va chạm tăng gấp đôi 5->10, can thiệp 95->4: gộp vẫn giảm 86%.
        self.assertEqual(composite_reduction(5, 95, 10, 4), Fraction(86, 100))


class TestTime(unittest.TestCase):
    def test_factors(self):
        self.assertEqual(time_factor(TIME_CUT_LO), Fraction(88, 100))
        self.assertEqual(time_factor(TIME_CUT_HI), Fraction(49, 100))
        self.assertEqual(throughput_factor(TIME_CUT_HI), Fraction(100, 49))

    def test_conditioning_on_success(self):
        # Stack: T_s=100, success 90%, T_f=100 -> 111,1/thành công.
        # DeSimplex: T_s=49 (ngắn hơn 51%) nhưng success 40%, T_f=100
        # -> (0,4*49+0,6*100)/0,4 = 199/thành công: chậm hơn dù headline đẹp.
        stack = expected_time_per_success(Fraction(100), Fraction(90, 100), Fraction(100))
        desimplex = expected_time_per_success(Fraction(49), Fraction(40, 100), Fraction(100))
        self.assertEqual(stack, Fraction(1000, 9))
        self.assertEqual(desimplex, Fraction(199))
        self.assertGreater(desimplex, stack)


class TestSampleSize(unittest.TestCase):
    def test_rare_baseline_needs_huge_n(self):
        # Giảm tương đối 86%: baseline 50%->7% cần n nhỏ; 2%->0,28% cần n lớn.
        n_common = sample_size_two_proportions(0.50, 0.07)
        n_rare = sample_size_two_proportions(0.02, 0.0028)
        self.assertLess(n_common, 20)
        self.assertGreater(n_rare, 250)

    def test_rounding(self):
        lo, hi = rounding_interval_percent(86)
        self.assertEqual((lo, hi), (Fraction(171, 2), Fraction(173, 2)))
        lo, hi = rounding_interval_percent(12)
        self.assertEqual((lo, hi), (Fraction(23, 2), Fraction(25, 2)))


if __name__ == "__main__":
    unittest.main()
