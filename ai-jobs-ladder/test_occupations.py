"""Tests for occupations.py: the shared occupation sample, entry education and exposure scores. They read the real,
hash-pinned files. Run from the post folder: python3 -m unittest test_occupations"""
import contextlib
import io
import unittest
from unittest import mock

import openpyxl
import pandas as pd

import occupations
import profile_data

ENTRY_COUNTS = {
    "High school diploma or equivalent": 326,
    "Bachelor's degree": 177,
    "No formal educational credential": 109,
    "Doctoral or professional degree": 73,
    "Postsecondary nondegree award": 51,
    "Associate's degree": 48,
    "Master's degree": 40,
    "Some college, no degree": 7,
}


BRIDGED_COVERAGE = 717
BRIDGED_SUMS = (95.347906, 199.635861, 303.923816)  # alpha, beta, gamma over the 717 scored shared codes
PARENT_CODE = "11-1011"  # has a .00 row and a .03 child
CHILD_ONLY_CODE = "11-9179"  # no .00 row: mean of its children
BRIDGED_CODE = "11-9198"  # OES aggregate code, parts 11-9072 (a .00 row), 11-9179 and 11-9199 (children only)
BRIDGED_PARTS = ("11-9072", "11-9179", "11-9199")
ATTAINMENT_ROWS = 832
ATTAINMENT_SHARE_SUM = 354.0


