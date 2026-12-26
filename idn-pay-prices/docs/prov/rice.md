# Provenance: rice group (PIHPS rice, FAO FPMA)

## 1. Rice price, traditional markets: Bank Indonesia PIHPS
- **unit and category record** (`sources/rice-pihps/GetRefCommodityAndCategory.json`, record `data[id=cat_1]`):
  "{"id":"cat_1","name":"Beras","cat_id":null,"denomination":"kg","sort":1}"
  Use: May say: PIHPS's rice category is called Beras and is priced per kilogram. May not say: that it is a single quality or a single variety.
- **qualities** (`sources/rice-pihps/faq.txt`, section A, rice entry):
  "Beras: terdiri dari 6 kualitas beras berdasarkan level harga yaitu 2 jenis beras kualitas biasa/bawah, 2 jenis beras kualitas sedang, dan 2 jenis beras kualitas premium."
  Use: May say: the category covers six qualities by price level, two low, two medium and two premium. May not say: how the category price weighs the six (no document states it).
- **choice of rice types, subsidised rice left out** (`sources/rice-pihps/faq.txt`, section A, rice entry):
  "Pemilihan jenis beras berdasarkan jenis yang paling banyak dikonsumsi masyarakat di kota/kabupaten lokasi sampel. Untuk harga beras kualitas biasa/bawah tidak termasuk beras raskin/rastra. Harga yang dilaporkan adalah harga per kg."
  Use: May say: the types are those most consumed in each sample city or regency, the low qualities leave out the subsidised raskin or rastra rice, and the price is per kilogram. May not say: that the same brands or varieties are priced in every city.
- **traditional market price type** (`sources/rice-pihps/GetRefPriceType.json`, record `data[id=1]`):
  "{"id":1,"name":"Pasar Tradisional"}"
  Use: May say: the files were requested with `price_type_id=1`, the traditional market. May not say: that the price covers modern retail, wholesale or producers.
- **retail transaction price, working days** (`sources/rice-pihps/faq.txt`, section B):
  "Pencacahan data dilakukan setiap hari kerja (Senin s.d. Jumat) pada pukul 09.00 s.d. 11.00 wib. Harga yang disurvei adalah harga eceran hasil transaksi yang terjadi antara penjual (pedagang eceran) dan pembeli (konsumen)."
  Use: May say: retail transaction prices collected on weekdays. May not say: that prices are collected every calendar day.
- **traders per market** (`sources/rice-pihps/faq.txt`, section B):
  "Jumlah pedagang yang disurvei setiap pasar tradisional adalah 2 pedagang untuk setiap komoditi (2 data harga)."
  Use: May say: two traders per commodity in each surveyed market. May not say: that the sample is random.
- **cities and regencies sampled** (`sources/rice-pihps/faq.txt`, section B):
  "Saat ini kota yang menjadi sampel pengambilan data adalah 82 kota/kabupaten yang menjadi sampel untuk penghitungan inflasi Indeks Harga Konsumen (IHK) Nasional oleh Badan Pusat Statistik."
  Use: May say: the FAQ describes the sample as the cities of the national consumer price index. May not say: that the number is current; the vet counted more city rows in the data, and the FAQ is undated apart from its footer.
- **markets per city** (`sources/rice-pihps/faq.txt`, section B):
  "Jumlah sampel pasar yang disurvei adalah 2(dua) pasar tradisional untuk masing-masing kota/kabupaten dan merupakan pasar utama yang tergolong besar"
  Use: May say: two main traditional markets in each sampled city or regency. May not say: that rural markets are covered.
- **national average definition** (`sources/rice-pihps/faq.txt`, section D, 'Konsep Harga'):
  "Harga nasional adalah rata-rata harga komoditi tertentu seluruh pedagang yang disurvei"
  Use: May say: the national price (row `Semua Provinsi`) is the average over all surveyed traders. May not say: that it is an average of provinces or is weighted by population or spending.
