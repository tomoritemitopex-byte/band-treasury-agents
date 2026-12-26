"""Unit tests for shared treasury analysis tools."""
from __future__ import annotations

import math
import unittest

from shared.tools import (
    compute_box_cox,
    compute_geometric_mean,
    compute_ols_regression,
    compute_percent_change,
    compute_sum,
    extract_table_by_label,
    find_tables_in_file,
    find_value_in_table,
    format_verify,
    verify_answer,
)

TABLE_TEXT = """Financial Summary
| Metric | 2023 | 2024 |
| Revenue | 100 | 120 |
| Profit | 20 | 30 |

Notes follow.
"""


class TestMathTools(unittest.TestCase):
    def test_geometric_mean(self):
        self.assertAlmostEqual(compute_geometric_mean([4, 9]), 6.0)
        self.assertAlmostEqual(compute_geometric_mean([2, 2, 2]), 2.0)

    def test_geometric_mean_rejects_empty_and_non_positive(self):
        with self.assertRaises(ValueError):
            compute_geometric_mean([])
        with self.assertRaises(ValueError):
            compute_geometric_mean([1, 0])
        with self.assertRaises(ValueError):
            compute_geometric_mean([-4, 9])

    def test_percent_change(self):
        self.assertAlmostEqual(compute_percent_change(100, 110), 10.0)
        self.assertAlmostEqual(compute_percent_change(100, 50), -50.0)
        with self.assertRaises(ValueError):
            compute_percent_change(0, 10)

    def test_ols_regression_on_perfect_line(self):
        fit = compute_ols_regression([1, 2, 3], [3, 5, 7])
        self.assertAlmostEqual(fit["slope"], 2.0)
        self.assertAlmostEqual(fit["intercept"], 1.0)
        self.assertAlmostEqual(fit["r_squared"], 1.0)

    def test_ols_regression_rejects_bad_input(self):
        with self.assertRaises(ValueError):
            compute_ols_regression([1], [2])
        with self.assertRaises(ValueError):
            compute_ols_regression([1, 2], [1])

    def test_box_cox(self):
        self.assertAlmostEqual(compute_box_cox([1.0], 0.0)[0], 0.0)
        self.assertAlmostEqual(compute_box_cox([math.e], 0.0)[0], 1.0)
        self.assertEqual(compute_box_cox([5.0], 1.0), [4.0])
        self.assertAlmostEqual(compute_box_cox([4.0], 0.5)[0], 2.0)

    def test_compute_sum(self):
        self.assertEqual(compute_sum([1, 2, 3]), 6)
        self.assertEqual(compute_sum([]), 0)


class TestTableTools(unittest.TestCase):
    def test_extract_table_by_label(self):
        table = extract_table_by_label(TABLE_TEXT, "Financial Summary")
        self.assertIsNotNone(table)
        self.assertIn("| Revenue | 100 | 120 |", table)
        self.assertNotIn("Notes follow", table)
        self.assertIsNone(extract_table_by_label(TABLE_TEXT, "Missing"))

    def test_find_value_in_table(self):
        self.assertEqual(find_value_in_table(TABLE_TEXT, "Revenue", "2024"), "120")
        self.assertEqual(find_value_in_table(TABLE_TEXT, "Profit", "2023"), "20")
        self.assertIsNone(find_value_in_table(TABLE_TEXT, "Missing", "2024"))

    def test_find_tables_in_file(self):
        tables = find_tables_in_file(TABLE_TEXT)
        self.assertEqual(len(tables), 1)
        self.assertEqual(tables[0]["header"], ["Metric", "2023", "2024"])
        self.assertEqual(tables[0]["rows"], 2)

    def test_find_tables_in_file_none(self):
        self.assertEqual(find_tables_in_file("just prose\nno pipes"), [])


class TestVerifyAnswer(unittest.TestCase):
    def test_clean_single_number_is_valid(self):
        r = verify_answer("42", "what is 6*7?")
        self.assertTrue(r["valid"])
        self.assertEqual(r["num_count"], 1)
        self.assertEqual(r["numbers"], [42.0])

    def test_multiline_rejected(self):
        r = verify_answer("line one\nline two", "q")
        self.assertFalse(r["valid"])
        self.assertTrue(any("Multiple lines" in i for i in r["issues"]))

    def test_too_long_rejected(self):
        r = verify_answer("x" * 251, "q")
        self.assertFalse(r["valid"])
        self.assertTrue(any("Too long" in i for i in r["issues"]))

    def test_unbalanced_brackets_rejected(self):
        r = verify_answer("(1 + 2", "q")
        self.assertFalse(r["valid"])
        self.assertTrue(any("Unbalanced" in i for i in r["issues"]))

    def test_negative_and_decimal_numbers(self):
        r = verify_answer("-3.5", "q")
        self.assertEqual(r["numbers"], [-3.5])


class TestFormatVerify(unittest.TestCase):
    def test_single_line_with_balanced_brackets(self):
        f = format_verify("(1 + 2) = 3")
        self.assertTrue(f["brackets_balanced"])
        self.assertTrue(f["is_single_line"])
        self.assertFalse(f["has_prose"])

    def test_prose_detection_and_failures(self):
        g = format_verify("The quick brown fox jumps\nover (lazy")
        self.assertTrue(g["has_prose"])
        self.assertFalse(g["brackets_balanced"])
        self.assertFalse(g["is_single_line"])