class OccupationsTest(unittest.TestCase):
    @classmethod
    def setUpClass(cls) -> None:
        cls.sample = occupations.shared_sample("oews_2019", "oews_2025")

    def test_shared_codes(self) -> None:
        frame = self.sample.frame
        self.assertEqual(len(frame), 758)
        self.assertEqual(int(frame.emp_start.sum()), 139_521_140)
        self.assertEqual(int(frame.emp_end.sum()), 145_904_410)

    def test_every_shared_code_has_entry_education(self) -> None:
        values = self.sample.frame.entry_education
        self.assertEqual(int(values.isna().sum()), 0)
        self.assertTrue(set(values) <= set(occupations.ENTRY_ORDER))

    def test_dropped_codes_are_listed(self) -> None:
        dropped = self.sample.dropped
        start = [d for d in dropped if d["year_key"] == "oews_2019"]
        end = [d for d in dropped if d["year_key"] == "oews_2025"]
        self.assertEqual(len(start), 31)
        self.assertEqual(sum(d["emp"] for d in start), 7_352_330)
        self.assertEqual(len(end), 72)
        self.assertEqual(sum(d["emp"] for d in end), 9_577_430)
        legislators = [d for d in start if d["occ_code"] == "11-1031"]
        self.assertEqual(len(legislators), 1)
        self.assertIn("absent from oews_2025", legislators[0]["reason"])

    def test_aggregate_code_reason_says_broad_group_not_absent(self) -> None:
        start = {d["occ_code"]: d for d in self.sample.dropped if d["year_key"] == "oews_2019"}
        self.assertEqual(start["11-2030"]["reason"],
                         "no detailed row in oews_2025; present there only as a broad group")
        self.assertEqual(start["11-1031"]["reason"], "code absent from oews_2025")
        broad = [d for d in start.values() if "broad group" in d["reason"]]
        self.assertEqual(sorted(d["occ_code"] for d in broad),
                         ["11-2030", "11-3010", "19-4010", "27-2090", "29-2040", "33-1090"])

    def test_mb3_2019_matches_official_codes(self) -> None:
        self.assertEqual(set(occupations.load_oews("oews_mb3_2019").occ_code),
                         set(occupations.load_oews("oews_2019").occ_code))
        self.assertEqual(occupations.total_employment("oews_mb3_2019"), 146_939_100)
        self.assertEqual(occupations.total_employment("oews_2019"), 146_875_480)
        self.assertEqual(occupations.total_employment("oews_2025"), 155_495_730)

    def test_named_occupations(self) -> None:
        def emp(key: str, code: str) -> int:
            frame = occupations.load_oews(key)
            return int(frame.loc[frame.occ_code == code, "emp"].iloc[0])

        self.assertEqual([emp(k, "41-2011") for k in ("oews_2019", "oews_mb3_2019", "oews_2025")],
                         [3_596_630, 3_558_310, 3_089_410])
        self.assertEqual([emp(k, "41-9041") for k in ("oews_2019", "oews_mb3_2019", "oews_2025")],
                         [134_800, 137_130, 58_430])

    def test_exposure_coverage(self) -> None:
        shared = set(self.sample.frame.occ_code)
        base = occupations.exposure_scores("parent_else_child_mean")
        self.assertEqual(len(shared & set(base.occ_code)), 708)
        bridged = occupations.exposure_scores("hybrid_bridge")
        self.assertEqual(len(shared & set(bridged.occ_code)), BRIDGED_COVERAGE)
        for frame in (base, bridged):
            scores = frame[["alpha", "beta", "gamma"]]
            self.assertTrue(((scores >= 0) & (scores <= 1)).all().all())
            self.assertLess(float((frame.beta - (frame.alpha + frame.gamma) / 2).abs().max()), 1e-9)

    def test_ba_plus_levels_are_pinned(self) -> None:
        self.assertEqual(occupations.BA_PLUS, frozenset({"Bachelor's degree", "Master's degree",
                                                         "Doctoral or professional degree"}))
        self.assertEqual(occupations.ATTAINMENT_BA_PLUS_COLUMNS,
                         ("Bachelor's degree", "Master's degree", "Doctoral or professional degree"))

    def test_exposure_scores_are_the_human_ratings_pinned(self) -> None:
        shared = set(self.sample.frame.occ_code)
        bridged = occupations.exposure_scores("hybrid_bridge")
        sums = bridged[bridged.occ_code.isin(shared)][["alpha", "beta", "gamma"]].sum()
        for name, expected in zip(("alpha", "beta", "gamma"), BRIDGED_SUMS):
            self.assertAlmostEqual(float(sums[name]), expected, places=6, msg=name)

    def raw_scores(self, code: str) -> dict:
        """The test's own reading of the exposure CSV: the .00 row's human ratings, else the mean of the children."""
        raw = pd.read_csv(profile_data.path("exposure"))
        rows = raw[raw["O*NET-SOC Code"].str[:7] == code]
        parent = rows[rows["O*NET-SOC Code"].str.endswith(".00")]
        use = parent if len(parent) else rows
        return {name: float(use[f"human_rating_{name}"].mean()) for name in ("alpha", "beta", "gamma")}

    def test_parent_row_child_mean_and_bridge_values(self) -> None:
        scored = occupations.exposure_scores("hybrid_bridge").set_index("occ_code")
        with_parent = self.raw_scores(PARENT_CODE)
        self.assertEqual(with_parent["alpha"], 0.18)  # the .00 row, not the mean with the .03 child
        self.assertEqual(float(scored.loc[PARENT_CODE, "alpha"]), with_parent["alpha"])
        children = self.raw_scores(CHILD_ONLY_CODE)
        self.assertNotEqual(children["alpha"], 0.0)
        for name in ("alpha", "beta", "gamma"):
            self.assertAlmostEqual(float(scored.loc[PARENT_CODE, name]), with_parent[name], places=12)
            self.assertAlmostEqual(float(scored.loc[CHILD_ONLY_CODE, name]), children[name], places=12)
            parts = [self.raw_scores(code)[name] for code in BRIDGED_PARTS]
            self.assertAlmostEqual(float(scored.loc[BRIDGED_CODE, name]), sum(parts) / len(parts), places=12)
        self.assertNotIn(BRIDGED_CODE, set(occupations.exposure_scores("parent_else_child_mean").occ_code))

    def test_attainment_is_a_fraction_pinned(self) -> None:
        table = occupations.load_attainment()
        self.assertEqual(len(table), ATTAINMENT_ROWS)
        self.assertTrue(table.ba_plus_share.between(0, 1).all())
        self.assertAlmostEqual(float(table.ba_plus_share.sum()), ATTAINMENT_SHARE_SUM, places=9)
        by_code = table.set_index("occ_code").ba_plus_share
        self.assertAlmostEqual(float(by_code["00-0000"]), 0.426, places=9)
        self.assertAlmostEqual(float(by_code["11-1021"]), 0.470, places=9)
        book = openpyxl.load_workbook(profile_data.path("ep_education"), read_only=True)
        try:
            rows = list(book["Table 5.3"].iter_rows(values_only=True))
        finally:
            book.close()
        header = list(rows[1])
        row = dict(zip(header, next(r for r in rows if r[1] == "11-1021")))
        direct = sum(row[c] for c in ("Bachelor's degree", "Master's degree", "Doctoral or professional degree")) / 100
        self.assertAlmostEqual(float(by_code["11-1021"]), direct, places=9)

    def test_sample_rule_describes_the_suppression_exclusion(self) -> None:
        self.assertIn("suppressed", occupations.SAMPLE_RULE)
        sample = occupations.shared_sample("oews_mb3_2019", "oews_mb3_2020")
        self.assertIn("suppressed", sample.rule)
        held = [d for d in sample.dropped if d["emp"] is None]
        self.assertEqual(sorted(d["occ_code"] for d in held), ["11-9131", "13-1074"])
        self.assertTrue(all("suppressed" in d["reason"] for d in held))

    def test_main_pair_is_named_here_and_matches_the_build(self) -> None:
        import build_analysis
        self.assertEqual((occupations.MAIN_START_KEY, occupations.MAIN_END_KEY), ("oews_mb3_2019", "oews_2025"))
        self.assertEqual((build_analysis.START_KEY, build_analysis.END_KEY),
                         (occupations.MAIN_START_KEY, occupations.MAIN_END_KEY))

    def test_profile_prints_the_main_pair_and_its_dropped_codes(self) -> None:
        main = occupations.shared_sample(occupations.MAIN_START_KEY, occupations.MAIN_END_KEY)
        out = io.StringIO()
        with contextlib.redirect_stdout(out):
            occupations.profile()
        text = out.getvalue()
        self.assertIn(f"main pair {occupations.MAIN_START_KEY} to {occupations.MAIN_END_KEY}", text)
        self.assertIn(f"{len(main.dropped)} dropped codes", text)
        self.assertIn(f"{int(main.frame.emp_start.sum()):,}", text)
        self.assertIn(profile_data.sid(main.frame.occ_code), text)

    def test_every_named_key_loads(self) -> None:
        for key in ("oews_2019", "oews_mb3_2019", "oews_mb3_2020", "oews_2022", "oews_2025"):
            frame = occupations.load_oews(key)
            self.assertGreater(len(frame), 700, key)
            self.assertTrue(all(isinstance(v, int) for v in frame.emp.tolist()), key)
            self.assertGreater(occupations.total_employment(key), 100_000_000, key)

    def test_suppressed_employment_is_listed_not_dropped_silently(self) -> None:
        suppressed = occupations.suppressed_oews("oews_mb3_2020")
        self.assertEqual({d["occ_code"] for d in suppressed}, {"11-9131", "13-1074"})
        self.assertNotIn("11-9131", set(occupations.load_oews("oews_mb3_2020").occ_code))
        sample = occupations.shared_sample("oews_mb3_2019", "oews_mb3_2020")
        for code in ("11-9131", "13-1074"):
            rows = [d for d in sample.dropped if d["occ_code"] == code]
            self.assertEqual({d["year_key"] for d in rows}, {"oews_mb3_2019", "oews_mb3_2020"})
            self.assertTrue(all("suppressed" in d["reason"] for d in rows), rows)
            self.assertIsNone(next(d for d in rows if d["year_key"] == "oews_mb3_2020")["emp"])

    def test_code_without_entry_assignment_is_dropped_and_listed(self) -> None:
        for start in ("oews_2019", "oews_mb3_2019"):
            sample = occupations.shared_sample(start, "oews_2022")
            self.assertEqual(int(sample.frame.entry_education.isna().sum()), 0, start)
            self.assertNotIn("11-1031", set(sample.frame.occ_code), start)
            rows = [d for d in sample.dropped if d["occ_code"] == "11-1031"]
            self.assertEqual({d["year_key"] for d in rows}, {start, "oews_2022"}, start)
            self.assertTrue(all("no entry-education assignment" in d["reason"] for d in rows), rows)
            self.assertTrue(all(isinstance(d["emp"], int) and d["emp"] > 0 for d in rows), rows)
        self.assertIn("entry-education", self.sample.rule)

    def test_entry_education_counts(self) -> None:
        table = occupations.load_entry_education()
        self.assertEqual(len(table), 831)
        self.assertEqual(table.entry_education.value_counts().to_dict(), ENTRY_COUNTS)


