"""Displaced-worker universes from the January 2026 CPS Displaced Worker Supplement (hash-pinned, read only through
profile_data.path). Every row filter and code recode used by the analysis lives here, and the rules reproduce BLS's
published January 2026 displaced-worker counts. Weights are divided by 10,000 (four implied decimals) into `w`;
replicate weights repwgt0 to repwgt160 get the same division and are matched one to one on QSTNUM and OCCURNUM.
Run on its own for the profile: python3 -c "import displaced; displaced.profile()"
"""
from collections.abc import Callable

import numpy as np
import pandas as pd

import profile_data

WEIGHT_SCALE = 10_000.0
N_REPLICATES = 160
REP_COLUMNS = [f"repwgt{i}" for i in range(N_REPLICATES + 1)]
PUBLIC_COLUMNS = [
    "HRHHID", "HRHHID2", "PULINENO", "PRDISPWK", "PTSD18TN", "PWSUPWGT", "PEMLR", "PEEDUCA", "PRTAGE", "PESD19",
    "PESCOW1", "PEIO1COW", "PEHRUSLT", "PRFTLF", "PRSLWKLY", "PRSCWKLY", "QSTNUM", "OCCURNUM",
]
REP_KEY_COLUMNS = ["qstnum", "OCCURNUM"]
PERSON_KEY_COLUMNS = ["HRHHID", "HRHHID2", "PULINENO"]
DISPLACED = 1
NOT_DISPLACED = 0
LONG_TENURE_MIN = 300  # PTSD18TN has two implied decimals: 300 is 3.00 years
STATUS_EMPLOYED = (1, 2)
STATUS_UNEMPLOYED = (3, 4)
STATUS_NILF = (5, 7)
EDU_HS_MAX_LOW, EDU_HS_MAX_HIGH = 31, 39
EDU_SOME_COLLEGE = (40, 42)
EDU_BACHELORS = (43, 46)
AGE_PRIME = (25, 54)
AGE_OLDER = (55, 64)
AGE_OLDEST_MIN = 65
LOST_WAGE_SALARY = (1, 5)
LOST_FULL_TIME = 1
WAGE_SALARY_NOW = (1, 5)
FULL_TIME_HOURS = 35
HOURS_VARIES = -4
BAND_LOW, BAND_HIGH = 0.8, 1.2
SE_FACTOR = 4 / N_REPLICATES
MIN_BASE = 50  # unweighted records in a share's base; below it the share is suppressed (this plan's call)
EDU_LABELS = ("high_school_or_less", "some_college", "bachelors_or_more")
STATUS_LABELS = ("employed", "unemployed", "not_in_labour_force")
AGE_LABELS = ("25_to_54", "55_to_64", "65_and_over")

SAMPLE_RULE = (
    "January 2026 CPS Displaced Worker Supplement records; displaced = PRDISPWK 1, not displaced = PRDISPWK 0. "
    "Long-tenured = displaced with PTSD18TN of 300 or more (3 years). Earnings universe (BLS Table 7) = long-tenured, "
    "applying in order: lost a wage and salary job (PESCOW1 1 to 5), lost job full time (PESD19 1), employed now "
    "(PEMLR 1 or 2), wage and salary job now (PEIO1COW 1 to 5), full time now (PEHRUSLT 35 or more, or varies and "
    "PRFTLF 1), positive lost weekly earnings (PRSLWKLY above 0) and a non-missing current weekly earnings "
    "(PRSCWKLY not negative). Education comparisons use ages 25 to 54; age comparisons use the age groups 25 to 54, "
    "55 to 64 and 65 and over; records under 25 have no age group.")
ALL_TENURE_RULE = (
    "Every displaced worker (PRDISPWK 1) of any tenure on the lost job, records with a missing tenure code (PTSD18TN "
    "negative) included, aged 25 to 54; education groups as in the long-tenured comparison. The unemployed share is "
    "over the labour force (employed or unemployed); the status shares are over the records with a known labour-force "
    "status.")
AGE_CUT_RULE = "age under 25 (no age group)"
OUTSIDE_UNIVERSE_RULE = "PRDISPWK below 0 (not in the supplement universe: neither displaced nor the comparison group)"
MISSING_EDU_RULE = "missing or negative PEEDUCA among ages 25 to 54 (no education group)"
MIN_AGE = AGE_PRIME[0]

