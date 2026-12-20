# They Say AI Will Make New Jobs. Can the People Who Lose Theirs Reach Them?

A look at the claim that AI will create new jobs, asked from the side of the people who lose theirs. It uses BLS occupation counts (Occupational Employment and Wage Statistics: the May {{close.start_year:year}} research estimates recalculated with the MB3 method, and the May {{close.end_year:year}} release) with BLS's typical entry education for each occupation, the Current Population Survey's Displaced Worker Supplement (U.S. Census Bureau), the occupation exposure scores released with Eloundou, Manning, Mishkin and Rock, and employment by education from ILOSTAT. Across {{main_test.n:int}} occupations, {{main_test.added_ba_plus_share:pct1}} percent of the jobs added in growing occupations were in occupations that typically need a bachelor's degree or more to enter, against {{main_test.lost_ba_plus_share:pct1}} percent of the jobs lost in shrinking ones. Long-tenured displaced workers aged {{displaced.age_prime.from:int}} to {{displaced.age_prime.to:int}} were unemployed at {{displaced.by_age.25_to_54.unemployed_share.displaced.share:pct1}} percent ({{displaced.by_age.25_to_54.unemployed_share.displaced.n:int}} in the sample), against {{displaced.by_age.25_to_54.unemployed_share.not_displaced.share:pct1}} percent of workers who were not displaced ({{displaced.by_age.25_to_54.unemployed_share.not_displaced.n:int}}), and the long-tenured displaced with a degree were not unemployed less often than those with high school or less; counting the displaced of any tenure at those ages, degree holders were back at work more often. Exposure to large language models peaks among occupations entered with a bachelor's degree. The data show which occupations grew and shrank and which are exposed, not whether AI had a hand in any of it.

## Files

| File | What it is |
|---|---|
| `profile_data.py` | checks each data file against its recorded hash |
| `occupations.py` | the shared occupation sample: the start and end OEWS years matched by occupation code, with entry education and exposure scores, each dropped code listed with its reason |
| `displaced.py` | the displaced-worker groups from the CPS supplement, with replicate-weight standard errors |
| `education_mix.py` | employment by education level for Indonesia and the United States from ILOSTAT |
| `build_analysis.py` | computes the figures the post states into `results.json`, each with its n and sample id |
| `make_charts.py` | draws the charts in `charts/` from `results.json` |
| `store_text.py` | writes the plain-text copy of each stored source document that the gate's source check reads |
| `test_*.py` | the tests: `python3 -m unittest` |
| `sources/` | the stored source documents and their text copies, kept out of the repository |
| `docs/` | the design, the dataset vet, the provenance audit and the source records |

## Reproduce

From this folder, with the data files in `data/` (see `data/README.md`) and the arXiv paper by Eloundou, Manning, Mishkin and Rock (`https://arxiv.org/abs/2303.10130v5`) saved as `sources/eloundou/arxiv_2303.10130v5.pdf`: `python3 store_text.py` (it needs `pdftotext`), then `python3 build_analysis.py`, then `python3 make_charts.py`.
