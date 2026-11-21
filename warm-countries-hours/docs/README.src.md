# Do people in warm countries really chill? I counted the hours

A test of the popular belief that warm countries are poorer because people there work less. It uses {{sample.n:int}} countries with hours worked and employment from labour force surveys (ILOSTAT), GDP per person and population by age (World Bank) and average temperature (CRU CY 4.10, University of East Anglia). Warmer countries work longer weeks, about {{hours.per10:dec1}} more hours a week per {{hours.per_degrees:int}} degrees. Comparing the warm group of countries (averaging {{split.warm_bound:dec1}} degrees C or more) with the cold group ({{split.cold_bound:dec1}} degrees C or less), GDP per hour worked makes up {{split.gdp_per_hour.pct_of_gap_abs:dec0}} percent of the gap in GDP per person, in log terms, while the longer hours narrow it.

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
