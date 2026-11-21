"""Data profile for Post 33: survey hours, employment, GDP, population and temperature by country.

Each data file in data/ is frozen by its SHA-256 (docs/data-README.src.md says where each comes from); a file that
does not match stops the script. Every variable is defined in docs/provenance-audit.md. The one sample rule lives here
(sample()), and build_analysis.py imports it. Run on its own, this prints the sample's coverage and every dropped
country with its reason: python3 profile_data.py
"""
import hashlib
import json
import os
import re
import zipfile

import pandas as pd

BASE = os.path.dirname(os.path.abspath(__file__))
FILES = {
    "hours": ("ilo_hours_HOW_TEMP_SEX_ECO_NB_A.csv", "ad0ec2c381cdc8f5453799bf09b2a1ab17f498c8a3a4fa28a0071961be2d83d1"),
    "emp": ("ilo_emp_ratio_EMP_DWAP_SEX_AGE_RT_A.csv", "bb19c41d2d9852f85efcd2dfcdcbcea9fef128c7a3aff4c85393e8f80d270d87"),
    "gdp": ("wb_NY.GDP.PCAP.PP.KD.json", "23a2e93a27aa7261fd3ec369edeaeb0d9aef69f4bbec0d438ea18541765cdbb7"),
    "young": ("wb_SP.POP.0014.TO.ZS.json", "b9aedc6a2f3d8885976369aa6ecabf7ad091046975fbb1ce2e43206a0113e154"),
    "pop": ("wb_SP.POP.TOTL.json", "a7b2eb3a5cbb6c80bb014916a3f8edf5d271dd5a7426b68087d684061fa30b6b"),
    "countries": ("wb_countries.json", "c9acf3932785191a649cbc04c3056af4cf64a236e5c3b49d49be25ddb0440bce"),
    "land": ("wb_AG.LND.TOTL.K2.json", "44e741fe1bc7bc59c7e0e0cef044a9404fc7156ac8b102dcb33818ad240eb9ee"),
    "cru": ("cru_cy_4.10_tmp.zip", "0a0a6799304eb40e0b3dc2f959d7b8f53db398c55f4d891ae50f4b92d6fd806e"),
}
SURVEY = "BA"                   # ILOSTAT source type prefix of labour force surveys
SEX = "SEX_T"                   # both sexes
ACTIVITY = "ECO_SECTOR_TOTAL"   # all economic activities
AGE = "AGE_YTHADULT_YGE15"      # employment-to-population ratio for ages 15 and over
AGE_FROM = 15                   # that age base; the working-age share is the population aged 15 and over
YEARS = (2015, 2024)            # the window; the latest year in it is used
PANDEMIC = (2020, 2021)         # avoided when the window holds another year
NORMALS = (1991, 2020)          # the climate normal period for temperature
KEYS = ["ref_area", "source", "time"]
ILO_TO_WB = {"KOS": "XKX"}      # ILOSTAT codes Kosovo KOS; the World Bank, and so the CRU match, use XKX
USUAL_OR_MEDIAN = ("T33:394", "T8:128")  # ILOSTAT notes 'Hours usually worked' and 'Central tendency: Median'
BREAK = "I11:"                  # ILOSTAT's break-in-series notes
AGE_COVERAGE = ("T2:", "T3:")   # ILOSTAT source notes on the ages a survey covers (minimum age, maximum age)
RISE_PP = 20                    # a survey year whose employment ratio rises more than this many percentage points
                                # above the same survey's previous year, with no break in series noted, is skipped:
                                # no noted definition change raises the ratio (excluding own-use production lowers it)
# CRU file names that do not match a World Bank name after normalisation, one country each
CRU_NAMES = {
    "Bahamas": "BHS", "Bosnia-Herzegovinia": "BIH", "Brunei": "BRN", "Ivory_Coast": "CIV", "Curacao_Isl": "CUW",
    "Grand_Cayman": "CYM", "Czech_Republic": "CZE", "Egypt": "EGY", "Gambia": "GMB", "Hong_Kong": "HKG",
    "Iran": "IRN", "Kyrgyzstan": "KGZ", "South_Korea": "KOR", "Laos": "LAO", "Macau": "MAC", "Macedonia": "MKD",
    "Russia": "RUS", "Somalia": "SOM", "Slovakia": "SVK", "Swaziland": "SWZ", "East_Timor": "TLS", "Turkey": "TUR",
    "USA": "USA", "Central_African_Rep": "CAF", "Congo": "COG", "DR_Congo": "COD", "Cape_Verde_Isl": "CPV",
    "Sao_Tome_+_Principe": "STP", "Solomon_Isl": "SLB", "Marshall_Isl": "MHL", "Syria": "SYR", "Yemen": "YEM",
    "Venezuela": "VEN", "Puerto_Rica": "PRI", "North_Korea": "PRK", "St_Vincent": "VCT", "Faeroes": "FRO",
    "Vanatu": "VUT", "Palau_Isl": "PLW", "Nauru": "NRU", "Northern_Marianas": "MNP",
}