StatFn = Callable[[pd.DataFrame, str], float]


def load_cps() -> pd.DataFrame:
    """The public file's listed columns plus `pid`, `w` and `repwgt0` to `repwgt160` (all weights divided by 10,000).
    Replicate weights are matched one to one on QSTNUM and OCCURNUM; all displaced records must match."""
    public = pd.read_csv(profile_data.path("cps"), usecols=PUBLIC_COLUMNS, dtype=int)
    rep = pd.read_csv(profile_data.path("cps_rep"), usecols=REP_KEY_COLUMNS + REP_COLUMNS,
                      dtype={name: float for name in REP_COLUMNS} | {"qstnum": int, "OCCURNUM": int})
    rep = rep.assign(**{name: rep[name] / WEIGHT_SCALE for name in REP_COLUMNS})
    rep = rep.rename(columns={"qstnum": "QSTNUM"})
    assert not rep.duplicated(["QSTNUM", "OCCURNUM"]).any(), "replicate file keys are not unique"
    assert not public.duplicated(["QSTNUM", "OCCURNUM"]).any(), "public file keys are not unique"
    merged = public.merge(rep, on=["QSTNUM", "OCCURNUM"], how="left", validate="one_to_one")
    pid = merged[PERSON_KEY_COLUMNS].astype(str).agg("|".join, axis=1)
    merged = merged.copy().assign(pid=pid, w=merged.PWSUPWGT / WEIGHT_SCALE)
    shown = merged[merged.PRDISPWK == DISPLACED]
    assert len(shown) == 1590 and not shown[REP_COLUMNS].isna().any().any(), "displaced records lack replicate weights"
    assert np.allclose(shown.repwgt0, shown.w), "repwgt0 differs from PWSUPWGT"
    return merged


def long_tenured(df: pd.DataFrame) -> pd.DataFrame:
    """Displaced with 3 or more years on the lost job; negative (missing) tenure codes are excluded."""
    return df[(df.PRDISPWK == DISPLACED) & (df.PTSD18TN >= LONG_TENURE_MIN)]


def all_tenure(df: pd.DataFrame) -> pd.DataFrame:
    """Every displaced record, any tenure on the lost job; records with a missing (negative) tenure code included."""
    return df[df.PRDISPWK == DISPLACED]


def not_displaced(df: pd.DataFrame) -> pd.DataFrame:
    """Not displaced in the reference period, all tenures."""
    return df[df.PRDISPWK == NOT_DISPLACED]


def edu_group(peeduca: pd.Series) -> pd.Series:
    """High school or less (31 to 39), some college or associate (40 to 42), bachelor's or more (43 to 46); else NaN."""
    codes = peeduca.to_numpy()
    out = np.select(
        [(codes >= EDU_HS_MAX_LOW) & (codes <= EDU_HS_MAX_HIGH),
         (codes >= EDU_SOME_COLLEGE[0]) & (codes <= EDU_SOME_COLLEGE[1]),
         (codes >= EDU_BACHELORS[0]) & (codes <= EDU_BACHELORS[1])],
        list(EDU_LABELS), default="")
    return pd.Series(out, index=peeduca.index).replace("", np.nan)


def status(pemlr: pd.Series) -> pd.Series:
    """Employed (1, 2), unemployed (3, 4), not in the labour force (5 to 7); else NaN."""
    codes = pemlr.to_numpy()
    out = np.select(
        [np.isin(codes, STATUS_EMPLOYED), np.isin(codes, STATUS_UNEMPLOYED),
         (codes >= STATUS_NILF[0]) & (codes <= STATUS_NILF[1])],
        list(STATUS_LABELS), default="")
    return pd.Series(out, index=pemlr.index).replace("", np.nan)


def age_group(prtage: pd.Series) -> pd.Series:
    """25 to 54, 55 to 64, 65 and over; ages under 25 are NaN."""
    codes = prtage.to_numpy()
    out = np.select(
        [(codes >= AGE_PRIME[0]) & (codes <= AGE_PRIME[1]),
         (codes >= AGE_OLDER[0]) & (codes <= AGE_OLDER[1]), codes >= AGE_OLDEST_MIN],
        list(AGE_LABELS), default="")
    return pd.Series(out, index=prtage.index).replace("", np.nan)


