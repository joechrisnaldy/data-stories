"""Tests for profile_data.py's input rules. Run from the post folder: python3 -m unittest test_profile"""
import unittest

import pandas as pd

from profile_data import (RISE_PP, codes, dropped_with_reasons, inputs, mean_hours_actually_worked, other_age_range,
                          plausible_employment, to_wb_codes)


def hours(rows: list) -> pd.DataFrame:
    return pd.DataFrame(rows, columns=["ref_area", "source", "time", "hours", "hours_note"])


def emp(rows: list) -> pd.DataFrame:
    return pd.DataFrame(rows, columns=["ref_area", "source", "time", "emp_ratio", "emp_note"])


class CodesTest(unittest.TestCase):
    def test_note_codes_split_on_underscores(self):
        self.assertEqual(codes("T8:128_T33:394"), ["T8:128", "T33:394"])
        self.assertEqual(codes(float("nan")), [])


class AgeRangeTest(unittest.TestCase):
    def test_minimum_and_maximum_age_notes_mark_another_age_range(self):
        self.assertTrue(other_age_range("R1:3513_T3:240"))
        self.assertTrue(other_age_range("R1:3513_T2:85"))
        self.assertFalse(other_age_range("S3:11"))
        self.assertFalse(other_age_range(float("nan")))


class KosovoTest(unittest.TestCase):
    def test_ilostat_kosovo_takes_the_world_bank_code(self):
        d = to_wb_codes(pd.DataFrame({"ref_area": ["KOS", "KAZ", "XKX"]}))
        self.assertEqual(list(d["ref_area"]), ["XKX", "KAZ", "XKX"])

    def test_the_loaded_inputs_carry_the_world_bank_code(self):
        for d in inputs():
            self.assertNotIn("KOS", set(d["ref_area"]))
            self.assertIn("XKX", set(d["ref_area"]))


class DroppedTest(unittest.TestCase):
    def test_each_country_gets_the_reason_of_the_stage_that_lost_it(self):
        frame = lambda codes_: pd.DataFrame({"ref_area": codes_})  # noqa: E731
        stages = [("", frame(["A", "B", "C"])), ("first", frame(["A", "B"])), ("second", frame(["A"]))]
        self.assertEqual(dropped_with_reasons(stages), [{"code": "C", "reason": "first"}, {"code": "B", "reason": "second"}])


class HoursTest(unittest.TestCase):
    def test_usual_hours_and_medians_are_left_out(self):
        h = hours([("SGP", "BA:1", 2019, 44.7, "T33:394"), ("MAC", "BA:2", 2016, 46.0, "T8:128_T33:394"),
                   ("MAC", "BA:2", 2015, 46.0, "T8:128"), ("KOS", "BA:3", 2024, 42.25, "T11:142"),
                   ("SGP", "BA:1", 2020, 42.6, float("nan")), ("CUW", "BA:4", 2018, 38.0, "T8:252"),
                   ("ARM", "BA:5", 2017, 41.0, "T8:6262_T11:142")])
        kept = mean_hours_actually_worked(h)
        self.assertEqual(sorted(zip(kept["ref_area"], kept["time"])),
                         [("ARM", 2017), ("CUW", 2018), ("KOS", 2024), ("SGP", 2020)])


class EmploymentTest(unittest.TestCase):
    def test_an_unexplained_rise_is_skipped(self):
        e = emp([("KAZ", "BA:9", 2017, 66.3, float("nan")), ("KAZ", "BA:9", 2020, 65.9, float("nan")),
                 ("KAZ", "BA:9", 2022, 95.1, "I20:4077")])
        self.assertEqual(sorted(plausible_employment(e)["time"]), [2017, 2020])

    def test_a_rise_over_the_limit_is_kept_only_with_a_break_in_series(self):
        noted = emp([("WSM", "BA:8", 2012, 29.4, float("nan")), ("WSM", "BA:8", 2017, 50.0, "I11:264")])
        self.assertEqual(len(plausible_employment(noted)), 2)
        unnoted = emp([("WSM", "BA:8", 2012, 29.4, float("nan")), ("WSM", "BA:8", 2017, 50.0, float("nan"))])
        self.assertEqual(list(plausible_employment(unnoted)["time"]), [2012])

    def test_a_rise_just_over_the_limit_is_skipped(self):
        e = emp([("CCC", "BA:5", 2015, 50.0, float("nan")), ("CCC", "BA:5", 2016, 50.1 + RISE_PP, float("nan"))])
        self.assertEqual(list(plausible_employment(e)["time"]), [2015])

    def test_falls_and_rises_up_to_the_limit_are_kept(self):
        e = emp([("TLS", "BA:7", 2016, 63.9, float("nan")), ("TLS", "BA:7", 2021, 33.8, float("nan")),
                 ("AAA", "BA:6", 2015, 50.0, float("nan")), ("AAA", "BA:6", 2016, 50.0 + RISE_PP, float("nan"))])
        self.assertEqual(len(plausible_employment(e)), 4)

    def test_a_rise_is_measured_within_one_survey(self):
        e = emp([("BBB", "BA:1", 2015, 40.0, float("nan")), ("BBB", "BA:2", 2016, 70.0, float("nan"))])
        self.assertEqual(len(plausible_employment(e)), 2)


if __name__ == "__main__":
    unittest.main()
