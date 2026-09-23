from __future__ import annotations

import math
import random
import re
import unittest

from question_generator import DIVISORS, TYPE_META, generate_question


class RuleAlignmentTests(unittest.TestCase):
    def setUp(self) -> None:
        self.rng = random.Random(20260922)

    def samples(self, kind: str, count: int = 500):
        return [generate_question(kind, self.rng) for _ in range(count)]

    def test_three_digit_square(self):
        for q in self.samples("square3"):
            number = int(re.fullmatch(r"(\d{3})² = \?", q["prompt"]).group(1))
            self.assertEqual(int(q["answer"]), number**2)

    def test_sum_of_two_two_digit_squares(self):
        for q in self.samples("sum_squares"):
            match = re.fullmatch(r"(\d{2})² \+ (\d{2})² = \?", q["prompt"])
            a, b = map(int, match.groups())
            self.assertEqual(int(q["answer"]), a*a + b*b)

    def test_nikhilam_uses_three_positive_deviations_up_to_ten(self):
        for q in self.samples("nikhilam3"):
            values = list(map(int, re.findall(r"\d+", q["prompt"])))
            self.assertEqual(len(values), 3)
            self.assertTrue(all(1001 <= n <= 1010 for n in values))
            self.assertEqual(int(q["answer"]), math.prod(values))

    def test_urdhva_has_three_two_digit_numbers_with_every_digit_at_most_five(self):
        for q in self.samples("triple2"):
            values = list(map(int, re.findall(r"\d+", q["prompt"])))
            self.assertEqual(len(values), 3)
            self.assertTrue(all(10 <= n <= 55 for n in values))
            self.assertTrue(all(all(int(digit) <= 5 for digit in str(n)) for n in values))
            self.assertEqual(int(q["answer"]), math.prod(values))

    def test_algebra_binomial_coefficients_and_constants_do_not_exceed_five(self):
        for q in self.samples("algebra"):
            terms = re.findall(r"\((\d*)x ([+-]) (\d+)\)", q["prompt"])
            self.assertEqual(len(terms), 4)
            pairs = [(int(a or 1), int(b) * (-1 if sign == "-" else 1)) for a, sign, b in terms]
            self.assertTrue(all(1 <= a <= 5 and 1 <= abs(b) <= 5 for a, b in pairs))
            (a,b),(c,d),(e,f),(g,h) = pairs
            expected = (a*c + e*g, a*d + b*c + e*h + f*g, b*d + f*h)
            answer = re.fullmatch(r"(-?\d+)x\^2 ([+-]) (\d+)x ([+-]) (\d+)", q["answer"])
            self.assertIsNotNone(answer)
            coefficients = (int(answer[1]), int(answer[3]) * (1 if answer[2] == "+" else -1), int(answer[5]) * (1 if answer[4] == "+" else -1))
            self.assertEqual(coefficients, expected)
            self.assertEqual(q["answer_mode"], "polynomial")

    def test_divisibility_uses_six_digits_allowed_divisors_and_final_number(self):
        for q in self.samples("divisibility"):
            number, divisor = map(int, re.findall(r"\d+", q["prompt"]))
            self.assertTrue(100000 <= number <= 999999)
            self.assertIn(divisor, DIVISORS)
            osculator = (divisor + 1) // 10
            final_number = number
            while final_number >= 100:
                final_number = final_number // 10 + osculator * (final_number % 10)
            decision = "विभाज्य" if final_number % divisor == 0 else "अविभाज्य"
            self.assertEqual(q["answer"], f"{final_number},{decision}")
            self.assertEqual(q["answer_mode"], "verdict")
            self.assertEqual(number % divisor == 0, final_number % divisor == 0)
            self.assertIn(f"अंतिम संख्या {final_number}", q["display_answer"])

    def test_written_four_by_four_multiplication(self):
        for q in self.samples("multiply4"):
            a, b = map(int, re.findall(r"\d{4}", q["prompt"]))
            self.assertEqual(int(q["answer"]), a*b)

    def test_written_square_root_is_six_digit_non_square_to_two_decimals(self):
        for q in self.samples("sqrt6"):
            number = int(re.search(r"\d{6}", q["prompt"]).group())
            self.assertNotEqual(math.isqrt(number)**2, number)
            self.assertRegex(q["answer"], r"^\d+\.\d{2}$")
            self.assertEqual(q["answer"], f"{math.sqrt(number):.2f}")

    def test_dhvajanka_division_has_six_digit_dividend_two_digit_divisor_and_flag_above_five(self):
        for q in self.samples("division"):
            dividend, divisor = map(int, re.findall(r"\d+", q["prompt"]))
            self.assertTrue(100000 <= dividend <= 999999)
            self.assertTrue(10 <= divisor <= 99)
            self.assertGreater(divisor % 10, 5)
            self.assertRegex(q["answer"], r"^\d+\.\d{2}$")
            self.assertEqual(q["answer"], f"{dividend/divisor:.2f}")

    def test_all_question_types_keep_official_time_limits(self):
        for kind, (_label, seconds, answer_mode) in TYPE_META.items():
            q = generate_question(kind, self.rng)
            self.assertEqual(q["time_limit"], seconds)
            self.assertEqual(q["answer_mode"], answer_mode)


if __name__ == "__main__":
    unittest.main()
