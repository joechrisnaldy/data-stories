# The Math Isn't Mathing. Has Indonesian Pay Kept Up With Prices?

Has the monthly pay of Indonesian employees kept up with prices, and with rice, petrol and electricity? From {{years.after_jump:year}} to {{years.pay_last:year}}, average pay after inflation was flat at best. In {{years.pay_last:year}} a month's average pay bought {{rice.pihps.windows.2018_2024.fall_pct:dec1}} percent less rice than in {{years.rice_first:year}}, and less petrol, but more electricity.

The pay survey changed several times. Charts and results mark every break, and `results.json` names the breaks each change crosses.

## Files

| File | What it is |
|---|---|
| `profile_data.py` | checks each data file against its recorded hash |
| `windows.py` | the survey breaks, and the functions that turn years into a change |
| `cpi.py` | the consumer price index from Bank Indonesia's workbook, chained across its base years, beside the BIS series |
| `pay.py` | ILOSTAT pay, real pay, the survey rounds and the typical raise |
| `rice.py` | rice prices from Bank Indonesia and from the FAO, kept as separate series |
| `energy.py` | petrol and electricity prices, and what a month's pay buys of each |
| `build_analysis.py` | computes the figures the post states into `results.json` |
| `make_charts.py` | draws the charts in `charts/` from `results.json` |
| `check_provenance.py` | finds each stored quote in its stored document |
| `assemble_docs.py` | builds the provenance audit, the data notes and the hash table from `docs/prov/` |
| `store_text.py` | writes the plain-text copy of each stored source document |
| `test_*.py` | the tests: `python3 -m unittest` |
| `docs/` | the design, the dataset vet, the provenance audit and the source records |

The data files and the stored sources are kept out of the repository; `data/README.md` says where each comes from.

## Reproduce

From this folder, with the data files in `data/`: `python3 profile_data.py`, then `python3 build_analysis.py`, then `python3 make_charts.py`.

## Licences

The FAO rice prices are listed under `CC BY-NC-SA 4.0`; figures and chart lines derived from them carry the same terms. ILOSTAT data are under `CC BY 4.0`. The World Bank report is under `CC BY-NC 3.0 IGO`. Some tariff months are documented by PLN alone, whose terms do not allow publishing them, so those tariffs are left out of `results.json`.
