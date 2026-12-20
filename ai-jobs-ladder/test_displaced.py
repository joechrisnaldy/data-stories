"""Tests for displaced.py: the displaced-worker universes from the January 2026 CPS supplement. The real-data tests read
the hash-pinned files. Run from the post folder: python3 -m unittest test_displaced"""
import contextlib
import io
import math
import unittest
from unittest import mock

import numpy as np
import pandas as pd

import displaced
import profile_data

THOUSAND = 1000.0
TOTAL_TOLERANCE = 0.5
BLS_DISPLACED_THOUSANDS = 7_467.2
BLS_LONG_TENURED_THOUSANDS = 3_330.6
BLS_LONG_TENURED_RECORDS = 752
BLS_SE_PERSONS = 203_837
SE_TOLERANCE = 0.02
SMALL_BASE = 49
BLS_SE_ROUNDED = 203_837
DISPLACED_SAMPLE = "c45a212fd2bd"
AS_MUCH_OR_MORE_SE = 0.0311
AGE_ORDER = ["25_to_54", "55_to_64", "65_and_over"]
LONG_TENURED_BY_AGE = [460, 189, 93]
LONG_TENURED_STEPS = [("missing tenure code", 86), ("under 3 years on the lost job", 752)]
EARNINGS_STEPS = [
    ("did not lose a wage and salary job (PESCOW1)", 4),
    ("lost job not full time (PESD19)", 87),
    ("not employed now (PEMLR)", 221),
    ("not wage and salary now (PEIO1COW)", 40),
    ("not full time now (PEHRUSLT, PRFTLF)", 44),
    ("no or missing lost weekly earnings (PRSLWKLY)", 57),
    ("missing current weekly earnings (PRSCWKLY)", 0),
]
NOT_DISPLACED_UNDER_25 = 3782
OUTSIDE_UNIVERSE = 58_411
MISSING_TENURE_CODES = 86


def synthetic(**columns: list) -> pd.DataFrame:
    """A frame with every column the rules read, defaulted to a long-tenured full-time earnings reporter."""
    size = len(next(iter(columns.values())))
    base = {
        "PRDISPWK": 1, "PTSD18TN": 400, "PEMLR": 1, "PEEDUCA": 40, "PRTAGE": 40, "PESD19": 1, "PESCOW1": 1,
        "PEIO1COW": 1, "PEHRUSLT": 40, "PRFTLF": 1, "PRSLWKLY": 1000, "PRSCWKLY": 1000, "w": 1.0,
    }
    data = {name: columns.get(name, [value] * size) for name, value in base.items()}
    data["pid"] = columns.get("pid", [f"p{i}" for i in range(size)])
    return pd.DataFrame(data)