def full_time_hours(d: pd.DataFrame) -> pd.Series:
    """Full time now: 35 or more usual hours, or hours vary and the CPS full-time flag is set."""
    return (d.PEHRUSLT >= FULL_TIME_HOURS) | ((d.PEHRUSLT == HOURS_VARIES) & (d.PRFTLF == 1))


def table7_base(long: pd.DataFrame) -> pd.DataFrame:
    """BLS Table 7 before the full-time-now and lost-earnings rules: lost a wage and salary job, full time, now employed."""
    return long[long.PESCOW1.between(*LOST_WAGE_SALARY) & (long.PESD19 == LOST_FULL_TIME) & long.PEMLR.isin(STATUS_EMPLOYED)]


def full_time_now(base: pd.DataFrame) -> pd.DataFrame:
    """Table 7's full-time-now line: wage and salary now and full time, before the lost-earnings rule."""
    return base[full_time_hours(base) & base.PEIO1COW.between(*WAGE_SALARY_NOW)]


def earnings_universe(df: pd.DataFrame) -> pd.DataFrame:
    """BLS Table 7 universe with `ratio` = current over lost weekly earnings (nominal). Negative (missing) codes in
    either earnings column fall outside."""
    now = full_time_now(table7_base(long_tenured(df)))
    kept = now[(now.PRSLWKLY > 0) & (now.PRSCWKLY >= 0)]
    return kept.copy().assign(ratio=kept.PRSCWKLY / kept.PRSLWKLY)


def weighted_share(d: pd.DataFrame, mask: pd.Series, weight: str = "w") -> float:
    """Weighted share of `d` where `mask` holds (mask aligned to d)."""
    total = float(d[weight].sum())
    return float(d.loc[mask, weight].sum()) / total if total else float("nan")


def _sdr_se(stat: Callable[[str], float]) -> float:
    """Successive difference replication SE of `stat(weight_column)`: each of repwgt1 to repwgt160 against `w`."""
    base = stat("w")
    spread = sum((stat(f"repwgt{i}") - base) ** 2 for i in range(1, N_REPLICATES + 1))
    return float(np.sqrt(SE_FACTOR * spread))


def replicate_se(d: pd.DataFrame, stat_fn: StatFn) -> float:
    """Successive difference replication SE of `stat_fn(d, weight_column)` over repwgt1 to repwgt160."""
    return _sdr_se(lambda col: stat_fn(d, col))


def difference_se(a: pd.DataFrame, b: pd.DataFrame, stat_fn: StatFn) -> float:
    """SE of `stat_fn(a)` minus `stat_fn(b)` with the replicates paired: each replicate's difference against the
    full-weight difference, so a shift both groups share in one replicate cancels instead of counting twice."""
    return _sdr_se(lambda col: stat_fn(a, col) - stat_fn(b, col))


def cell(d: pd.DataFrame, mask_fn: Callable[[pd.DataFrame], pd.Series], min_n: int = MIN_BASE) -> dict:
    """A share with its SE, base size `n` and sample id; below `min_n` unweighted records the share is None."""
    n = len(d)
    out = {"share": None, "se": None, "n": n, "sample": profile_data.sid(d.pid), "suppressed": n < min_n}
    if out["suppressed"]:
        return out
    out["share"] = weighted_share(d, mask_fn(d))
    if "repwgt1" in d.columns and not d[REP_COLUMNS].isna().any().any():
        out["se"] = replicate_se(d, lambda f, col: weighted_share(f, mask_fn(f), col))
    return out


def _steps(d: pd.DataFrame, rules: list[tuple[str, pd.Series]]) -> list[dict]:
    """Apply keep-masks in order; each step reports how many of the records still standing it drops."""
    out, standing = [], pd.Series(True, index=d.index)
    for label, keep in rules:
        dropped = standing & ~keep
        out.append({"rule": label, "dropped": int(dropped.sum())})
        standing = standing & keep
    return out


