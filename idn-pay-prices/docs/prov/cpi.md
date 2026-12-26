# Provenance: group cpi (consumer price deflator)

Stored 2026-12-25 from the vet downloads in the session scratchpad (`post35-vet/cpi/`); nothing was downloaded again for them (the documents of section 2b are later downloads). Each copied original has the sha256 the vet report recorded. The `cpi-seki-cells` text files were written by script from the SEKI workbook (cell reference, then cell text); the workbook itself is `data/bi_seki_TABEL8_1.xls`.


## 1. SEKI table VIII.1: what it is and whose index it carries

- **table title, sheet 8.1** (`sources/cpi-seki-cells/seki-sheet-8-1.txt`, cell 8.1!A2):
  "8.1!A2 line 1 : VIII.1 INDEKS HARGA KONSUMEN GABUNGAN DI 150 KOTA"
  Use: May say: the deflator is the combined consumer price index in SEKI table VIII.1, published by Bank Indonesia. May not say: the index covered that many cities in every year of the series.
- **source of the CPI (Indonesian footnote)** (`sources/cpi-seki-cells/seki-sheet-8-1.txt`, cell 8.1!A48, line 1):
  "8.1!A48 line 1 : Sumber : Badan Pusat Statistik"
  Use: May say: the CPI is Badan Pusat Statistik's, as republished by Bank Indonesia. May not say: Bank Indonesia compiles the CPI.
- **source of the CPI (English footnote)** (`sources/cpi-seki-cells/seki-sheet-8-1.txt`, cell 8.1!CG48, line 1):
  "8.1!CG48 line 1 : Source : Statistics Indonesia"
  Use: May say: the source is Statistics Indonesia. May not say: the post fetched anything from Statistics Indonesia directly.
- **SEKI landing page still names the older coverage** (`sources/cpi-bi-docs/seki_default.txt`, table list):
  "Indeks Harga Konsumen Gabungan di 90 Kota (2018=100)"
  Use: May say: Bank Indonesia's landing page still titles the table with the older base. May not say: the table itself stops at that base.

## 1b. Last data month in the stored workbook

- **last year header** (`sources/cpi-seki-cells/seki-last-month.txt`, cell 8.1!CO5):
  "8.1!CO5 | year header | 2026"
  Use: May say: the last year column block of sheet 8.1 is 2026. May not say: that 2026 is a full year.
- **last month header** (`sources/cpi-seki-cells/seki-last-month.txt`, cell 8.1!CO6):
  "8.1!CO6 | month header | Nov"
  Use: May say: the stored workbook ends at November 2026 (column CO is the last filled data column of row 41, asserted by the script that wrote the dump). May not say: that December 2026 is available, or that a later download ends in the same month.
- **general index, last month** (`sources/cpi-seki-cells/seki-last-month.txt`, cell 8.1!CO41 (row label in cell 8.1!C40)):
  "8.1!CO41 | Indeks | Nov 2026 | 112.51"
  Use: May say: the general index for November 2026 is as printed, on the 2022 base. May not say: that it compares directly with index levels on earlier bases.

## 2. Base years, rebasing months and city coverage (SEKI footnotes, sheet 8.1, cell A48)

- **earlier years on the 1996 base** (`sources/cpi-seki-cells/seki-sheet-8-1.txt`, cell 8.1!A48):
  "8.1!A48 line 2 : 1) Untuk data tahun 2002 dan 2003, IHK dengan tahun dasar 1996 = 100, telah dimuat di edisi April 2004"
  Use: May say: data for 2002 and 2003 on the 1996 base were published in the April 2004 edition. May not say: which base every sheet holds for those years (sheet `Th 2002-2010` holds 2002 on a different basis).
- **2002 base from January 2004** (`sources/cpi-seki-cells/seki-sheet-8-1.txt`, cell 8.1!A48):
  "8.1!A48 line 3 : 2) Sejak tahun 2004, IHK dihitung berdasarkan tahun dasar 2002 (2002=100) di 45 kota"
  Use: May say: from 2004 the index uses the 2002 base and 45 cities. May not say: anything about rural coverage.
- **2007 base from June 2008** (`sources/cpi-seki-cells/seki-sheet-8-1.txt`, cell 8.1!A48):
  "8.1!A48 line 4 : 3) Sejak bulan Juni 2008, IHK dihitung berdasarkan tahun dasar 2007 (2007=100) di 66 kota"
  Use: May say: from June 2008 the index uses the 2007 base and 66 cities. May not say: the change of level at that month is a price change.
