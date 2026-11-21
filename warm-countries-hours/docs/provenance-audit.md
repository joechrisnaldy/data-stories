# Provenance audit: Post 33 (warm-countries-hours)

Every variable the post leans on, with the defining document, its page or place and the verbatim quote. The
documents are stored under `sources/` (gitignored), each in its own folder. A data file's label is not a definition:
each variable below is defined by its publisher's own description.

## 1. Hours: mean weekly hours actually worked per employed person (ILOSTAT, HOW_TEMP_SEX_ECO_NB_A)

- Series label (the label file, `sources/ilo-hours/HOW_TEMP_SEX_ECO_NB_A.csv`): "Average weekly hours actually worked
  per employed person by sex and economic activity". The post uses both sexes (`SEX_T`), all economic activities
  (`ECO_SECTOR_TOTAL`) and labour force surveys (source type `BA`, labelled "LFS - Labour Force Survey").
- ILOSTAT's description of wages and working time statistics (`sources/ilo-definitions/wages-working-time.html`, an
  Internet Archive capture of ilostat.ilo.org, whose server refused the direct download): the database holds "mean
  weekly hours actually worked per employed person"; and "Measures may therefore reflect hours actually or usually
  worked in the main job or in all jobs." Most countries in the sample carry the note "Job coverage: Main job currently
  held" (code `T11:142`); the build reports the result for those countries alone.
- What hours actually worked are (International Labour Office, 2008, `sources/ilo-icls-working-time/doc.pdf`):
  - PDF page 22 (printed page 16): "Hours actually worked is the time persons spend in the performance of activities that contribute to the
    production of goods and services during a specified reference period."
  - PDF page 12 (printed page 6), in the existing international standard the report reproduces: statistics of hours actually worked
    "should exclude: (a) hours paid for but not worked, such as paid annual leave, paid public holidays, paid sick
    leave".
  - PDF page 8 (printed page 2): "some countries provide annual averages taking into account paid leave, public holidays and other types of
    irregular absence from work". So leave is not worked time, and countries differ in whether weeks of leave enter
    an average; the post says so.

## 2. Employment: employment-to-population ratio (ILOSTAT, EMP_DWAP_SEX_AGE_RT_A)

- ILOSTAT's employment-to-population ratio page (`sources/ilo-definitions/emp-ratio-topic.html`, an Internet Archive
  capture): "The employment-to-population ratio is the share of persons who are employed as a percent of the total
  of working-age population."
- Age base: the series row used is "Age (Youth, adults): 15+" (code `AGE_YTHADULT_YGE15`), from the same labour force
  survey and year as the hours.

## 3. GDP per person and population (World Bank, World Development Indicators)

From the World Bank's indicator metadata (`sources/worldbank/*.meta.json`):
- NY.GDP.PCAP.PP.KD, "GDP per capita, PPP (constant 2021 international $)": "This indicator provides values for gross
  domestic product (GDP) per person expressed in constant international dollars, converted by purchasing power
  parities (PPPs)."
- SP.POP.0014.TO.ZS, "Population ages 0-14 (% of total population)": "Population between the ages 0 to 14 as a
  percentage of the total population." The working-age share used in the split is 100 minus this, the share aged 15
  and over, matching the employment ratio's age base.
- SP.POP.TOTL, "Population, total": "The values shown are midyear estimates."
- AG.LND.TOTL.K2, land area, used only to drop the largest countries in a robustness check.

## 4. Temperature (CRU CY 4.10, University of East Anglia)

From the dataset's read-me (`sources/cru-cy-4.10/Read_Me_CRU_CY.txt`):
- "The CRU-CY dataset consists of country averages at a monthly, seasonal and annual frequency, for ten variables.
  Spatial averages are calculated using area-weighted means."
- "Where observations are unavailable, the 1961-90 monthly climatic mean is used as a substitute."
- Each country file gives the mean temperature in degrees Celsius by year; the post averages the annual column (ANN)
  over 1991 to 2020. Because the averages are area-weighted, large countries whose people live in their warmer parts
  read cold; the build reports the results without the largest countries by land area.
- Country files are named, not coded: `profile_data.py` matches names to World Bank codes and lists every file it
  leaves unmatched (small islands and territories) and every sample country it cannot place.

## 5. Pueyo's thesis

- The follow-up post (Pueyo, 1 October 2025, `sources/pueyo-followup-2025-10-01/index.html`; its opening, which holds the quoted sentence, is free to read and its last section is paywalled) restates
  the essay's thesis: "mountains are the most underrated factor", with tropical people living in cooler mountains at
  the cost of high trading costs and ethnic conflict. The essay itself ("Why Warm Countries Are Poorer", 2025) is
  member-only and is cited by title only.