def _missing_education(d: pd.DataFrame) -> int:
    """Records aged 25 to 54 whose education code falls in no education group."""
    prime = d[d.PRTAGE.between(*AGE_PRIME)]
    return int(edu_group(prime.PEEDUCA).isna().sum())


def exclusion_report(df: pd.DataFrame) -> dict:
    """The sample rule and every exclusion with its count, in the order applied: displaced to long-tenured, long-tenured
    to the earnings universe (each step counts only records the earlier steps left), the under-25 age cut (displaced,
    long-tenured and not-displaced records) and the records outside the supplement universe (PRDISPWK below 0)."""
    disp = df[df.PRDISPWK == DISPLACED]
    tenure = _steps(disp, [("missing tenure code", disp.PTSD18TN >= 0),
                           ("under 3 years on the lost job", (disp.PTSD18TN < 0) | (disp.PTSD18TN >= LONG_TENURE_MIN))])
    long = long_tenured(df)
    earn = _steps(long, [
        ("did not lose a wage and salary job (PESCOW1)", long.PESCOW1.between(*LOST_WAGE_SALARY)),
        ("lost job not full time (PESD19)", long.PESD19 == LOST_FULL_TIME),
        ("not employed now (PEMLR)", long.PEMLR.isin(STATUS_EMPLOYED)),
        ("not wage and salary now (PEIO1COW)", long.PEIO1COW.between(*WAGE_SALARY_NOW)),
        ("not full time now (PEHRUSLT, PRFTLF)", full_time_hours(long)),
        ("no or missing lost weekly earnings (PRSLWKLY)", long.PRSLWKLY > 0),
        ("missing current weekly earnings (PRSCWKLY)", long.PRSCWKLY >= 0)])
    return {"rule": SAMPLE_RULE, "long_tenured": tenure, "earnings_universe": earn,
            "earnings_universe_n": len(earnings_universe(df)),
            "missing_education": {"rule": MISSING_EDU_RULE, "long_tenured": _missing_education(long),
                                  "not_displaced": _missing_education(not_displaced(df))},
            "age_cut": {"rule": AGE_CUT_RULE, "displaced": int((disp.PRTAGE < MIN_AGE).sum()),
                        "long_tenured": int((long.PRTAGE < MIN_AGE).sum()),
                        "not_displaced": int((not_displaced(df).PRTAGE < MIN_AGE).sum())},
            "outside_universe": {"rule": OUTSIDE_UNIVERSE_RULE, "records": int((df.PRDISPWK < 0).sum())}}


def profile() -> None:
    """Print each universe's size and what it excludes."""
    df = load_cps()
    disp = df[df.PRDISPWK == DISPLACED]
    long = long_tenured(df)
    earn = earnings_universe(df)
    print(f"displaced: {len(df):,} CPS records; {len(disp):,} displaced ({disp.w.sum() / 1000:,.1f} thousand weighted), "
          f"{len(not_displaced(df)):,} not displaced, {int((df.PRDISPWK < 0).sum()):,} not in the supplement universe")
    print(f"displaced: long-tenured {len(long):,} ({long.w.sum() / 1000:,.1f} thousand); excluded "
          f"{len(disp) - len(long):,} displaced with under 3 years or a missing tenure code "
          f"({int((disp.PTSD18TN < 0).sum())} missing)")
    rep = exclusion_report(df)
    print(f"displaced: earnings universe {len(earn):,} records ({earn.w.sum() / 1000:,.1f} thousand); excluded "
          f"{len(long) - len(earn):,} long-tenured, by rule in order: "
          + "; ".join(f"{x['rule']} {x['dropped']}" for x in rep["earnings_universe"]))
    cut = rep["age_cut"]
    print(f"displaced: {cut['rule']}: {cut['displaced']} displaced, {cut['long_tenured']} long-tenured and "
          f"{cut['not_displaced']} not-displaced records are outside the by-age tables")
    outside = rep["outside_universe"]
    print(f"displaced: {outside['rule']}: {outside['records']:,} records outside the supplement universe")
    print(f"displaced: sample rule: {SAMPLE_RULE}")
    miss = rep["missing_education"]
    print(f"displaced: {miss['rule']}: {miss['long_tenured']} long-tenured and {miss['not_displaced']} "
          f"not-displaced records are outside the education tables")