- **2012 base from January 2014** (`sources/cpi-seki-cells/seki-sheet-8-1.txt`, cell 8.1!A48):
  "8.1!A48 line 5 : 4) Sejak bulan Januari 2014, IHK dihitung berdasarkan tahun dasar 2012 (2012=100) di 82 kota"
  Use: May say: from January 2014 the index uses the 2012 base and 82 cities. May not say: the change of level at that month is a price change.
- **2018 base from January 2020** (`sources/cpi-seki-cells/seki-sheet-8-1.txt`, cell 8.1!A48):
  "8.1!A48 line 6 : 5) Sejak bulan Januari 2020, IHK dihitung berdasarkan tahun dasar 2018 (2018=100) di 90 kota"
  Use: May say: from January 2020 the footnote gives the 2018 base and 90 cities. May not say: that the city count is undisputed; Bank Indonesia's metadata (not quotable from the stored file) differs.
- **2022 base from January 2024** (`sources/cpi-seki-cells/seki-sheet-8-1.txt`, cell 8.1!A48):
  "8.1!A48 line 7 : 6) Sejak bulan Januari 2024, IHK dihitung berdasarkan tahun dasar 2022 (2022=100) di 150 kota"
  Use: May say: from January 2024 the footnote gives the 2022 base and 150 cities. May not say: that the 2024 coverage change is the same kind of sample as before, or that the city count is undisputed; Bank Indonesia's metadata (not quotable from the stored file) differs.
Sheet `Th 2010-2019` (cell A35) repeats the source line and the first four footnotes.

