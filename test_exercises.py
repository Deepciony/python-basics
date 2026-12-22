"""Run with: python -m unittest"""
import subprocess
import sys
import unittest
from pathlib import Path

from exercises.more_or_less import is_correct
from exercises.pok_deng import play
from exercises.recursion import depreciate, power_tower

EXERCISES = Path(__file__).parent / "exercises"


def run(script, *answers):
    result = subprocess.run(
        [sys.executable, "-X", "utf8", EXERCISES / script],
        input="\n".join(answers) + "\n", capture_output=True, encoding="utf-8", timeout=20,
    )
    if result.returncode:
        raise AssertionError(result.stderr)
    return result.stdout


class Exercises(unittest.TestCase):
    def test_scripts(self):
        cases = [
            ("add_numbers.py", ["2", "3"], "5"),
            ("baht_to_yen.py", ["4", "100"], "400"),
            ("book_promotion.py", ["200", "300", "100"], "Real Price:500"),
            ("discount.py", ["10000", "y"], "Net money: 8000"),
            ("gold.py", ["10", "8", "2"], "Buy money = 16"),
            ("gpa_cli.py", ["3", "4", "3", "3", "3", "2"], "GPA=3.0"),
            ("grade.py", ["75"], "B"),
            ("high_low_dice.py", ["H", "1"], "The points is"),
            ("loan.py", ["1000", "10"], "120.0"),
            ("subject_scores.py", ["OS", "DB", "end", "80", "60"], "70.00"),
            ("total_points.py", ["1"] * 9, "วิชาDSได้คะแนนรวม=3"),
            ("pok_deng.py", ["N"], "Dealer cards"),
            ("more_or_less.py", ["M"] * 5, "รอบ คุณ"),
            ("food_menu_collections.py",
             ["แกงส้ม", "ผัดไทย", "1", "2", "ข้าวต้ม", "แกงส้ม", "ผัดไทย", "50", "1", "Science", "0", "2", "Science"],
             "You are studying at KU Sriracha"),
        ]
        for script, answers, expected in cases:
            with self.subTest(script):
                self.assertIn(expected, run(script, *answers))

    def test_logic(self):
        self.assertEqual(play([9, 9], [2, 5]), "Player wins!!")
        self.assertEqual(play([5, 5], [1, 10]), "Dealer wins!!")
        self.assertEqual(play([3, 4], [7, 10]), "Draw!!")
        self.assertTrue(is_correct(3, 9, "M"))
        self.assertFalse(is_correct(3, 9, "L"))
        self.assertEqual(power_tower(3), 9)
        self.assertAlmostEqual(depreciate(100, 0.10, 2), 81)


if __name__ == "__main__":
    unittest.main()