- **revisions** (`sources/rice-pihps/faq.txt`, section D, 'Proses Pengkinian Data'):
  "Dalam hal kondisi tertentu, revisi data masih dapat dilakukan sampai dengan hari berikutnya."
  Use: May say: values can be revised until the next day. May not say: that stored values were revised.
- **report types in the manual** (`sources/rice-pihps/manual.txt`, section on the price table, report types):
  "Laporan Bulanan akan ditampilkan dalam periode bulan"
  Use: May say: the manual describes the monthly report only as shown by month. May not say: that the manual defines how a monthly value is computed. The files `bi_pihps_rice_monthly_t3_*` use `tipe_laporan=3`, which the vet found commented out in the table page's script; it is a cross-check only. Annual averages are to come from the daily files, on days with `30` or more provinces reporting (`docs/dataset-vet.md`, item 7).
- **coverage start, daily** (`sources/rice-pihps-coverage/rice_cat1_t1_2017.json`, `data[name=Semua Provinsi]`, field `27/03/2017` (every earlier date field of that row holds `-`)):
  ""27/03/2017":"14,650""
  Use: May say: in the stored daily file for `2017` the national series first has a value on 27 March 2017. May not say: that early 2017 is comparable; the vet found only 3 to 19 provinces reporting from March to June 2017.
- **coverage start, monthly over a request from 2010** (`sources/rice-pihps-coverage/rice_cat1_t3_2010_2026.json`, `data[name=Semua Provinsi]`, field `Mar 2017` (every earlier month field of that row, from `Jan 2010`, holds `-`)):
  ""Mar 2017":"12,150""
  Use: May say: a request covering 2010 to 2026 returns its first national value in March 2017. May not say: that Bank Indonesia states a start date; none was found in the FAQ or manual. The post uses `2018` onward.
- **who runs PIHPS, and since when** (`sources/rice-bi-pressrelease/sp_2517423.txt`, press release `No.25/174/DKom`, dated `27` June `2023`):
  "PIHPS Nasional adalah sistem informasi berbasis digital yang dikelola oleh Bank Indonesia sejak tahun 2016"
  Use: May say: Bank Indonesia has run PIHPS since `2016`. May not say: that the price series starts in `2016`.
- **first platform** (`sources/rice-bi-pressrelease/sp_2517423.txt`, press release `No.25/174/DKom`, dated `27` June `2023`):
  "PIHPS mulai dikembangkan tahun 2016 melalui platform independen www.hargapangan.id"
  Use: May say: development began in `2016` on a separate site. May not say: that this dates any price value; the release states no start date for the data.
- **rights line** (`sources/rice-pihps/faq.txt`, page footer):
  "Hak Cipta © 2022 PIHPS Nasional - Semua Hak Dilindungi"
  Use: May say: PIHPS reserves all rights; no reuse licence was found on the FAQ, table page or manual. May not say: that the data are openly licensed. Publish derived figures with credit to Bank Indonesia, PIHPS Nasional, and do not commit the raw files.

## 2. National average retail rice price: FAO GIEWS FPMA (source BPS)
- **series construction** (`data/fao_fpma_market_2030.json`, field `market_info`):
  "National average price through December 2022 is based on the average retail price in 90 districts.  Effective January 2023, the national average price is calculated based on the average retail price in 150 districts."
  Use: May say: FAO describes the national average as the average retail price in 90 districts through December 2022 and 150 districts from January 2023. May not say: which BPS survey, which rice qualities or what weighting, or when the 90 district basis began. FAO attaches this note to the market, so every series of that market carries it.
