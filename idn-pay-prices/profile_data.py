"""Data files for Post 35: Indonesian pay against prices.

Each data file in data/ is frozen by its SHA-256 (docs/data-README.src.md says where each comes from); a file that
does not match stops the script. The FILES table is written by assemble_docs.py from docs/prov/<group>-files.json and
the files on disk; never edit it by hand. Every variable is defined in docs/provenance-audit.md. Run on its own,
this checks every hash and every provenance quote: python3 -I profile_data.py
"""
import csv
import hashlib
import os
import subprocess
import sys
from collections.abc import Iterable

BASE = os.path.dirname(os.path.abspath(__file__))
DATA = os.path.join(BASE, "data")
SID_LENGTH = 12

# BEGIN FILES (written by assemble_docs.py)
FILES: dict = {
    "ilostat_EAR_EMTA_SEX_NB_A_IDN": ("ilostat_EAR_EMTA_SEX_NB_A_IDN.csv",
            "3e612c20272b6242b879aa4c24bb07e1c87d28ec411073ae61a8849bc3846b03"),
    "ilostat_EAR_EMTM_SEX_NB_A_IDN": ("ilostat_EAR_EMTM_SEX_NB_A_IDN.csv",
            "755cf0325949a821003e2af7e9533a012335f4d30e69aaea220aa89b1077a834"),
    "ilostat_EAR_EMTA_SEX_NB_Q_IDN": ("ilostat_EAR_EMTA_SEX_NB_Q_IDN.csv",
            "b5620d8444a2028c79f9a803d8a3f15ee65e460c51a86dc6242e857b6894bfaf"),
    "ilostat_note_indicator_en": ("ilostat_note_indicator_en.csv",
            "d215eaa862f730403990682ed98f869b228eb992d0312b2525d615bf46d60cd4"),
    "ilostat_obs_status_en": ("ilostat_obs_status_en.csv",
            "9035f5213171a0874919548bdb17e6e3d7bd1590527d8eb2df1a1ad267564249"),
    "ilostat_note_source_en": ("ilostat_note_source_en.csv",
            "8809293820428c3ff4c4fab159fdafd9c6a2d99d9e881b30c558540a2b6d1102"),
    "ilostat_EMP_TEMP_SEX_STE_NB_A_IDN": ("ilostat_EMP_TEMP_SEX_STE_NB_A_IDN.csv",
            "d454c70756e287aa0fe6eda42e6dc78ea8e529f3c7f7142ee17799611537a0b0"),
    "bps_wages": ("bps_wages.csv",
            "6af7a6b2794c1c6853cccf2bde10b4113501e27ee585ded8e88769e8723e4045"),
    "bi_seki_TABEL8_1": ("bi_seki_TABEL8_1.xls",
            "161dde69c57a5c54e91c9b1e36c610df5675d103b1c8d9420f917d7ba7f269fd"),
    "bis_cpi_long_id": ("bis_cpi_long_id.csv",
            "fb69e4dcc00b4eac40c5910895d5b383c5dd2073f473b9994ed91c09fe9e08f9"),
    "bi_pihps_rice_daily_2018": ("bi_pihps_rice_daily_2018.json",
            "7fc8191d5f49ed81cba223152bb545c8550ba35726634366f9f5218b3cdbfc8b"),
    "bi_pihps_rice_monthly_t3_2018": ("bi_pihps_rice_monthly_t3_2018.json",
            "eaf7116282ece842a1f16334763710f0287ca877f6c9b0073ebe9ed6f70d0898"),
    "bi_pihps_rice_daily_2019": ("bi_pihps_rice_daily_2019.json",
            "514e8841966f9d3176cc9f93346c857bc8102c30389350e8946f24719b6bdd98"),
    "bi_pihps_rice_monthly_t3_2019": ("bi_pihps_rice_monthly_t3_2019.json",
            "bf0ccf01427a5ae09877bfe81e61223955ec30327d013575ef896a3044a4cede"),
    "bi_pihps_rice_daily_2020": ("bi_pihps_rice_daily_2020.json",
            "d8550ea322f54848efbaaae71effffdbc2d984db44a993d25443c12e51fa79cb"),
    "bi_pihps_rice_monthly_t3_2020": ("bi_pihps_rice_monthly_t3_2020.json",
            "a481e4d8f6d50b2c3c5ec610505a11945aa18e66d4022e85980fab58fbe4ed68"),
    "bi_pihps_rice_daily_2021": ("bi_pihps_rice_daily_2021.json",
            "6002b6bb789ff8a2fb16042e86a3ad8ccec42a88f554386a90a56357320b2e1e"),
    "bi_pihps_rice_monthly_t3_2021": ("bi_pihps_rice_monthly_t3_2021.json",
            "ca3b3d539a1cc27a01458d28b2fe2343635c9cbfdd1896c0b6b5325e4398527c"),
    "bi_pihps_rice_daily_2022": ("bi_pihps_rice_daily_2022.json",
            "b076026029f2495ac47bd9264aead6ebbcb60409680ec2224ebfcfb79b97b514"),
    "bi_pihps_rice_monthly_t3_2022": ("bi_pihps_rice_monthly_t3_2022.json",
            "fb3a12ee997b2ddb697769276531fefc162b35bc3b6cca6f4007218895154126"),
    "bi_pihps_rice_daily_2023": ("bi_pihps_rice_daily_2023.json",
            "8acc589d63ce0c9a97281715d415b7723dab365016dbec8d31046ea18b7f53b1"),
    "bi_pihps_rice_monthly_t3_2023": ("bi_pihps_rice_monthly_t3_2023.json",
            "e8720204a51375cc7482fb906bbbbe8332730e09ac9923c1a597fd9df0b21da1"),
    "bi_pihps_rice_daily_2024": ("bi_pihps_rice_daily_2024.json",
            "a97e43e84efed1400825289d603e1da361c02fe66c9869f11fc63a8279dba25b"),
    "bi_pihps_rice_monthly_t3_2024": ("bi_pihps_rice_monthly_t3_2024.json",
            "400048e1f640a4b8bba7a52778b8c5d5ed4fad60b79d220e5f9ebd18ebed7290"),
    "bi_pihps_rice_daily_2025": ("bi_pihps_rice_daily_2025.json",
            "8afe2e24c0970ac1ad19e1cbf5c86483c4df875e59a35aca8c1d98f8242fa0c0"),
    "bi_pihps_rice_monthly_t3_2025": ("bi_pihps_rice_monthly_t3_2025.json",
            "aa854b35129673268aa7e4c6069d84d63c8fab147ef87ba1a2831d8bd248487c"),
    "bi_pihps_rice_daily_2026": ("bi_pihps_rice_daily_2026.json",
            "41f5998c76f57d2ee10958d60ba514bb2db778e2a060aa36fc0b8b78f7d36314"),
    "bi_pihps_rice_monthly_t3_2026": ("bi_pihps_rice_monthly_t3_2026.json",
            "063fca53feb6749145fdb32c00093764b57ff908ca12ef45de87ca705690d328"),
    "fao_fpma_rice_national": ("fao_fpma_rice_national.json",
            "e5c89ad742561576d9951fb710194740e926cf77fada02eaee4d596c2a0489a0"),
    "fao_fpma_market_2030": ("fao_fpma_market_2030.json",
            "96f31d72ba490a647e94aea5e7e24fac28f3e3e4127bdd1cd63b91e8d025366a"),
    "fao_fpma_wheatflour_national": ("fao_fpma_wheatflour_national.json",
            "1b211b408b0609614b547b2ce553da87347248ddcae5cacb9e432309946f04f4"),
    "fao_fpma_series_idn": ("fao_fpma_series_idn.json",
            "d881abbb09784f4d9c94730afebd9ecb96f01ccd8a2c4cccb0b82020228aea6c"),
    "heesi_t44": ("heesi_t44.csv",
            "c44e59354e72868055888b11fb119c9fc277e1bff70c8f3e678513f2407d0748"),
    "heesi_conversion": ("heesi_conversion.csv",
            "edd43a829c2a9fcafed934ca52c373a30908d5c81677a4c48245d872d57f924d"),
    "tariff_1300va": ("tariff_1300va.csv",
            "7c4a2f35a4c34a41812083cceb8038ea8cc4da877aab1527efd23dce743de0ba"),
    "petrol_prices": ("petrol_prices.csv",
            "41c3db566012e3abe98dd184e4e45b4121d3fe1417f57f10bedc13963f1faced"),
    "heesi_fuel_sales": ("heesi_fuel_sales.csv",
            "c9e361f0ad42014a060d67489db6b4ab7a7a3eaba923a0fb015fa5f2329c0de5"),
    "scenarios": ("scenarios.csv",
            "9d27a4ffd72fdc7cc62aebef57f218e3ef659349270718e5f4e9150b5fcd20ae"),
}
# END FILES