## 6. The old idea (Montesquieu)

- Stored copy: `sources/montesquieu-spirit-of-laws/spiritoflaws.pdf` (sha256
  `4961642c0a688c6d4327c1f934f07120fcaa338e3484ffa6a00f77fd75a3967d`, 726 pages), from the Wayback capture
  `https://web.archive.org/web/20250816054335id_/https://historyofeconomicthought.mcmaster.ca/montesquieu/spiritoflaws.pdf`.
  Title page: "The Spirit of Laws", "Charles de Secondat, Baron de Montesquieu", "1748", "Translated by Thomas Nugent",
  "1752", "Batoche Books", "Kitchener", "2001". Printed page numbers equal PDF page numbers (running head at the top).
- Book XIV, "Of Laws in Relation to the Nature of the Climate", chapter 2, "Of the Difference of Men in different
  Climates" (from page 246). Page 249: "The heat of the climate may be so excessive as to deprive the body of all vigour
  and strength. Then the faintness is communicated to the mind; there is no curiosity, no enterprise, no generosity of
  sentiment; the inclinations are all passive; indolence constitutes the utmost happiness; scarcely any punishment is
  so severe as mental employment". The post quotes "indolence constitutes the utmost happiness" and paraphrases the
  condition as "where the heat is excessive".
- The in-text citation is (Montesquieu, 2001, p. 249), the edition's year; the reference entry gives the original
  date, "(Original work published 1748)". APA 7 writes a republished work's in-text date as 1748/2001, a form the
  gate's citation parser does not read.

## 7. Input rules from ILOSTAT's notes (round 1)

Labels from the stored label files (`sources/ilo-hours/HOW_TEMP_SEX_ECO_NB_A.csv`, `sources/ilo-emp-ratio/EMP_DWAP_SEX_AGE_RT_A.csv`), aligned row by row with the code files in `data/`:
- T33:394, "Working time concept: Hours usually worked"; T8:128, "Central tendency measure: Median". The indicator is mean hours actually worked, so `profile_data.mean_hours_actually_worked` leaves these rows out: Singapore 2015 and 2017 to 2019 (its 2020 survey is used), Belize 2016 and 2020, Kazakhstan 2017, and Macao 2015 and 2016 (Macao has no other row and drops out).
- I11:264, "Break in series: Methodology revised"; I20:4077, "Employment definition: Excluding own-use production workers". Kazakhstan's 2022 employment-to-population ratio (ages 15 and over) is 95.1 against 65.9 in 2020, 66.3 in 2017 and 67.6 in 2015 from the same survey (BA:632); its only indicator note is I20:4077 (it also carries the population-coverage source note S5:38), a definition that excludes workers and so cannot raise the ratio. `profile_data.plausible_employment` skips a year that rises more than RISE_PP points above the same survey's previous year with no I11 break noted; in the candidates from 2015 to 2024 it skips only that row, and Kazakhstan uses 2015. Falls of that size are kept by design: a narrower employment definition of that kind lowers the ratio, so a large fall can be a definition change where ILOSTAT notes none. Of the four falls over 20 points in the window, the Bahamas 2024, Grenada 2018 and Timor-Leste 2021 carry no note and Malawi 2024 carries a break note; the sample uses Timor-Leste's 2016 row, from before its fall.
- T2 and T3 source notes, "Age coverage - minimum age" and "Age coverage - maximum age" (for example T2:85, 16 years old; T3:94, 64 years old; T3:240, 75 years old): `profile_data.other_age_range` marks the employment rows they cover, and the build counts them (`sample.age_coverage_n`).
- ILOSTAT codes Kosovo KOS; the World Bank codes it XKX, and the CRU Kosovo file matches XKX by name. `profile_data.ILO_TO_WB` maps the ILOSTAT code before any merge.
- Poland: hours come only under BA:2241 ("LFS - EU Labour Force Survey"), from 1997; employment for ages 15 and over comes under BA:2241 for 1992 to 1999 and under BA:432 ("LFS - Labour Force Survey") from 2000. So the two pair from one survey in 1997 to 1999 and in no year from 2000, the window included; `profile_data.sample` lists Poland as having no year in the window with both from the same survey.
- Caveat on the rows the rules move to: Kazakhstan reports every hours cell as a whole number in every year, the median-noted years included, and its chosen 2015 row carries no median note; Singapore's chosen 2020 row carries none of the usual-hours and population-coverage notes its 2015 to 2019 rows carry. The rules follow ILOSTAT's notes, so both rows are kept. `build_analysis.robustness` reports the hours slope without every chosen survey-year whose hours cells are all whole numbers and without Singapore (`robust.without_doubtful`, the codes in `robust.doubtful`); the slope stays above zero there.