- **series identity and source_name** (`data/fao_fpma_series_idn.json`, `results[uuid=e8830e09-cde2-46ae-8fd7-916a1982b0e1]`, fields `market_name` to `measure_unit_label`):
  ""market_name":"National Average","market_info":"National average price through December 2022 is based on the average retail price in 90 districts.  Effective January 2023, the national average price is calculated based on the average retail price in 150 districts.","market_type":"Retail","admin_unit":"","admin_unit2":"","commodity":3285,"commodity_name":"Rice","commodity_info":"","commodity_image":null,"commodity_code":"100630_1","commodity_start_date":1,"alternative_code":"","alternative_name":"","source":437,"source_name":"Badan Pusat Statistik (BPS)","source_url":"http://www.bps.go.id/","price_type_id":12,"price_type":"RETAIL","currency":"IDR","measure_unit":3754,"measure_unit_label":"Kg""
  Use: May say: the series is retail rice, national average, in rupiah per kilogram, from Badan Pusat Statistik (BPS), as carried by FAO. May not say: that the post took it from BPS directly.
- **field definition: Source Name** (`sources/rice-fao-fpma-docs/meta-data-manager.txt`, section 'Field Names and Descriptions'):
  "Source Name - is the name of the institution providing the data."
  Use: May say: `source_name` names the providing institution. May not say: that it names a survey.
- **field definition: Market Info** (`sources/rice-fao-fpma-docs/meta-data-manager.txt`, section 'Field Names and Descriptions'):
  "Market Info - can be used to enter additional information about the market, for example, if it is a Wholesale Market, an Urban Market, or a Market specialized in particular commodities."
  Use: May say: `market_info` is FAO's free note about the market. May not say: that it is a full methodology.
- **field definition: Market Type** (`sources/rice-fao-fpma-docs/meta-data-manager.txt`, section 'Field Names and Descriptions'):
  "Market Type - provides information on the administrative level of the market, e.g., Province Capital, District Capital."
  Use: May say: what the `market_type` field is meant for; on this record it reads Retail. May not say: more than that about the sample.
- **field definition: Price Type** (`sources/rice-fao-fpma-docs/meta-data-manager.txt`, section 'Field Names and Descriptions'):
  "Price Type - is a descriptor for the price type."
  Use: May say: `price_type` labels the kind of price. May not say: that FAO defines retail further here.
- **field definition: Conversion Factor** (`sources/rice-fao-fpma-docs/meta-data-manager.txt`, section 'Field Names and Descriptions'):
  "Conversion Factor - is the factor of conversion to 1 kilogram"
  Use: May say: a factor of one means the price is already per kilogram. May not say: anything about quality adjustment.
- **price_value definition** (`sources/rice-fao-fpma-docs/api-docs_series-price.txt`, section 'Price Value Options'):
  "price_value : The original value in the local currency and measure unit, as specified by currency and measure_unit_label in the series description."
  Use: May say: the post uses `price_value`, nominal rupiah. May not say: that `price_value_real` is used.
- **how FAO gathers the data** (`sources/rice-fao-catalog/package_domestic-market-prices-fpma.json`, field `result.notes`):
  "updated on a monthly basis with latest available data predominantly taken from primary sources in countries or in some cases through secondary sources."
  Use: May say: FAO takes the data predominantly from primary national sources, in some cases secondary ones. May not say: which of the two applies to this series beyond the `source_name`.
- **what the FPMA tool is** (`sources/rice-fao-fpma-docs/about-fpma.txt`, section 'About FPMA'):
  "developed by the Global Information and Early Warning System (GIEWS) in the FAO Markets and Trade Division (EST) to facilitate the dissemination, monitoring, and analysis of price data."
  Use: May say: FPMA is FAO GIEWS's price tool. May not say: that FAO collects these prices itself.

## 3. The January 2023 basis break (rice and wheat flour)
- **rice, December 2022** (`data/fao_fpma_rice_national.json`, `results[0].datapoints[date=2022-12-01].price_value`):
  ""price_value":14903.0,"price_value_real":8933.12,"price_value_dollar":0.95,"conversion_factor":1.0,"date":"2022-12-01""
  Use: May say: the stored value of this series for December 2022, when read beside the neighbouring month and the `market_info` note. May not say: that the step between December 2022 and January 2023 is a price change; never compute a change across it.