class DataMismatch(Exception):
    """A data file is missing or differs from the file the post was built on."""


def sha256(path: str) -> str:
    digest = hashlib.sha256()
    with open(path, "rb") as handle:
        for block in iter(lambda: handle.read(1 << 20), b""):
            digest.update(block)
    return digest.hexdigest()


def path(key: str) -> str:
    """The checked path of one data file; raises DataMismatch if it is missing or its hash differs."""
    name, expected = FILES[key]
    full = os.path.join(DATA, name)
    if not os.path.exists(full):
        raise DataMismatch(f"missing data file {name}: see docs/data-README.src.md")
    actual = sha256(full)
    if actual != expected:
        raise DataMismatch(f"{name} has sha256 {actual}, expected {expected}")
    return full


def sid(ids: Iterable[object]) -> str:
    """Sample id: first 12 hex characters of the sha256 of the sorted ids joined by commas."""
    joined = ",".join(sorted(str(item) for item in ids))
    return hashlib.sha256(joined.encode("utf-8")).hexdigest()[:SID_LENGTH]


def rows(key: str) -> list[dict]:
    """The rows of a transcribed CSV, checked against its hash."""
    with open(path(key), encoding="utf-8", newline="") as handle:
        return list(csv.DictReader(handle))


def main() -> int:
    if not FILES:
        print("NO FILES: run assemble_docs.py first")
        return 1
    for key in FILES:
        path(key)
    listed = {name for name, _ in FILES.values()}
    unlisted = sorted(n for n in os.listdir(DATA) if n != "README.md" and n not in listed)
    if unlisted:
        print("data files not in FILES: " + ", ".join(unlisted))
        return 1
    print(f"{len(FILES)} data files match their sha256")
    return subprocess.run([sys.executable, "-I", os.path.join(BASE, "check_provenance.py")]).returncode


if __name__ == "__main__":
    sys.exit(main())
