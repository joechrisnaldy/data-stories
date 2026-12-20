# Data for this post

The data files stay out of the repository. Download each into this folder under the name below; `profile_data.py` checks each against the hash it records and stops if a file differs. The bls.gov and ilostat.ilo.org servers refused scripted downloads when these were captured, so the BLS files were taken from the Internet Archive's unmodified captures of the official addresses below (`https://web.archive.org/web/<timestamp>id_/<address>`); the hashes are of those copies.

- `oews_national_M2019.xlsx` and `oews_national_M2025.xlsx`: the national workbooks inside `https://www.bls.gov/oes/special-requests/oesm19nat.zip` and `https://www.bls.gov/oes/special-requests/oesm25nat.zip` (BLS Occupational Employment and Wage Statistics, May 2019 and May 2025)
- `oews_national_M2022.xlsx`: the national workbook inside `https://www.bls.gov/oes/special-requests/oesm22nat.zip` (May 2022, the earlier end year for the robustness check)
- `oews_mb3_2019a.zip`: `https://www.bls.gov/oes/special-requests/oes_mb3_2019a.zip` (the May 2019 research estimates recalculated with the MB3 method, the complete file)
- `oews_mb3_2020a.zip`: `https://www.bls.gov/oes/special-requests/oes_mb3_2020a.zip` (the May 2020 research estimates recalculated with the MB3 method, the complete file)
- `oews_2019_hybrid_structure.xlsx`: `https://www.bls.gov/oes/oes_2019_hybrid_structure.xlsx` (the occupation structure of the May 2019 estimates)
- `soc_2018_direct_match_title_file.xlsx`: `https://www.bls.gov/soc/2018/soc_2018_direct_match_title_file.xlsx` (Standard Occupational Classification 2018, direct match titles)
- `ep_education.xlsx`: `https://www.bls.gov/emp/ind-occ-matrix/education.xlsx` (BLS Employment Projections, education and training assignments and educational attainment by occupation)
- `cps_jan26pub.csv` and `cps_jan26rep.csv`: `https://www2.census.gov/programs-surveys/cps/datasets/2026/supp/jan26pub.csv` and `.../jan26rep.csv` (Current Population Survey, January 2026, with the Displaced Worker Supplement, and its replicate weights; documentation at `https://www2.census.gov/programs-surveys/cps/techdocs/cpsjan26.pdf`)
- `eloundou_occ_level.csv`: `https://raw.githubusercontent.com/openai/GPTs-are-GPTs/main/data/occ_level.csv` (occupation-level exposure scores released with Eloundou, Manning, Mishkin and Rock)
- `ilostat_EMP_TEMP_SEX_EDU_NB_A_IDN_USA.csv` and `ilostat_EMP_TEMP_SEX_EDU_NB_A_IDN_USA_labels.csv`: `https://rplumber.ilo.org/data/indicator/?id=EMP_TEMP_SEX_EDU_NB_A&ref_area=IDN+USA&format=.csv`, the second with `&type=both&lang=en` added (ILOSTAT, employment by sex and education, Indonesia and the United States)

Credits: occupation counts, education assignments and displaced-worker tables from the U.S. Bureau of Labor Statistics; Current Population Survey microdata from the U.S. Census Bureau; exposure scores from Eloundou, Manning, Mishkin and Rock (MIT licence); employment by education from ILOSTAT (International Labour Organization, CC BY 4.0). The analysis and the charts are the author's. This post is non-commercial, and no publisher of these data endorses it.