def path(key: str) -> str:
    name, digest = FILES[key]
    p = os.path.join(BASE, "data", name)
    with open(p, "rb") as f:
        if hashlib.sha256(f.read()).hexdigest() != digest:
            raise SystemExit(f"{p} does not match its frozen SHA-256; see docs/data-README.src.md")
    return p


def codes(note) -> list:
    """ILOSTAT note codes of one row: 'T8:128_T33:394' gives ['T8:128', 'T33:394']; an empty note gives none."""
    return [] if pd.isna(note) else str(note).split("_")


def to_wb_codes(d: pd.DataFrame) -> pd.DataFrame:
    return d.assign(ref_area=d["ref_area"].replace(ILO_TO_WB))


def ilo(key: str, classif: str) -> pd.DataFrame:
    d = pd.read_csv(path(key), encoding="utf-8-sig", low_memory=False)
    keep = (d["sex"] == SEX) & (d["classif1"] == classif) & d["source"].astype(str).str.startswith(SURVEY)
    d = to_wb_codes(d[keep].assign(time=lambda x: x["time"].astype(int)))
    return d[["ref_area", "source", "time", "obs_value", "note_indicator", "note_source"]]


def other_age_range(note) -> bool:
    """True when a row's source notes say the survey covers another age range than the indicator's."""
    return any(c.startswith(AGE_COVERAGE) for c in codes(note))


def mean_hours_actually_worked(h: pd.DataFrame) -> pd.DataFrame:
    """Hours rows that are means of hours actually worked: rows noted as usual hours or as a median are left out."""
    noted = h["hours_note"].apply(lambda n: any(c in USUAL_OR_MEDIAN for c in codes(n)))
    return h[~noted]


def plausible_employment(e: pd.DataFrame) -> pd.DataFrame:
    """Employment rows without an unexplained rise: a year more than RISE_PP points above the same survey's
    previous year, with no break in series noted, is left out."""
    e = e.sort_values(KEYS)
    rise = e["emp_ratio"] - e.groupby(["ref_area", "source"])["emp_ratio"].shift(1)
    broken = e["emp_note"].apply(lambda n: any(c.startswith(BREAK) for c in codes(n)))
    return e[~((rise > RISE_PP) & ~broken)]


def pairs(h: pd.DataFrame, e: pd.DataFrame) -> pd.DataFrame:
    """Hours and employment from the same survey and year, inside the window."""
    d = h.merge(e, on=KEYS)
    return d[d["time"].between(*YEARS)]


def dropped_with_reasons(stages: list) -> list:
    """Each country present at one stage and missing from the next, with the reason of the stage that lost it."""
    out = []
    for (_, before), (reason, after) in zip(stages, stages[1:]):
        out += [{"code": c, "reason": reason} for c in sorted(set(before["ref_area"]) - set(after["ref_area"]))]
    return out


def wb(key: str, name: str) -> pd.DataFrame:
    with open(path(key), encoding="utf-8") as f:
        rows = json.load(f)[1]
    return pd.DataFrame([{"ref_area": r["countryiso3code"], "time": int(r["date"]), name: r["value"]}
                         for r in rows if r["value"] is not None and r["countryiso3code"]])


def economies() -> dict:
    """World Bank economies (aggregates excluded): ISO3 code to name."""
    with open(path("countries"), encoding="utf-8") as f:
        return {c["id"]: c["name"] for c in json.load(f)[1] if c["region"]["value"] != "Aggregates"}


def temperatures() -> tuple:
    """Mean annual temperature over the normal period per ISO3 code, and the CRU names left unmatched."""
    norm = lambda s: re.sub(r"[^a-z]", "", s.lower())  # noqa: E731
    by_name = {norm(n): code for code, n in economies().items()}
    temps, unmatched = {}, []
    with zipfile.ZipFile(path("cru")) as z:
        for member in sorted(z.namelist()):
            if not member.endswith(".tmp.per"):
                continue
            name = member.split("/")[-1].split(".")[5]
            code = CRU_NAMES.get(name) or by_name.get(norm(name))
            if not code:
                unmatched.append(name)
                continue
            lines = z.read(member).decode("latin-1").splitlines()[4:]
            ann = [float(r.split()[17]) for r in lines
                   if len(r.split()) >= 18 and NORMALS[0] <= int(r.split()[0]) <= NORMALS[1]]
            temps[code] = sum(ann) / len(ann)
    return temps, unmatched


