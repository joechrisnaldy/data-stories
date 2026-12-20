"""Data profile for Post 34: US occupation counts, entry education, displaced workers, AI exposure and ILOSTAT.

Each data file in data/ is frozen by its SHA-256 (docs/data-README.src.md says where each comes from); a file that
does not match stops the script. Every variable is defined in docs/provenance-audit.md. Run on its own, this checks
every hash: python3 profile_data.py
"""
import hashlib
import os
import sys
from collections.abc import Iterable

BASE = os.path.dirname(os.path.abspath(__file__))
DATA = os.path.join(BASE, "data")
SID_LENGTH = 12
FILES = {
    "oews_2019": ("oews_national_M2019.xlsx", "e49bae66ebe30db52125c3afe850e6a7a159bcdb97644c16fd7936e18c14c787"),
    "oews_2025": ("oews_national_M2025.xlsx", "852250997ceff9b721ff68f63e877d818f9c1ec8b1b69dd367958faedd5282b2"),
    "oews_2022": ("oews_national_M2022.xlsx", "19aadce804696b04d3df63215b89e112a9956c7ea3da7d5e23bd4ab1ad8d6a99"),
    "oews_mb3_2019": ("oews_mb3_2019a.zip", "d98418d3d1ed94ae91ba6a0d7e2f19af811b18c3315f0c4e197238217cf50b7d"),
    "oews_mb3_2020": ("oews_mb3_2020a.zip", "4bd5f184f5a583fdaaaa3cd86d8ba1a4ebe33207880a8a7425a29c363e5e5fe2"),
    "hybrid_2019": ("oews_2019_hybrid_structure.xlsx",
                    "e05fa72e04564f639f7c45bd23add2669dbdf3d741a147910ea18843940597ac"),
    "soc_titles": ("soc_2018_direct_match_title_file.xlsx",
                   "f465e9a3de3146b6fcb7ad6e221156031dc57967c683cc5647f59d2144dbc8a5"),
    "ep_education": ("ep_education.xlsx", "67b78dbccc8d6002e6c30f39a75d381380e2e9347bd2d87d71c3c98e7f36a531"),
    "cps": ("cps_jan26pub.csv", "f5bd33c7033a507e80522de301c61b2df246ba3f6be9ba734824b8ccfec10282"),
    "cps_rep": ("cps_jan26rep.csv", "388b779763480cdf29fdaf8fbcfc9de7f45906ba176650ea123a69381c766632"),
    "exposure": ("eloundou_occ_level.csv", "40c74f53de40aec91c0017d80690cbba915f83a8bb414bcf2f884692f1749acb"),
    "ilostat": ("ilostat_EMP_TEMP_SEX_EDU_NB_A_IDN_USA.csv",
                "f931c87af0e4d2c534a4e8106c21cae486cf4d3494e95b3b77793a37b64929d0"),
    "ilostat_labels": ("ilostat_EMP_TEMP_SEX_EDU_NB_A_IDN_USA_labels.csv",
                       "02c520599feb15ab7e67b7d9fb9cb479e19a92238748f3e121a2249e0f9ab62f"),
}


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


def main() -> int:
    import displaced
    import occupations  # imported here: occupations imports this module, so a top-level import would be circular

    bad = 0
    for key, (name, _) in FILES.items():
        try:
            full = path(key)
        except DataMismatch as err:
            print("FAIL", err)
            bad += 1
            continue
        print(f"ok   {key:15} {name} ({os.path.getsize(full):,} bytes)")
    print(f"{len(FILES) - bad} of {len(FILES)} data files match their recorded hash")
    if not bad:
        occupations.profile()
        displaced.profile()
    return 1 if bad else 0


if __name__ == "__main__":
    sys.exit(main())
