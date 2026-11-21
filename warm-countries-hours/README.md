# Do people in warm countries really chill? I counted the hours

A test of the popular belief that warm countries are poorer because people there work less. It uses 136 countries with hours worked and employment from labour force surveys (ILOSTAT), GDP per person and population by age (World Bank) and average temperature (CRU CY 4.10, University of East Anglia). Warmer countries work longer weeks, about 1.7 more hours a week per 10 degrees. Comparing the warm group of countries (averaging 25.5 degrees C or more) with the cold group (10.3 degrees C or less), GDP per hour worked makes up 93 percent of the gap in GDP per person, in log terms, while the longer hours narrow it.

## Files

| File | What it is |
|---|---|
| `profile_data.py` | reads the data files (frozen by their recorded hashes), matches countries and holds the sample rule; run alone, it prints the sample and the countries left out |
| `model.py` | the split of GDP per person into parts, the gap between groups of countries, and the fitted slope |
| `test_model.py` | the model's tests: `python3 -m unittest test_model` |
| `build_analysis.py` | computes the figures the post states into `results.json` |
| `make_charts.py` | draws the charts in `charts/` from `results.json` |
| `docs/` | the design, the provenance audit and the source records |

## Reproduce

From this folder, with the data files in `data/` (see `data/README.md`): `python3 build_analysis.py`, then `python3 make_charts.py`.