def inputs() -> tuple:
    h = ilo("hours", ACTIVITY).rename(columns={"obs_value": "hours", "note_indicator": "hours_note",
                                               "note_source": "hours_source_note"})
    e = ilo("emp", AGE).rename(columns={"obs_value": "emp_ratio", "note_indicator": "emp_note",
                                        "note_source": "emp_source_note"})
    return h, e


def sample() -> tuple:
    """One row per country: the latest year in the window with survey hours, employment, GDP and population by age,
    avoiding pandemic years where another year exists; temperature joined by code. Returns the kept rows and every
    country with survey hours and employment in the window that was dropped, each with its reason."""
    h_all, e_all = inputs()
    h, e = mean_hours_actually_worked(h_all), plausible_employment(e_all)
    in_window = [set(x.loc[x["time"].between(*YEARS), "ref_area"]) for x in (h_all, e_all)]
    stages = [("", pd.DataFrame({"ref_area": sorted(in_window[0] & in_window[1])})),
              ("no year in the window with hours and employment from the same survey", pairs(h_all, e_all)),
              ("hours only as hours usually worked or a median", pairs(h, e_all)),
              ("employment ratio skipped as an unexplained rise", pairs(h, e))]
    d = stages[-1][1].merge(wb("gdp", "gdp_pc"), on=["ref_area", "time"])
    d = d.merge(wb("young", "young_pct"), on=["ref_area", "time"]).merge(wb("pop", "population"), on=["ref_area", "time"])
    stages.append(("no World Bank GDP per person, age structure or population in its survey years", d))
    d = d.assign(ok=~d["time"].isin(PANDEMIC)).sort_values(["ref_area", "ok", "time"])
    d = d.drop_duplicates("ref_area", keep="last")
    temps, _ = temperatures()
    d = d.assign(temp=d["ref_area"].map(temps)).dropna(subset=["temp"]).drop(columns="ok").reset_index(drop=True)
    stages.append(("no CRU country file", d))
    return d, dropped_with_reasons(stages)


def whole_number_years(kept: pd.DataFrame, min_cells: int = 5) -> set:
    """Kept countries whose chosen survey-year reports every hours cell (all sexes and activities, at least min_cells)
    as a whole number, a sign of rounding or of medians that ILOSTAT does not note."""
    d = pd.read_csv(path("hours"), encoding="utf-8-sig", low_memory=False)
    d = to_wb_codes(d[d["source"].astype(str).str.startswith(SURVEY)].assign(time=lambda x: x["time"].astype(int)))
    cells = d.merge(kept[KEYS], on=KEYS).dropna(subset=["obs_value"])
    whole = cells.groupby("ref_area")["obs_value"].agg(lambda v: len(v) >= min_cells and bool((v % 1 == 0).all()))
    return set(whole[whole].index)


def skipped_rows(kept_codes: set) -> list:
    """Rows inside the window that the input rules leave out, for the kept countries."""
    h_all, e_all = inputs()
    h_out = h_all.drop(mean_hours_actually_worked(h_all).index)
    e_out = e_all.drop(plausible_employment(e_all).index)
    rows = [(r.ref_area, r.time, "hours usually worked or a median") for r in h_out.itertuples()]
    rows += [(r.ref_area, r.time, "employment ratio, an unexplained rise") for r in e_out.itertuples()]
    return sorted(r for r in rows if r[0] in kept_codes and YEARS[0] <= r[1] <= YEARS[1])


def main() -> None:
    kept, dropped = sample()
    _, unmatched = temperatures()
    print(f"kept {len(kept)} countries; years {kept['time'].value_counts().sort_index().to_dict()}")
    print("dropped, with reasons:")
    for x in dropped:
        print(f"  {x['code']}: {x['reason']}")
    print("rows the input rules leave out, for kept countries, inside the window:")
    for code, year, why in skipped_rows(set(kept["ref_area"])):
        print(f"  {code} {year}: {why}")
    print(f"CRU files not matched to an economy ({len(unmatched)}): {unmatched}")
    print(kept.sort_values("temp")[["ref_area", "time", "hours", "emp_ratio", "gdp_pc", "temp"]].to_string())


if __name__ == "__main__":
    main()