The Bank Indonesia metadata for this table (`sources/cpi-bi-docs/12_Indeks-Harga-Konsumen.pdf`, from https://www.bi.go.id/id/statistik/Metadata/SEKI/Documents/12_Indeks-Harga-Konsumen.pdf) cannot be quoted: its text copy holds only bullets and formula fragments. The vet read it from rendered pages (among other things a coverage of 154 kabupaten/kota from 2024 and contradictions about city counts); nothing from it may be stated on the strength of this file unless a reader checks the rendered page. The definition and coverage are quoted from other documents in section 2b.

Chaining is the build's own method, not a publisher statement. The vet's skeptic found that the chain using the published month-to-month change at each rebasing departs from the published year-on-year rates in rebasing years, where BIS matches them; the build must print the alternatives and the post may not call the chain the official inflation series.


## 2b. What the index measures, formula and coverage

The documents below were downloaded on 2026-12-25. The IMF page is built by script in the browser, so the stored HTML is the page as rendered by headless Chrome.

- IMF metadata: https://dsbb.imf.org/sdds/dqaf-base/country/IDN/category/CPI00 (supplied by Badan Pusat Statistik; last updated Dec 23, 2026).
- ILO description: https://webapps.ilo.org/ilostat-files/SSM/SSM1_NEW/E/IDN_CPI_Descriptions%20-2013.pdf
- Bank Indonesia paper, Seri Kebanksentralan No. 23: https://www.bi.go.id/id/edukasi/Documents/BSK-23-Inflasi-di-Indonesia.pdf
- Bank Indonesia inflation page: https://www.bi.go.id/id/fungsi-utama/moneter/inflasi/default.aspx
- World Bank poverty assessment (2023; reuse for noncommercial purposes with attribution): https://documents1.worldbank.org/curated/en/099041923101015385/pdf/P17567409bd69f01809b940840b40608e56.pdf

- **definition and index form (current)** (`sources/cpi-imf-sdds/dsbb_cpi_idn_rendered.txt`, section 2.1.1):
  "The CPI measures the pure price change in a selected basket of goods and services typically purchased by Indonesian households. The index is compiled as a fixed, base-weighted price index of the Laspeyres form."
  Use: May say: the CPI tracks the price of a fixed basket that Indonesian households typically buy. May not say: that it measures the cost of living of any one household or income class.
- **population and area coverage (current)** (`sources/cpi-imf-sdds/dsbb_cpi_idn_rendered.txt`, section 2.2.1):
  "Population coverage: The target population includes the whole population living in urban and rural private households. Geographical coverage: All province in Indonesia. Prices are collected in 150 regency/municipality"
  Use: May say: the current metadata gives urban and rural households as the target population and price collection in 150 regencies and municipalities. May not say: that this coverage applied before the 2022 base, or that prices are collected in villages everywhere.
- **formula (current)** (`sources/cpi-imf-sdds/dsbb_cpi_idn_rendered.txt`, section 3.3.2):
  "The indexes are computed by using Modified Laspeyres."
  Use: May say: the official index is a modified Laspeyres index. May not say: that the post computes its index this way.
- **base change (current)** (`sources/cpi-imf-sdds/dsbb_cpi_idn_rendered.txt`, section 3.3.2):
  "Beginning from January 2024, the Indonesia's CPI use the 2022 base year instead of 2018 base year."
  Use: May say: the 2022 base starts in January 2024. May not say: anything about earlier base changes.
- **definition and urban collection, 2007 base** (`sources/cpi-ilo-desc/ilo_idn_cpi_2013.txt`, section B, Geographical Coverage):
  "Price collection: Urban areas"
  Use: May say: in the description completed in 2013 (2007 base), prices were collected in urban areas. May not say: that this one document proves the coverage of every year.
- **description is for the 2007 base** (`sources/cpi-ilo-desc/ilo_idn_cpi_2013.txt`, section A):
  "Index reference period: 2007 = 100"
  Use: May say: the ILO description refers to the 2007 base. May not say: that it describes the current index.
- **urban only, as of 2023** (`sources/cpi-wb-poverty/wb_pathways_2023.txt`, note on poverty lines, temporal deflation):
  "Temporal deflation across years is based on Indonesia’s urban-only Consumer Price Index (CPI)."
  Use: May say: a World Bank report published in 2023 describes the CPI of that time as urban only. May not say: that the index is urban only today, or that the report dates when coverage changed.
- **linking to the older index** (`sources/cpi-imf-sdds/dsbb_cpi_idn_rendered.txt`, section 3.3.2):
  "In case of using a new CPI index, linking reweighted index to historical index is made by the overlap index = 100 and recalculate the rest."
  Use: May say: the current metadata describes an overlap link between the new index and the historical one. May not say: that the post's chain A or chain B is that official link; SEKI does not carry a relinked series.
- **revision practice** (`sources/cpi-imf-sdds/dsbb_cpi_idn_rendered.txt`, section 4.3.1):
  "As general practice, the data are final when first released and are not subject to revision."
  Use: May say: the metadata says published CPI data are normally not revised. May not say: that the stored workbook cannot contain errors (see section 3).
- **Bank Indonesia on the formula** (`sources/cpi-bi-pubs/bsk23.txt`, section 3.1):
  "Dalam penghitungan IHK di Indonesia, formula yang digunakan adalah formula Laspeyres yang dimodifikasi sebagai berikut:"
  Use: May say: a Bank Indonesia publication states the CPI uses a modified Laspeyres formula. May not say: the formula itself; the equation is an image and is not in the text copy.
- **Bank Indonesia on the 2012 base** (`sources/cpi-bi-pubs/bsk23.txt`, section 3.1):
  "Mulai Januari 2014, IHK disajikan dengan menggunakan tahun dasar 2012=100 (Survei Biaya Hidup 2012) dan mencakup 82 kota"
  Use: May say: from January 2014 the index used the 2012 base and 82 cities. May not say: anything about later bases; the paper is from 2016.
- **who computes inflation** (`sources/cpi-bi-pubs/bi_inflasi.txt`, section Definisi Inflasi):
  "Perhitungan inflasi dilakukan oleh Badan Pusat Statistik (BPS) di Indonesia."
  Use: May say: Bank Indonesia states that Badan Pusat Statistik does the inflation calculation. May not say: that Bank Indonesia compiles the index.

Not found in a quotable primary document: the month from which price collection first covered rural areas, and whether it did so in all of the 150 areas. Say the current coverage from the IMF page and the earlier urban coverage from the ILO description (2007 base) and the World Bank report, and do not date the change more precisely than that.

## 3. The May 2013 typo (sheet Th 2010-2019)

- **April 2013 index** (`sources/cpi-seki-cells/seki-may-2013.txt`, line for that cell):
  "Th 2010-2019!AU29 | Indeks | Apr 2013 | 138.64"
  Use: May say: the April general index is as printed. May not say: that this is a group index; row 29 is the index row of the general (Umum) block, see the next entry.
- **row 29 is the general index** (`sources/cpi-seki-cells/seki-last-month.txt`, cell Th 2010-2019!C28):
  "Th 2010-2019!C28 | row label of the block that holds row 29 | Umum"
  Use: May say: rows 29 and 31 of that sheet belong to the general index block. May not say: that every row labelled Indeks in the sheet is the general index.
- **May 2013 index** (`sources/cpi-seki-cells/seki-may-2013.txt`, line for that cell):
  "Th 2010-2019!AV29 | Indeks | May 2013 | 138.6"
  Use: May say: the May index is as printed; the change from April computed from the two indices is about -0.03 percent. May not say: the published monthly figure agrees with it.
- **May 2013 published monthly change** (`sources/cpi-seki-cells/seki-may-2013.txt`, line for that cell):
  "Th 2010-2019!AV31 | Bulanan | May 2013 | -0.3"
  Use: May say: SEKI prints this figure and it disagrees with its own index (an inferred typo). May not say: prices fell by this much in May 2013.
- **April 2013 year-to-date change** (`sources/cpi-seki-cells/seki-may-2013.txt`, line for that cell):
  "Th 2010-2019!AU32 | Tahun Kalender | Apr 2013 | 2.32"
  Use: May say: year to date in April was as printed. May not say: anything about annual inflation.
- **May 2013 year-to-date change** (`sources/cpi-seki-cells/seki-may-2013.txt`, line for that cell):
  "Th 2010-2019!AV32 | Tahun Kalender | May 2013 | 2.3"
  Use: May say: the year-to-date step agrees with the small index change, not with the printed monthly figure. May not say: Bank Indonesia or Statistics Indonesia has acknowledged an error.

## 4. BIS long consumer price series for Indonesia

- **what the data set is** (`sources/cpi-bis-docs/cp.txt`, section About):
  "The consumer price index data set contains long series that track the overall change in the prices of goods and services purchased by households."
  Use: May say: BIS publishes long consumer price series. May not say: BIS collects Indonesian prices itself.
- **how the series is built** (`sources/cpi-bis-docs/cp.txt`, section About):
  "The BIS has constructed long consumer price indices, by joining the series available for consecutive periods."
  Use: May say: the BIS series is joined from consecutive national series. May not say: BIS uses the same joins as this post.
- **joining rule** (`sources/cpi-bis-docs/cp_long_documentation.txt`, footnote 2):
  "The consecutive series are joined with each other using the observations of their first overlapping year. In the few cases when the overlapping period is shorter, the series are joined based on a single month of overlapping data."
  Use: May say: BIS joins on the first overlapping year, or on one month when the overlap is shorter. May not say: which of the two rules was applied to Indonesia.
- **research data set caveat** (`sources/cpi-bis-docs/cp.txt`, FAQ):
  "This is a research data set. The year-on-year changes are calculated from the index data. Therefore, they can differ from the official statistics due to rounding effects."
  Use: May say: BIS calls it a research data set that can differ from official figures. May not say: every difference from official figures is only rounding.
- **Indonesia compilation, current and middle segments** (`sources/cpi-bis-docs/cp_long_documentation.txt`, page 6, entry ID (layout interleaves; see `cp_long_documentation-page6.png`)):
  "From Dec 2019 onwards: Consumer Price Index (2022=100); Compilation Jan 2009-Dec 2019: Consumer Price Index (2012=100);"
  Use: May say: BIS lists these two Indonesian source series. May not say: these dates match Bank Indonesia's rebasing months (they do not).
- **Indonesia compilation, early segment** (`sources/cpi-bis-docs/cp_long_documentation.txt`, page 6, entry ID):
  "Jan 1979-Dec 2008: Consumer Price Index (Sep 1997 Mar 1978=100)"
  Use: May say: the BIS entry for the early years reads this way; its base label is garbled. May not say: what base the early BIS segment really uses.
- **Indonesia sources** (`sources/cpi-bis-docs/cp_long_documentation.txt`, page 6, entry ID):
  "Statistics Indonesia; Bank for International Settlements"
  Use: May say: BIS names Statistics Indonesia and itself as sources. May not say: BIS and SEKI are independent measurements of prices.
- **series unit, data file** (`data/bis_cpi_long_id.csv`, first Indonesia row for 2010, fields REF_AREA, UNIT_MEASURE, TIME_PERIOD, OBS_VALUE):
  "dataflow,BIS:WS_LONG_CPI(1.0): Consumer prices statistics,I,M: Monthly,ID: Indonesia,"628: Index, 2010 = 100",2010-01,97.554564,0: Units,,,,,,F: Free,,A: Normal value"
  Use: May say: the file holds a monthly index with 2010 equal to 100. May not say: a monthly change quoted from BIS (the design rules that out).
BIS is the robustness series only. `data/bis_cpi_long_id.csv` holds monthly and annual, index and year-on-year rows for Indonesia, filtered without edits from the bulk file.


## 5. Reuse terms: Bank Indonesia (and Badan Pusat Statistik)

- **regulation** (`sources/cpi-bi-docs/PBI_122024.txt`, title page):
  "NOMOR 12 TAHUN 2024 TENTANG KEBIJAKAN DATA DAN INFORMASI BANK INDONESIA DENGAN RAHMAT TUHAN YANG MAHA ESA"
  Use: May say: the regulation on Bank Indonesia data and information is PBI number 12 of 2024. May not say: it is a licence.
- **credit requirement** (`sources/cpi-bi-docs/PBI_122024.txt`, Pasal 21 ayat (4)):
  "Pihak eksternal yang menggunakan Data dan Informasi sebagaimana dimaksud pada ayat (3) harus mencantumkan Bank Indonesia sebagai sumber materi."
  Use: May say: external users must name Bank Indonesia as the source. May not say: Bank Indonesia grants an open licence or allows redistribution of the raw file.
- **credit requirement, official FAQ** (`sources/cpi-bi-docs/FAQ_PBI_122024.txt`, question 19):
  "Pihak yang menggunakan Data dan Informasi harus mencantumkan Bank Indonesia sebagai sumber materi."
  Use: May say: the FAQ repeats the credit requirement. May not say: anything about redistribution.
- **home page footer** (`sources/ctx-bi/bi-home-20261225.txt`, footer):
  "©2026 Bank Indonesia"
  Use: May say: the site carries a copyright line. May not say: Bank Indonesia has published terms of use.
No website terms of use, disclaimer or licence for SEKI was found. Looked at: the home page footer (`ctx-bi/bi-home-20261225`), the site map (`peta_situs`), the privacy policy (`privasi_id`, personal data only) and the SEKI landing page (`seki_default`); the vet also found that the usual disclaimer addresses redirect to the error page. Badan Pusat Statistik's own terms were not checked (bps.go.id is on the no-fetch list). Practice: publish derived figures with credit; do not commit the raw workbook to the public repository (precedent: freeze by sha256).


## 6. Reuse terms: BIS

- **permitted use** (`sources/cpi-bis-docs/data_bis_help_legal.txt`, Terms of permitted use of BIS statistics):
  "The use of the statistics is unrestricted, provided that: if the statistics are reproduced, the BIS must be cited in your publication or product as the source of the statistics;"
  Use: May say: BIS statistics may be reused with BIS cited, subject to the other listed conditions. May not say: use is free of all conditions (no implied endorsement, translation notice, no extra charge, no investment advice also apply).
- **pointer from general terms** (`sources/cpi-bis-docs/terms_conditions.txt`, section on use of BIS Material):
  "Users may use the statistics published in the BIS Data Portal in accordance with the terms set out under the heading "About BIS statistics"."
  Use: May say: the general terms send statistics users to the statistics terms. May not say: the general terms alone govern the data.
- **FAQ on republishing** (`sources/cpi-bis-docs/cp.txt`, FAQ):
  "BIS statistics are subject to the terms for permitted use described at https://data.bis.org/help/legal ."
  Use: May say: the data set page points to those terms. May not say: BIS uses a Creative Commons licence.

## 7. Credit wording

- **BIS citation form** (`sources/cpi-bis-docs/cp_long_documentation.txt`, page 1):
  "Any use of the long series should be cited as follows: “Sources: National sources; BIS long consumer prices database, www.bis.org/statistics/cp.htm.”"
  Use: May say: use that citation for any BIS figure or chart. May not say: BIS endorses the post.
Credit for SEKI figures (project wording, following Pasal 21 ayat (4) and the workbook source line): "Bank Indonesia, SEKI table VIII.1; source: Badan Pusat Statistik". Credit for BIS figures: "Sources: National sources; BIS long consumer prices database, www.bis.org/statistics/cp.htm."