- **rice, January 2023** (`data/fao_fpma_rice_national.json`, `results[0].datapoints[date=2023-01-01].price_value`):
  ""price_value":12371.0,"price_value_real":7390.03,"price_value_dollar":0.81,"conversion_factor":1.0,"date":"2023-01-01""
  Use: May say: the stored value of this series for January 2023, when read beside the neighbouring month and the `market_info` note. May not say: that the step between December 2022 and January 2023 is a price change; never compute a change across it.
- **wheat flour, December 2022** (`data/fao_fpma_wheatflour_national.json`, `results[0].datapoints[date=2022-12-01].price_value`):
  ""price_value":11177.0,"price_value_real":6699.69,"price_value_dollar":0.72,"conversion_factor":1.0,"date":"2022-12-01""
  Use: May say: the stored value of this series for December 2022, when read beside the neighbouring month and the `market_info` note. May not say: that the step between December 2022 and January 2023 is a price change; never compute a change across it.
- **wheat flour, January 2023** (`data/fao_fpma_wheatflour_national.json`, `results[0].datapoints[date=2023-01-01].price_value`):
  ""price_value":13281.0,"price_value_real":7933.63,"price_value_dollar":0.87,"conversion_factor":1.0,"date":"2023-01-01""
  Use: May say: the stored value of this series for January 2023, when read beside the neighbouring month and the `market_info` note. May not say: that the step between December 2022 and January 2023 is a price change; never compute a change across it.
- Reading of the four rows above: rice steps down and wheat flour steps up in the same month, which fits the change of basis in `market_info`. This is an inference; no FAO document says the step is caused by it. Use the FAO series for `2008` to `2022` only (`2008` starts in February).

## 3b. FAO GIEWS Country Brief on rice prices around January 2023

The stored file is FAO's archive of country briefs for Indonesia, newest first (`https://www.fao.org/giews/countrybrief/country/IDN/pdf_archive/IDN_Archive.pdf`, retrieved `2026-12-25T14:15:56Z`). It holds no brief dated between `18-October-2022` and `05-December-2023`, and no brief in it was found to mention a change of basis in January `2023`.

- **date of the later brief** (`sources/rice-fao-giews-cb/IDN_Archive.txt`, PDF page `7`, header):
  "Reference Date: 05-December-2023"
  Use: May say: the date of the brief quoted in the next two rows. May not say: more.
- **rise from August 2022 to March 2023** (`sources/rice-fao-giews-cb/IDN_Archive.txt`, brief with reference date `05-December-2023`, PDF page `8`, section 'Prices of rice higher year-on-year in October'):
  "Domestic prices of rice, the country's main staple, gradually increased between August 2022 and March 2023, mostly due to high costs of production and transport, as well as below average production."
  Use: May say: in December `2023` FAO described rice prices as rising gradually from August `2022` to March `2023`, a window in which the stored FPMA series steps down from December to January. May not say: that FAO's brief reports a basis break, or give this sentence a percentage; it has none.
- **October 2023 against a year earlier** (`sources/rice-fao-giews-cb/IDN_Archive.txt`, brief with reference date `05-December-2023`, PDF page `8`, section 'Prices of rice higher year-on-year in October'):
  "Overall, October prices of rice were about 20 percent higher year-on-year."
  Use: May say: FAO reported October `2023` rice prices about `20` percent above October `2022`. May not say: that the stored FPMA series shows this, or that the figure comes from that series; the brief lists the FPMA Tool among its tools but names no series.
- **the brief before it** (`sources/rice-fao-giews-cb/IDN_Archive.txt`, brief with reference date `18-October-2022`, PDF page `9`, section 'Prices of wheat flour at record levels in August'):
  "Domestic prices of rice declined during the first half of 2022 following the main harvest but increased seasonally in July and August. Overall, in August, rice prices were close to their year-earlier levels."
  Use: May say: what FAO reported for August `2022`. May not say: anything about January `2023`; this brief is earlier.

