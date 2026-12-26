# Documents stored more than once

Checked 2026-12-25 over every file under `sources/` and `data/`: identical bytes (sha256), the same canonical or og:url in stored HTML, one URL recorded for two folders in the provenance fragments, and near-identical text copies. No file was deleted. Cite and pin only the canonical copy. Paths are under `sources/`.

| Document | Canonical copy | Retired copies | How they match |
|---|---|---|---|
| Kemenkeu APBN KiTa deck, November 2026 (.pdf, .txt) | `pet-kemenkeu/kemenkeu-apbnkita-202611` | `ctx-kemenkeu/kemenkeu-apbnkita-202611` | same bytes |
| BIS terms of permitted use (.html, .txt) | `cpi-bis-docs/data_bis_help_legal` | `ctx-bis/bis-terms` | same bytes |
| Bank Indonesia home page (.html, .txt) | `ctx-bi/bi-home-20261225` | `cpi-bi-docs/bi_home_id` | same bytes |
| World Bank Indonesia Economic Prospects, December 2026 (.pdf, .txt) | `scen-worldbank/wb-iep-dec2026` | `ctx-worldbank/wb-iep-dec2026` | same bytes |
| OWRITE, 17 December 2026 (.html, .txt) | `scen-owrite/owrite-20261217` | `pet-news/owrite-20261217` | same bytes |
| ESDM release, 18 December 2026 (.html, .txt) | `pet-esdm/esdm-20261218-nataru` | `scen-esdm/esdm-20261218-nataru`, `en-esdm-tariff/esdm_20261218` | same URL, different bytes |
| ESDM release, fuel prices from 1 April 2016 (.html, .txt) | `pet-esdm/esdm-20160401-bbm` | `en-esdm-other/esdm-fuel-20160401` | same URL, different bytes |
| ESDM release, 3 September 2022 price rise (.html, .txt) | `pet-esdm/esdm-20220903-price-rise` | `en-esdm-other/esdm-fuel-20220903` | same URL, different bytes |
| IMF WEO October 2026 chapter 1 digest | `ctx-imf/imf-weo-202610-ch1-markdown.txt` | `ctx-imf/imf-weo-202610-ch1-markdown.md` | original and its text copy, same bytes; the digest is not quoted |
| IPB article extract | `ctx-ipb/ipb-20260924-id.parallel-extract.txt` | `ctx-ipb/ipb-20260924-id.parallel-extract.md` | original and its text copy |

## Retired paths still named on purpose

`scenarios.md` sections 9 and 11, `petrol.md` section on stored originals and `context.md` (retired files) name some retired copies to say they are not to be pinned or are kept on disk. They are records, not citations.

## Looked alike, not treated as duplicates

- `scen-esdm/esdm-migas-20220903` is the Ditjen Migas page carrying the 3 September 2022 statement: a different URL from the ESDM release. It is not quoted.
- `en-pln/pln-ta-2016-03.txt` and `pln-ta-2026-q4.txt` are identical near-empty text copies of two different scanned documents.
- The two files in `ilo-no-2025/` are identical empty responses to two different queries.
- The Bloomberg Technoz `-p1` and `-p2` files are two pages of one article.
- The dated `bbk-*` files in `pet-pertamina` and `pet-pertamina-checks` share a site URL but are different snapshots.
- The HEESI 2025 PDF is stored once, in `en-heesi-2025/`.