class DisplacedRealDataTest(unittest.TestCase):
    @classmethod
    def setUpClass(cls) -> None:
        cls.df = displaced.load_cps()
        cls.disp = cls.df[cls.df.PRDISPWK == 1]
        cls.long = displaced.long_tenured(cls.df)

    def test_bls_totals(self) -> None:
        self.assertEqual(len(self.disp), 1590)
        self.assertAlmostEqual(self.disp.w.sum() / THOUSAND, BLS_DISPLACED_THOUSANDS, delta=TOTAL_TOLERANCE)
        self.assertEqual(len(self.long), BLS_LONG_TENURED_RECORDS)
        self.assertAlmostEqual(self.long.w.sum() / THOUSAND, BLS_LONG_TENURED_THOUSANDS, delta=TOTAL_TOLERANCE)
        prime = self.long[self.long.PRTAGE.between(25, 54)]
        stat = displaced.status(prime.PEMLR)
        shares = [round(100 * displaced.weighted_share(prime, stat == name), 1)
                  for name in ("employed", "unemployed", "not_in_labour_force")]
        self.assertEqual(shares, [72.9, 18.1, 9.0])
        reps = self.disp[[f"repwgt{i}" for i in range(1, 161)]]
        self.assertFalse(reps.isna().any().any())
        self.assertTrue(np.allclose(self.disp.repwgt0, self.disp.w))
        not_disp = displaced.not_displaced(self.df)
        self.assertTrue((not_disp.PRDISPWK == 0).all())
        self.assertEqual(len(not_disp), 61_167)

    def test_table7(self) -> None:
        universe = displaced.earnings_universe(self.long)
        ratio = universe.ratio

        def thousands(mask: pd.Series) -> int:
            return round(universe.w[mask].sum() / THOUSAND)

        self.assertEqual(round(self.long_earnings_base().w.sum() / THOUSAND), 1_942)
        self.assertEqual(round(self.full_time_now().w.sum() / THOUSAND), 1_593)
        self.assertEqual(len(universe), 299)
        self.assertEqual(thousands(pd.Series(True, index=universe.index)), 1_343)
        self.assertEqual(thousands(ratio <= 0.8), 369)
        self.assertEqual(thousands((ratio > 0.8) & (ratio < 1)), 317)
        self.assertEqual(thousands((ratio >= 1) & (ratio < 1.2)), 354)
        self.assertEqual(thousands(ratio >= 1.2), 302)
        self.assertEqual(round(100 * displaced.weighted_share(universe, ratio >= 1), 1), 48.8)

    def long_earnings_base(self) -> pd.DataFrame:
        """Table 7 universe before the full-time-now and reporter rules: the test's own restatement of the first
        four conditions, so the production helper is not checked against itself."""
        d = self.long
        return d[d.PESCOW1.between(1, 5) & (d.PESD19 == 1) & d.PEMLR.isin([1, 2])]

    def full_time_now(self) -> pd.DataFrame:
        """Table 7's full-time-now line, all reporters: the test's own restatement, with no lost-earnings rule."""
        d = self.long_earnings_base()
        full_time = (d.PEHRUSLT >= 35) | ((d.PEHRUSLT == -4) & (d.PRFTLF == 1))
        return d[full_time & d.PEIO1COW.between(1, 5)]

    def test_education_cells(self) -> None:
        prime = self.long[self.long.PRTAGE.between(25, 54)]
        groups = displaced.edu_group(prime.PEEDUCA)
        order = ["high_school_or_less", "some_college", "bachelors_or_more"]
        self.assertEqual([int((groups == g).sum()) for g in order], [120, 117, 223])
        in_lf = prime[displaced.status(prime.PEMLR) != "not_in_labour_force"]
        lf_groups = displaced.edu_group(in_lf.PEEDUCA)
        self.assertEqual([int((lf_groups == g).sum()) for g in order], [106, 107, 212])

    def test_exclusion_report(self) -> None:
        rep = displaced.exclusion_report(self.df)
        self.assertEqual([(s["rule"], s["dropped"]) for s in rep["long_tenured"]], LONG_TENURED_STEPS)
        self.assertEqual([(s["rule"], s["dropped"]) for s in rep["earnings_universe"]], EARNINGS_STEPS)
        earn = [s["dropped"] for s in rep["earnings_universe"]]
        self.assertEqual(sum(earn) + rep["earnings_universe_n"], BLS_LONG_TENURED_RECORDS)
        self.assertEqual(rep["earnings_universe_n"], len(displaced.earnings_universe(self.df)))
        self.assertEqual(rep["age_cut"]["displaced"], 110)
        self.assertEqual(rep["age_cut"]["long_tenured"], 10)
        self.assertEqual(rep["age_cut"]["not_displaced"], NOT_DISPLACED_UNDER_25)
        self.assertEqual(rep["outside_universe"]["records"], OUTSIDE_UNIVERSE)
        self.assertIn("PRDISPWK", rep["outside_universe"]["rule"])
        self.assertEqual(rep["missing_education"]["long_tenured"], 0)
        self.assertEqual(rep["missing_education"]["not_displaced"], 0)

    def test_exclusion_counts_reconcile_with_the_file(self) -> None:
        rep = displaced.exclusion_report(self.df)
        not_disp = displaced.not_displaced(self.df)
        in_age_group = displaced.age_group(not_disp.PRTAGE).notna().sum()
        self.assertEqual(int(in_age_group) + rep["age_cut"]["not_displaced"], len(not_disp))
        self.assertEqual(len(self.disp) + len(not_disp) + rep["outside_universe"]["records"], len(self.df))
        self.assertEqual(len(self.df[self.df.PRDISPWK < 0]), rep["outside_universe"]["records"])

    def test_zero_tenure_counts_as_under_three_years_not_missing(self) -> None:
        self.assertEqual(int((self.disp.PTSD18TN == 0).sum()), 1)
        self.assertEqual(int((self.disp.PTSD18TN < 0).sum()), 86)

    def test_no_negative_current_earnings_reach_the_universe(self) -> None:
        self.assertEqual(int((self.long.PRSCWKLY < 0).sum()), 251)  # missing codes exist among the long-tenured
        self.assertEqual(int((displaced.earnings_universe(self.df).PRSCWKLY < 0).sum()), 0)
        now = displaced.full_time_now(displaced.table7_base(self.long))
        self.assertEqual(int((now.PRSCWKLY < 0).sum()), 0)  # none survive the earlier rules, so the new step drops 0

    def test_age_groups_of_the_long_tenured(self) -> None:
        groups = displaced.age_group(self.long.PRTAGE)
        self.assertEqual([int((groups == g).sum()) for g in AGE_ORDER], LONG_TENURED_BY_AGE)
        self.assertEqual(int(groups.isna().sum()), 10)

    def test_person_key_is_unique_and_built_from_three_columns(self) -> None:
        self.assertTrue(self.df.pid.is_unique)
        row = self.disp.iloc[0]
        self.assertEqual(row.pid, f"{row.HRHHID}|{row.HRHHID2}|{row.PULINENO}")
        self.assertEqual(displaced.PERSON_KEY_COLUMNS, ["HRHHID", "HRHHID2", "PULINENO"])
        self.assertEqual(profile_data.sid(self.disp.pid), DISPLACED_SAMPLE)

    def test_replicate_se(self) -> None:
        def total(d: pd.DataFrame, weight: str) -> float:
            return float(d[weight].sum())

        se = displaced.replicate_se(self.disp, total)
        self.assertAlmostEqual(se, BLS_SE_PERSONS, delta=SE_TOLERANCE * BLS_SE_PERSONS)
        self.assertEqual(round(se), BLS_SE_ROUNDED)  # the reproduced value, to the person

    def test_all_tenure_keeps_every_displaced_record_whatever_its_tenure(self) -> None:
        every = displaced.all_tenure(self.df)
        self.assertEqual(len(every), len(self.disp))
        self.assertEqual(profile_data.sid(every.pid), DISPLACED_SAMPLE)
        self.assertEqual(int((every.PTSD18TN < 0).sum()), MISSING_TENURE_CODES)  # tenure-unknown records stay in
        self.assertGreater(int((every.PTSD18TN < displaced.LONG_TENURE_MIN).sum()), 0)

    def test_share_se_is_pinned_on_real_data(self) -> None:
        universe = displaced.earnings_universe(self.df)
        out = displaced.cell(universe, lambda f: f.ratio >= 1)
        self.assertEqual(round(out["se"], 4), AS_MUCH_OR_MORE_SE)
        self.assertEqual(out["n"], 299)