## 4. Reuse terms: FAO
- **default licence** (`sources/rice-fao-terms/db-terms-of-use.txt`, section 'Licences'):
  "Unless specified otherwise in their metadata or webpage, all datasets disseminated through FAO corporate statistical databases (see examples in Annex 1) are licensed under the Creative Commons Attribution-4.0 International licence (CC BY 4.0)"
  Use: May say: CC BY 4.0 is FAO's default for its statistical databases. May not say: that it governs this series without regard to the catalog record below.
- **third party data** (`sources/rice-fao-terms/db-terms-of-use.txt`, section 2, 'Third party exceptions'):
  "FAO corporate statistical databases may include data provided by third parties which may not be redistributed or reused without the consent of the original data provider, or that may be subject to terms and conditions which are different than those of FAO."
  Use: May say: third party data may carry other conditions; the provider here is BPS, whose terms were not read. May not say: that BPS permits or forbids reuse.
- **FPMA is a listed database** (`sources/rice-fao-terms/db-terms-of-use.txt`, Annex 1):
  "Food Price Monitoring and Analysis (FPMA) Tool"
  Use: May say: the terms name the FPMA Tool among FAO's statistical databases. May not say: more.
- **citation format** (`sources/rice-fao-terms/db-terms-of-use.txt`, section 3, 'Attribution'):
  "FAO. [YYYY (year of last update)]. [Name of database: Name of dataset OR Name of database]. [Accessed on [DD Month YYYY]]. [URL] Licence: CC-BY-4.0."
  Use: May say: cite in this shape, with the licence that applies (here the catalog's). May not say: that FAO endorses the post.
- **catalog licence_id** (`sources/rice-fao-catalog/package_domestic-retail-prices.json`, field `result.license_id`):
  ""license_id": "CC-BY-NC-SA-4.0""
  Use: May say: FAO's catalog record 'Domestic Retail Prices' lists CC BY-NC-SA 4.0. The post follows this stricter licence and carries it in the chart caption with the FAO credit. May not say: that the data are free for commercial use.
- **catalog licence title** (`sources/rice-fao-catalog/package_domestic-retail-prices.json`, field `result.license_title`):
  "Creative Commons Attribution-NonCommercial-ShareAlike 4.0 International"
  Use: May say: the name of that licence. May not say: that the older catalog record agrees; `package_domestic-market-prices-fpma.json` reads 'License not specified'.

## 5. Not used: WFP national rice series on HDX
- The WFP series is not used and no file is stored for it: the vet found no document defining its national rice average (source, qualities, aggregation), and the owner chose two unspliced lines, FAO and PIHPS (`docs/dataset-vet.md`, item 8 and answer D).

## 6. Not available, and open for others

- **FAO rice: the BPS survey, rice qualities, weighting and the start of the `90` district basis.** Not available. None of the stored FAO pages, records or briefs states them, and the publisher of the survey (bps.go.id) is on the no fetch list.
- **PIHPS: how the Beras category price combines its six qualities.** Not available. The FAQ, manual and table page state no weighting; the FAQ's national average sentence (section 1) speaks of a commodity, not of the category.
- **PIHPS: the type `3` monthly report.** Not available. No document found defines how its month value is computed.
- **PIHPS: start date of the price series.** Not available as a statement by Bank Indonesia. The press release above dates the system (`2016`), not the data; the coverage files show the first national value in the stored requests (March `2017`).
- **Design text.** T2 and chart `ip-2` in `docs/2026-12-25-idn-pay-prices-design.md` must follow the owner's answer D (FAO `2008` to `2022` and PIHPS `2018` to `2024`, not spliced). The design text read on `2026-12-25` under T2 and under Charts already says so; its Data list still names the WFP series (item `4`), which section 5 records as not used. This group does not edit design documents.