class HashCheckedReadsTest(unittest.TestCase):
    """Global constraint: every data file is read through profile_data.path(key), never directly."""

    def setUp(self) -> None:
        occupations._national_rows.cache_clear()
        self.addCleanup(occupations._national_rows.cache_clear)

    def _refuse_every_path(self) -> "mock._patch":
        return mock.patch.object(profile_data, "path", side_effect=profile_data.DataMismatch("blocked"))

    def test_every_loader_goes_through_the_checked_path(self) -> None:
        calls = {
            "load_oews": lambda: occupations.load_oews("oews_2019"),
            "total_employment": lambda: occupations.total_employment("oews_2019"),
            "load_entry_education": occupations.load_entry_education,
            "load_attainment": occupations.load_attainment,
            "exposure_parent_child": lambda: occupations.exposure_scores(occupations.RULE_PARENT_CHILD),
            "exposure_hybrid_bridge": lambda: occupations.exposure_scores(occupations.RULE_HYBRID_BRIDGE),
        }
        with self._refuse_every_path():
            for name, call in calls.items():
                with self.subTest(loader=name):
                    with self.assertRaises(profile_data.DataMismatch):
                        call()

    def test_hybrid_bridge_reads_its_file_through_the_checked_path(self) -> None:
        requested = []

        def recording_path(key: str) -> str:
            requested.append(key)
            return real_path(key)

        real_path = profile_data.path
        with mock.patch.object(profile_data, "path", side_effect=recording_path):
            occupations.exposure_scores(occupations.RULE_HYBRID_BRIDGE)
        self.assertIn("hybrid_2019", requested)
        self.assertIn("exposure", requested)

    def test_hybrid_parts_refuses_an_unchecked_hybrid_file(self) -> None:
        real_path = profile_data.path

        def refuse_hybrid(key: str) -> str:
            if key == "hybrid_2019":
                raise profile_data.DataMismatch("blocked")
            return real_path(key)

        with mock.patch.object(profile_data, "path", side_effect=refuse_hybrid):
            with self.assertRaises(profile_data.DataMismatch):
                occupations.exposure_scores(occupations.RULE_HYBRID_BRIDGE)


if __name__ == "__main__":
    unittest.main()