class DisplacedSyntheticTest(unittest.TestCase):
    def test_negative_codes_excluded(self) -> None:
        tenure = synthetic(PTSD18TN=[-1, 300, 299, 400])
        self.assertEqual(list(displaced.long_tenured(tenure).pid), ["p1", "p3"])
        earn = synthetic(PRSLWKLY=[-1, 0, 500, 1000], PRSCWKLY=[900, 900, 900, 900])
        self.assertEqual(list(displaced.earnings_universe(earn).pid), ["p2", "p3"])
        current = synthetic(PRSCWKLY=[-1, 0, 500, 1000])
        self.assertEqual(list(displaced.earnings_universe(current).pid), ["p1", "p2", "p3"])
        full_time = synthetic(PEHRUSLT=[35, 34, -4, -4], PRFTLF=[2, 1, 1, 2])
        self.assertEqual(list(displaced.earnings_universe(full_time).pid), ["p0", "p2"])
        edu = displaced.edu_group(pd.Series([31, 39, 40, 42, 43, 46, -1]))
        self.assertEqual(list(edu.iloc[:6]), ["high_school_or_less"] * 2 + ["some_college"] * 2
                         + ["bachelors_or_more"] * 2)
        self.assertTrue(pd.isna(edu.iloc[6]))
        st = displaced.status(pd.Series([1, 2, 3, 4, 5, 7, -1]))
        self.assertEqual(list(st.iloc[:6]), ["employed"] * 2 + ["unemployed"] * 2 + ["not_in_labour_force"] * 2)
        self.assertTrue(pd.isna(st.iloc[6]))

    def test_age_group_labels_and_edges(self) -> None:
        groups = displaced.age_group(pd.Series([24, 25, 54, 55, 64, 65, 90]))
        self.assertTrue(pd.isna(groups.iloc[0]))
        self.assertEqual(list(groups.iloc[1:]), ["25_to_54", "25_to_54", "55_to_64", "55_to_64", "65_and_over",
                                                 "65_and_over"])

    def test_replicate_cell_se_by_hand(self) -> None:
        """Half of 50 records are employed; replicate 1, 2 and 160 each add weight to one employed record, all other
        replicates equal the full weights, so the SDR variance is 4/160 times the three squared share deviations."""
        d = synthetic(PEMLR=[1] * 25 + [3] * 25)
        reps = {f"repwgt{i}": [1.0] * 50 for i in range(displaced.N_REPLICATES + 1)}
        reps["repwgt1"][0] = 2.0
        reps["repwgt2"][1] = 3.0
        reps["repwgt160"][2] = 5.0
        d = pd.concat([d, pd.DataFrame(reps)], axis=1)
        out = displaced.cell(d, lambda f: f.PEMLR == 1)
        deviations = [(25 + extra) / (50 + extra) - 0.5 for extra in (1.0, 2.0, 4.0)]
        expected = math.sqrt(4 / 160 * sum(x * x for x in deviations))
        self.assertAlmostEqual(out["se"], expected, places=12)
        self.assertEqual(out["share"], 0.5)
        self.assertAlmostEqual(displaced.SE_FACTOR, 0.025, places=12)

    def test_all_tenure_keeps_any_tenure_and_only_the_displaced(self) -> None:
        df = synthetic(PRDISPWK=[1, 1, 1, 1, 0, -1], PTSD18TN=[-1, 0, 299, 400, 400, 400])
        self.assertEqual(list(displaced.all_tenure(df).pid), ["p0", "p1", "p2", "p3"])

    def test_difference_se_pairs_the_replicates_by_hand(self) -> None:
        """Two groups of 50, half employed in each. Replicate 1 adds the same weight to one employed record in both
        groups, so both shares move alike and the difference does not; replicate 2 adds weight to one employed record
        of the first group only. Paired, only replicate 2 contributes; unpaired SEs would count replicate 1 twice."""
        a = synthetic(PEMLR=[1] * 25 + [3] * 25)
        b = synthetic(PEMLR=[1] * 25 + [5] * 25, pid=[f"q{i}" for i in range(50)])
        reps_a = {f"repwgt{i}": [1.0] * 50 for i in range(displaced.N_REPLICATES + 1)}
        reps_b = {f"repwgt{i}": [1.0] * 50 for i in range(displaced.N_REPLICATES + 1)}
        reps_a["repwgt1"][0] = reps_b["repwgt1"][0] = 10.0
        reps_a["repwgt2"][1] = 3.0
        a, b = pd.concat([a, pd.DataFrame(reps_a)], axis=1), pd.concat([b, pd.DataFrame(reps_b)], axis=1)

        def employed(f: pd.DataFrame, weight: str) -> float:
            return displaced.weighted_share(f, f.PEMLR == 1, weight)

        expected = math.sqrt(4 / 160 * (27 / 52 - 0.5) ** 2)
        self.assertAlmostEqual(displaced.difference_se(a, b, employed), expected, places=12)
        unpaired = math.hypot(displaced.replicate_se(a, employed), displaced.replicate_se(b, employed))
        self.assertGreater(unpaired, 2 * expected)
        self.assertEqual(displaced.difference_se(a, a, employed), 0.0)

    def test_cell_without_replicate_columns_has_no_se(self) -> None:
        out = displaced.cell(synthetic(PEMLR=[1] * 25 + [3] * 25), lambda f: f.PEMLR == 1)
        self.assertIsNone(out["se"])

    def test_small_cell_suppressed(self) -> None:
        d = synthetic(PEMLR=[1] * SMALL_BASE)
        out = displaced.cell(d, lambda f: f.PEMLR == 1)
        self.assertIsNone(out["share"])
        self.assertTrue(out["suppressed"])
        self.assertEqual(out["n"], SMALL_BASE)
        d = synthetic(PEMLR=[1] * 25 + [3] * 25)
        out = displaced.cell(d, lambda f: f.PEMLR == 1)
        self.assertEqual(out["share"], 0.5)
        self.assertFalse(out["suppressed"])
        self.assertEqual(out["n"], displaced.MIN_BASE)

    def test_cell_sample_is_the_base(self) -> None:
        small = synthetic(PEMLR=[1] * SMALL_BASE)
        out = displaced.cell(small, lambda f: f.PEMLR == 1)
        self.assertEqual(out["sample"], profile_data.sid(small.pid))
        mixed = synthetic(PEMLR=[1] * 25 + [3] * 25)
        out = displaced.cell(mixed, lambda f: f.PEMLR == 1)
        self.assertEqual(out["sample"], profile_data.sid(mixed.pid))
        self.assertNotEqual(out["sample"], profile_data.sid(mixed.pid[mixed.PEMLR == 1]))

    def test_missing_education_counted_for_both_groups(self) -> None:
        df = synthetic(
            PRDISPWK=[1, 1, 1, 1, 0, 0, 0, 0, -1],
            PTSD18TN=[400, 400, 400, 200, 400, 400, 400, 400, 400],
            PEEDUCA=[-1, -1, 40, -1, -1, -1, -1, 40, -1],
            PRTAGE=[40, 60, 40, 40, 30, 54, 55, 30, 30],
        )
        rep = displaced.exclusion_report(df)
        self.assertEqual(rep["missing_education"]["long_tenured"], 1)
        self.assertEqual(rep["missing_education"]["not_displaced"], 2)
        self.assertIn("PEEDUCA", rep["missing_education"]["rule"])
        self.assertIn("25 to 54", rep["missing_education"]["rule"])

    def test_exclusions_reported_in_order(self) -> None:
        """Each rule fails a different number of records (1 to 7 for the earnings rules), so a swapped label or a
        reordered rule changes a pair. Tenure: 2 missing codes, 3 under three years (one of them tenure 0)."""
        fail = {"PESCOW1": 7, "PESD19": 1, "PEMLR": 3, "PEIO1COW": 4, "PEHRUSLT": 5, "PRSLWKLY": 6, "PRSCWKLY": 2}
        rows = [{"PRDISPWK": 1, "PTSD18TN": -1}] * 2 + [{"PRDISPWK": 1, "PTSD18TN": 200}] * 2
        rows += [{"PRDISPWK": 1, "PTSD18TN": 0, "PRTAGE": 20}]
        rows += [{"PRDISPWK": 1, "PESCOW1": 7}] * fail["PESCOW1"] + [{"PRDISPWK": 1, "PESD19": 2}] * fail["PESD19"]
        rows += [{"PRDISPWK": 1, "PEMLR": 3}] * fail["PEMLR"] + [{"PRDISPWK": 1, "PEIO1COW": 6}] * fail["PEIO1COW"]
        rows += [{"PRDISPWK": 1, "PEHRUSLT": 20}] * fail["PEHRUSLT"] + [{"PRDISPWK": 1, "PRSLWKLY": -1}] * fail["PRSLWKLY"]
        rows += [{"PRDISPWK": 1, "PRSCWKLY": -1}] * fail["PRSCWKLY"]
        rows += [{"PRDISPWK": 1, "PRTAGE": 24}] * 2  # long-tenured, pass every earnings rule, under 25
        rows += [{"PRDISPWK": 0}] * 2 + [{"PRDISPWK": 0, "PRTAGE": 22}] * 3  # not displaced, 3 under 25
        rows += [{"PRDISPWK": -1}] * 4  # outside the supplement universe
        df = synthetic(**{col: [r.get(col, synthetic(PRSCWKLY=[1]).loc[0, col]) for r in rows]
                          for col in synthetic(PRSCWKLY=[1]).columns if col != "pid"})
        rep = displaced.exclusion_report(df)
        self.assertEqual(rep["rule"], displaced.SAMPLE_RULE)
        self.assertIn("PRDISPWK", displaced.SAMPLE_RULE)
        tenure = [(s["rule"], s["dropped"]) for s in rep["long_tenured"]]
        self.assertEqual(tenure, [("missing tenure code", 2), ("under 3 years on the lost job", 3)])
        earn = [(s["rule"], s["dropped"]) for s in rep["earnings_universe"]]
        self.assertEqual(earn, [
            ("did not lose a wage and salary job (PESCOW1)", 7), ("lost job not full time (PESD19)", 1),
            ("not employed now (PEMLR)", 3), ("not wage and salary now (PEIO1COW)", 4),
            ("not full time now (PEHRUSLT, PRFTLF)", 5), ("no or missing lost weekly earnings (PRSLWKLY)", 6),
            ("missing current weekly earnings (PRSCWKLY)", 2)])
        self.assertEqual(rep["earnings_universe_n"], 2)
        self.assertEqual(rep["age_cut"], {"rule": "age under 25 (no age group)", "displaced": 3, "long_tenured": 2,
                                          "not_displaced": 3})
        self.assertEqual(rep["outside_universe"]["records"], 4)
        self.assertIn("PRDISPWK", rep["outside_universe"]["rule"])

    def test_profile_prints_the_new_counts(self) -> None:
        out = io.StringIO()
        with contextlib.redirect_stdout(out):
            displaced.profile()
        text = out.getvalue()
        self.assertIn(f"{NOT_DISPLACED_UNDER_25} not-displaced", text)
        self.assertIn(f"{OUTSIDE_UNIVERSE:,} records outside the supplement universe", text)
        self.assertIn("missing current weekly earnings (PRSCWKLY) 0", text)

    def test_sample_rule_names_the_education_and_age_universes(self) -> None:
        rule = displaced.SAMPLE_RULE
        self.assertIn("Education comparisons use ages 25 to 54", rule)
        self.assertIn("age comparisons use the age groups 25 to 54, 55 to 64 and 65 and over", rule)
        self.assertIn("records under 25 have no age group", rule)
        self.assertIn("(3 years)", rule)

    def test_all_tenure_rule_names_its_universe(self) -> None:
        rule = displaced.ALL_TENURE_RULE
        self.assertIn("PRDISPWK 1", rule)
        self.assertIn("any tenure", rule)
        self.assertIn("missing tenure code", rule)
        self.assertIn("aged 25 to 54", rule)
        self.assertIn("labour force", rule)


class HashCheckedReadTest(unittest.TestCase):
    def test_load_cps_reads_only_through_the_checked_path(self) -> None:
        with mock.patch.object(profile_data, "path", side_effect=profile_data.DataMismatch("blocked")):
            with self.assertRaises(profile_data.DataMismatch):
                displaced.load_cps()

    def test_load_cps_asks_for_both_files(self) -> None:
        asked = []
        real = profile_data.path
        with mock.patch.object(profile_data, "path", side_effect=lambda key: asked.append(key) or real(key)):
            displaced.load_cps()
        self.assertEqual(asked, ["cps", "cps_rep"])


if __name__ == "__main__":
    unittest.main()
