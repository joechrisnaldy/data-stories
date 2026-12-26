# Provenance: energy prices

## 1. HEESI 2025 table 4.4: gasoline and household electricity
File: `data/heesi_t44.csv`. Publisher: Ministry of Energy and Mineral Resources (ESDM). No stored document, HEESI included, says that the household column is average revenue per kWh or that it equals PLN's average household tariff; the vet matched it numerically against a secondary table that is not stored here.

- **table title and gasoline header** (`sources/en-heesi-2025/heesi-2025.txt`, PDF page 56):
  "Gasoline2) (RON 90) Avtur Kerosene"
  Use: May say: The column is headed gasoline, RON 90, with a footnote. May not say: the whole column is RON 90.
- **gasoline footnotes** (`sources/en-heesi-2025/heesi-2025.txt`, PDF page 56, notes under part one):
  "2025 1,716 102 2,525 150 422 25 Note : 1) At the official selling point 2) Gasoline RON 88 price before 2022"
  Use: May say: Years before 2022 are the RON 88 (Premium) price, at the official selling point. May not say: the table gives a sales weighted price of the fuel people bought.
- **household electricity header** (`sources/en-heesi-2025/heesi-2025.txt`, PDF page 58):
  "Electricity (Average) Electricity (Average) Electricity (Average) Coal Household Industry Commercial"
  Use: May say: HEESI calls it the average electricity price for households. May not say: it is the tariff any one household pays, or call a change in it a tariff rise.
- **household definition** (`sources/en-heesi-2025/heesi-2025.txt`, glossary):
  "A group of energy consumers which uses energy for cooking, lighting, and household appliances, but excluding energy consumption for private cars."
  Use: May say: Household is HEESI's consumer group as defined. May not say: which PLN tariff classes it holds; this glossary does not list them.
- **gasoline products** (`sources/en-heesi-2025/heesi-2025.txt`, glossary, Mogas):
  "available in the market as gasoline RON 88, gasoline RON 90, gasoline RON 92, and gasoline RON 95."
  Use: May say: HEESI lists these gasoline grades. May not say: which grade most buyers bought.
- **Premium is the RON 88 fuel** (`sources/pet-esdm/esdm-20160401-bbm.txt`, ESDM release, price table):
  "Bensin Premium RON 88 Penugasan Luar Jawa-Madura-Bali 6.950 6.450"
  Use: May say: RON 88 is the fuel ESDM calls Premium; this is its assigned area price change of April 2016. May not say: the price applied in Java, Madura and Bali.
- **2022 value is the price after the September rise** (`sources/pet-esdm/esdm-20220903-price-rise.txt`, ESDM release of 3 September 2022):
  "terhitung mulai hari Sabtu, tanggal 3 September 2022, pukul 14.30 WIB, Pemerintah memutuskan untuk menyesuaikan harga BBM antara lain Pertalite dari Rp7.650 per liter menjadi Rp10.000 per liter"
  Use: May say: HEESI's 2022 figure, converted, equals the Pertalite price in force from 3 September 2022, so it is a year end price (the vet computed this). May not say: anything that would present the HEESI 2022 figure as the average price paid in 2022.

## 2. HEESI 2025 conversion factors
File: `data/heesi_conversion.csv`. Price per litre is thousand Rp/BOE times the factor for a kilolitre; price per kWh is thousand Rp/BOE times the factor for a MWh. The annex has no separate RON 90 factor; the Premium factor returns the official Pertalite price.

- **Premium factor** (`sources/en-heesi-2025/heesi-2025.txt`, Annex 03, Conversion Factor):
  "Premium Kilo Liter 5.8275"
  Use: May say: One kilolitre of Premium is this many barrels of oil equivalent. May not say: anything that would call it a RON 90 factor.
- **electricity factor** (`sources/en-heesi-2025/heesi-2025.txt`, Annex 03, Conversion Factor):
  "Electric Power MWh 0.6130"
  Use: May say: One MWh is this many barrels of oil equivalent. May not say: anything that would call it a generation efficiency figure.
- **factor source** (`sources/en-heesi-2025/heesi-2025.txt`, Annex 03, source line):
  "Source : Energy Balance 1990-1994. Department of Mining and Energy"
  Use: May say: HEESI credits the factors to that energy balance. May not say: anything that would call the factors recently measured.

## 3. The 1,300 VA tariff: class definition and adjustment rule
Regulation: Permen ESDM 7 of 2024, Pasal 6. The series is the usage charge in Rp per kWh for R-1/TR 1,300 VA.

- **class** (`sources/en-esdm-reg/permen-esdm-7-2024.txt`, Pasal 6 ayat (1) huruf b):
  "b. keperluan rumah tangga kecil pada Tegangan Rendah dengan daya 1.300 (seribu tiga ratus) volt-ampere (R-1/TR) sebagaimana dimaksud dalam Pasal 3 huruf b angka 1; c."
  Use: May say: The class is small households on low voltage with 1,300 VA. May not say: it is the typical household's class.
- **quarterly adjustment** (`sources/en-esdm-reg/permen-esdm-7-2024.txt`, Pasal 6 ayat (2)):
  "dilaksanakan setiap 3 (tiga) bulan apabila terjadi perubahan faktor, baik peningkatan maupun penurunan, yang dapat memengaruhi BPP Tenaga Listrik"
  Use: May say: The regulation provides for adjustment every three months when the listed factors change. May not say: the tariff in fact changes every quarter.
- **schedule** (`sources/en-esdm-reg/permen-esdm-7-2024.txt`, Lampiran, household rows):
  "1.300 VA *) 1.444,70 1.444,70 2.200 VA *) 1.444,70 1.444,70"
  Use: May say: The regulation schedule shows the same figure for 1,300 VA and 2,200 VA. May not say: the figure includes taxes or a lighting levy.

## 4. The 1,300 VA tariff: quarterly history
File: `data/tariff_1300va.csv`. A row is `stated` when its quote gives the value, `inferred` when the value is carried from an unchanged, postponed or rounded statement (the exact figure is then in `value_quote`), and `computed` for the quarters with monthly tariffs (2015Q4 and 2016), whose value is the simple mean of `month1_rp` to `month3_rp`, each month inside its own quote; the build recomputes these means and never prints them as quoted figures. PLN only values (`printable` = no in the CSV) feed computations and are never printed (owner answer F). From 2024Q4 the value rests on Permen ESDM 7 of 2024, Lampiran II, and the row quote is the ESDM release for the quarter. The releases state that the tariff is unchanged; the level is quoted from the regulation or an earlier release, so do not say that each quarterly release states the figure. The image only PLN months are quoted from hand transcriptions (`*-transcript.txt`), not machine text.

- **freeze from 2017 to Q2 2022** (`sources/en-esdm-tariff/esdm_20220619.txt`, ESDM, June 2022):
  "sejak tahun 2017 hingga triwulan II/2022, Pemerintah memutuskan Tariff Adjustment tidak diterapkan secara otomatis dan ditetapkan tidak berubah (Tarif Tetap)"
  Use: May say: ESDM says automatic adjustment was not applied from 2017 to the second quarter of 2022. May not say: the tariff never moved; it was cut in the last quarter of 2020.
- **1,300 VA joins the adjustment** (`sources/en-esdm-tariff/esdm_201512_ta.txt`, ESDM, 30 November 2015):
  "Mulai bulan Desember 2015, pelanggan PLN golongan tarif rumah tangga daya1.300 VA dan 2.200 VA diberlakukan mekanisme tariff adjusment."
  Use: May say: The class came under adjustment from December 2015. May not say: monthly changes applied to it earlier in 2015.
- **class list at the February 2016 cut** (`sources/en-esdm-tariff/esdm_20160201.txt`, ESDM, February 2016):
  "Pelanggan yang termasuk golongan tarif ini yaitu : Rumah Tangga R-1 daya 1300 Volt Ampere (VA)"
  Use: May say: The low voltage figures in that release apply to the 1,300 VA class. May not say: anything that would apply them to subsidised classes.
- **2020 cut** (`sources/en-esdm-tariff/esdm_2020q4b.txt`, ESDM, 2020):
  "tarif listrik untuk pelanggan golongan rendah yang sebelumnya Rp 1.467/kWh kini turun menjadi Rp 1.444,70/kWh"
  Use: May say: The low voltage tariff was lowered for October to December 2020. May not say: anything that would call it a COVID discount for this class.

## 5. 2017 subsidy change for 900 VA households
This concerns HEESI's household average, not the 1,300 VA series.

- **steps** (`sources/en-esdm-other/esdm-900va-2017.txt`, ESDM, 1 May 2017):
  "Tarif listrik rumah tangga 900 VA rumah tangga mampu per 1 Januari 2017 disesuaikan menjadi Rp 791/kWh. Kemudian pada 1 Maret 2017 disesuaikan lagi menjadi Rp 1.034/kWh."
  Use: May say: The tariff for better off 900 VA households was raised in steps in 2017. May not say: poor households' tariffs rose.
- **last step** (`sources/en-esdm-other/esdm-900va-2017.txt`, same release):
  "Terakhir pada 1 Mei 2017 disesuaikan lagi dari Rp 1.034/kWh menjadi Rp 1.352/kWh."
  Use: May say: The last step was on 1 May 2017. May not say: this was the 1,300 VA tariff.
- **households affected** (`sources/en-esdm-other/esdm-900va-2017.txt`, same release):
  "sekitar 19 juta pelanggan dari total 23,1 juta pelanggan listrik rumah tangga 900 VA yang tidak layak disubsidi dan mengalami penyesuaian tarif."
  Use: May say: About 19 million of the 900 VA customers were judged not eligible. May not say: anything that would attribute the whole of the HEESI jump to this by a computed share.

## 6. January and February 2025 discount
- **classes and months** (`sources/en-esdm-tariff/esdm_20241231.txt`, ESDM, 31 December 2024):
  "pemberian diskon 50% diberikan kepada pelanggan rumah tangga PT PLN (Persero) daya 450 VA, 900 VA, 1.300 VA, dan 2.200 VA yang berlaku selama dua bulan yaitu Januari dan Februari 2025."
  Use: May say: Households up to 2,200 VA got half off for January and February 2025. May not say: anything that would call it a change in the listed tariff, or say larger households got it.
- **postpaid** (`sources/en-esdm-tariff/esdm_20241231.txt`, same release):
  "Pelanggan Pascabayar mendapatkan diskon 50% dari rekening biaya listrik untuk pemakaian bulan Januari 2025"
  Use: May say: For postpaid customers it applied to usage in those months. May not say: the January bill was halved.
- **prepaid** (`sources/en-esdm-tariff/esdm_20241231.txt`, same release):
  "Sedangkan Pelanggan Prabayar diberikan diskon secara langsung ketika pembelian token listrik pada bulan Januari dan Februari 2025"
  Use: May say: For prepaid customers it applied to tokens bought in those months. May not say: it tracked prepaid usage.
- **ended** (`sources/en-esdm-tariff/esdm_20250327.txt`, ESDM, 27 March 2025):
  "Diskon biaya listrik 50 persen telah berakhir pada 28 Februari 2025."
  Use: May say: The discount ended at the end of February 2025. May not say: a mid year discount followed.

## 7. No tariff rise until the end of 2026
- **statement** (`sources/pet-esdm/esdm-20261218-nataru.txt`, ESDM, 18 December 2026):
  "pemerintah memastikan pasokan energi nasional tetap aman serta tidak akan menaikkan harga BBM, LPG, dan tarif listrik hingga 31 Desember 2026."
  Use: May say: On 18 December 2026 ESDM said fuel, LPG and electricity tariffs would not rise before 31 December 2026. May not say: that the tariff was unchanged in Q4 2026 (the statement rules out only a rise), or anything about 2027; no decision for it was found.

## 8. Reuse terms
ESDM: only the copyright footer was found on its pages (home page, handbook listing and releases, checked by the vet); no licence or terms page. The HEESI PDF has no copyright notice or licence that the vet found. PLN: the terms below are the capture of April 2015; no newer terms page was read. Treat PLN tables as corroboration or computation input and do not reproduce their images.

- **ESDM footer** (`sources/pet-esdm/esdm-20261218-nataru.txt`, page footer):
  "Hak Cipta © 2026 Kementerian Energi dan Sumber Daya Mineral"
  Use: May say: ESDM asserts copyright; publish derived figures with credit. May not say: anything that would call ESDM material open licensed.
- **PLN consent** (`sources/en-pln/wb_pln_tos_2015.txt`, PLN terms of service):
  "Only if you obtain prior written consent from us may you publish, display or commercially exploit any material from PT PLN (Persero) website."
  Use: May say: PLN requires written consent to publish its material. May not say: anything that would call PLN determinations free to republish.
- **PLN non commercial use** (`sources/en-pln/wb_pln_tos_2015.txt`, PLN terms of service):
  "You may access, copy, download and print the material contained on the site for your personal and non-commercial use, provided you do not modify or delete any copyright, trademark or other proprietary notice"
  Use: May say: PLN allows personal, non commercial copies. May not say: anything that would read this as permission to publish.

## 9. Stored originals, their hashes and URLs
Copied from the vet and gap scratch folders; nothing was downloaded again.

- `sources/en-esdm-other/esdm-900va-2017.html`: sha256 `5c52ebc65bd42bebee81d0453d8200e1c313df14b7812a5d45add315d3c4bfb3`, `https://www.esdm.go.id/id/media-center/arsip-berita/subsidi-listrik-tetap-diberikan-kepada-masyarakat-tidak-mampu`
- `sources/pet-esdm/esdm-20160401-bbm.html`: sha256 `0cf818d6f4e602fde82abbc14eaa49bf390ea3f5d56c66297018d8891a0f386f`, `https://www.esdm.go.id/id/media-center/arsip-berita/penetapan-harga-bbm-berlaku-1-april-2016`
- `sources/pet-esdm/esdm-20220903-price-rise.html`: sha256 `a07719ff4de9a5c55cc36954ecc7c0f91756531f380c24841bc8a56a91780bdc`, `https://esdm.go.id/id/media-center/arsip-berita/pengalihan-subsidi-bbm-demi-subsidi-tepat-sasaran-dan-antisipasi-gejolak-minyak-dunia`
- `sources/en-esdm-reg/permen-esdm-7-2024.pdf`: sha256 `83a17c268708de658119543cd6097ea7049f59337d4bee7670b4371e216ce928`, `https://jdih.esdm.go.id/dokumen/download?id=Permen%20ESDM%20Nomor%207%20Tahun%202024.pdf`
- `sources/en-esdm-tariff/esdm_201512_ta.html`: sha256 `cd46293970d79ee8f89f4b10b39dee10e1aa2d7eec7d0d33378927a5e3e51f19`, `https://www.esdm.go.id/id/media-center/arsip-berita/tariff-adjusment-listrik-desember-2015`
- `sources/en-esdm-tariff/esdm_20160201.html`: sha256 `ed63e72dd9f0b82bc6ff64b85271fa8e7c3587f9c43619a6f7bec1814da34376`, `https://www.esdm.go.id/id/media-center/arsip-berita/pln-turunkan-tarif-tenaga-listrik`
- `sources/en-esdm-tariff/esdm_20160801.html`: sha256 `3317a449650b81f3d5e66618bdbbca97342817dc4d0af7345782dd17bba51ca2`, `https://www.esdm.go.id/id/media-center/arsip-berita/tarif-listrik-bulan-agustus-turun`
- `sources/en-esdm-tariff/esdm_20161007.html`: sha256 `92782c588c9b2d66a52671eacbb1ecb649891a3506e24d19ac019597774f0869`, `https://www.esdm.go.id/id/media-center/arsip-berita/tarif-listrik-pln-oktober-2016-di-tengah-stabilnya-harga-icp-dan-nilai-tukar-rupiah`
- `sources/en-esdm-tariff/esdm_20170406.html`: sha256 `9268d53c4ec8f79e9c6acb103f0407cd1553a17479018ce0015592388c5d818e`, `https://www.esdm.go.id/en/berita-unit/directorate-general-of-electricity/menteri-esdm-putuskan-tidak-ada-kenaikan-ttl-hingga-juni-2017`
- `sources/en-esdm-tariff/esdm_20170624.html`: sha256 `1436912ccc967cf289e191890a05aa4cea17c537e0f7e9cfd727a09335b97f54`, `https://www.esdm.go.id/id/media-center/arsip-berita/tarif-listrik-pelanggan-non-subsidi-juga-tidak-naik-berikut-tarif-per-1-juli-2017`
- `sources/en-esdm-tariff/esdm_20171227.html`: sha256 `4d28306c8ac566c5efd03cad93d0f15e01e93a5111a8f081a75830092cecb886`, `https://www.esdm.go.id/en/media-center/news-archives/harga-bbm-premium-solar-dan-minyak-tanah-serta-tarif-listrik-bulan-januari-sd-maret-2018-tidak-naik`
- `sources/en-esdm-tariff/esdm_20180406.html`: sha256 `302469839c0fad7b45e9975474dd616643236a2784c5e3bb727a6017900f3679`, `https://www.esdm.go.id/id/media-center/news-archives/harga-energi-meningkat-daya-beli-rakyat-dilindungi-tarif-listrik-tidak-naik`
- `sources/en-esdm-tariff/esdm_20181011.html`: sha256 `e8095e182f69d8115527d5be0a981bcc3e77d04c0491b0a5034e6c23236e96a2`, `https://www.esdm.go.id/id/berita-unit/direktorat-jenderal-ketenagalistrikan/menteri-jonan-tetapkan-tarif-listrik-tidak-naik`
- `sources/en-esdm-tariff/esdm_20190103.html`: sha256 `345c06961450543d9d3667d1b671c12f57db026c629ef6f5a9fb06f489a71646`, `https://www.esdm.go.id/id/media-center/arsip-berita/tarif-listrik-triwulan-i-tahun-2019-tidak-naik-tidak-berubah-sejak-2017`
- `sources/en-esdm-tariff/esdm_20190620.html`: sha256 `b7c9dfebb4e1914c21a46ce355fe05c4a76b1bc931b8fe18fc86c9631dafff96`, `https://www.esdm.go.id/en/media-center/news-archives/esdm-isu-kenaikan-tarif-tenaga-listrik-tidak-benar-`
- `sources/en-esdm-tariff/esdm_20190703.html`: sha256 `d813d402f7e42139504069a7431b8e413282ed73f185e9ff1bfa556b233f709e`, `https://www.esdm.go.id/en/berita-unit/directorate-general-of-electricity/capaian-ditjen-ketenagalistrikan-semester-i-2019-rasio-elektrifikasi-meningkat-tarif-listrik-tetap-kemudahan-berbisnis-listrik-membaik`
- `sources/en-esdm-tariff/esdm_20200102.html`: sha256 `42babc87937664ccd09f395d45508647dd2078cca15a8d3a04e9c9a6f2dcbc8a`, `https://www.esdm.go.id/id/media-center/arsip-berita/tarif-listrik-triwulan-i-2020-tetap`
- `sources/en-esdm-tariff/esdm_20200302.html`: sha256 `6f9ef87d9a285a1013cb2199923b9eadb65cf7e6c1d11adc1920298b9f770c86`, `https://www.esdm.go.id/id/media-center/arsip-berita/-tingkatkan-indeks-kemudahan-bisnis-penyesuaian-tarif-listrik-diketok-lebih-cepat`
- `sources/en-esdm-tariff/esdm_20200603.html`: sha256 `da070476d601ecbccadf81a823ec68db0655b2ba10d4bf7f6594bee6da908033`, `https://www.esdm.go.id/en/media-center/news-archives/no-electricity-tariff-hike-in-july-september-2020`
- `sources/en-esdm-tariff/esdm_20201204.html`: sha256 `193af41a54b458d7bb6a16528a34964682812b8b31a0d088ae62b0bfe7e34446`, `https://www.esdm.go.id/id/media-center/arsip-berita/tarif-tenaga-listrik-januari-maret-2021-tetap`
- `sources/en-esdm-tariff/esdm_2020q4b.html`: sha256 `317658fadfb68e5ec1454052cb5bc41f09a4b08c3a9c92487b2b901b124a08d6`, `https://www.esdm.go.id/id/media-center/arsip-berita/tiga-bulan-ke-depan-tujuh-golongan-pelanggan-listrik-pln-ini-juga-nikmati-penurunan-tarif`
- `sources/en-esdm-tariff/esdm_20210308.html`: sha256 `18ec5ad651774d81e4e7ac2b951fb5a0a9a1e6153bd9b3283985a7edb690b2e2`, `https://www.esdm.go.id/id/media-center/arsip-berita/tarif-tenaga-listrik-pelanggan-non-subsidi-periode-april-juni-2021-tetap`
- `sources/en-esdm-tariff/esdm_20220613a.html`: sha256 `fc48af968339daf40f496bed98c3ed7e3d5e6d66c93e9994ccd2e0ea4fb3d85b`, `https://www.esdm.go.id/id/media-center/arsip-berita/pemerintah-terapkan-penyesuaian-tarif-listrik-kepada-golongan-masyarakat-mampu-berdaya-3500-va-ke-atas-dan-golongan-pemerintah`
- `sources/en-esdm-tariff/esdm_20220613b.html`: sha256 `2fb2d9bfadb67e0245158403ed3a39c1b403e1d643e34dbd0cd06444fce8be07`, `https://www.esdm.go.id/id/media-center/arsip-berita/penerapan-tarif-listrik-adjustment-sama-sekali-tidak-menyentuh-masyarakat-tidak-mampu`
- `sources/en-esdm-tariff/esdm_20220619.html`: sha256 `fdf40449388a318269b63a3ea6a96ee339d47afa73c6e2bf60a11a33032c5d13`, `https://www.esdm.go.id/id/berita-unit/direktorat-jenderal-ketenagalistrikan/dirjen-gatrik-penyesuaian-tarif-listrik-hanya-untuk-rumah-tangga-mampu`
- `sources/en-esdm-tariff/esdm_20220922.html`: sha256 `758407f9d147308a5c6d1915b2fcb7de2ccadcc8cfd1cfec2ba23152a9e9175a`, `https://www.esdm.go.id/id/media-center/arsip-berita/tarif-tenaga-listrik-non-subsidi-periode-oktober-desember-2022-tetap`
- `sources/en-esdm-tariff/esdm_20221230.html`: sha256 `755b85dc333f0b0e97bcc757b6ba252532427982f14c92e5a406ebe6b74c5656`, `https://www.esdm.go.id/id/media-center/arsip-berita/jaga-daya-beli-masyarakat-tarif-tenaga-listrik-nonsubsidi-periode-januari-maret-2023-tetap`
- `sources/en-esdm-tariff/esdm_20230330.html`: sha256 `7cd0976d0f6b683a857a5f8b545e20d39b3bac984f32096093e596c69fe01d4f`, `https://www.esdm.go.id/id/media-center/arsip-berita/tarif-tenaga-listrik-non-subsidi-periode-april-juni-2023-tetap`
- `sources/en-esdm-tariff/esdm_20230622.html`: sha256 `782e13986107b297d8bd41126e7de61e029b1e301d1612c5776ee7c72eb567f4`, `https://www.esdm.go.id/id/media-center/arsip-berita/pertahankan-daya-beli-masyarakat-dan-daya-saing-industri-tarif-tenaga-listrik-nonsubsidi-periode-juli-september-2023-tetap`
- `sources/en-esdm-tariff/esdm_20230913.html`: sha256 `7578cbf1c33a54d0cf150add2bcf3288515942e197652d42f7cfc7af5995f4e9`, `https://www.esdm.go.id/id/media-center/arsip-berita/pemerintah-putuskan-tarif-tenaga-listrik-non-subsidi-triwulan-iv-2023-tetap`
- `sources/en-esdm-tariff/esdm_20231227.html`: sha256 `1c156bcd177ca40c5c7cede1ca556aa09e52a44a1bb5c92df786dccf9554cfa7`, `https://www.esdm.go.id/id/media-center/arsip-berita/sambut-tahun-baru-2024-pemerintah-putuskan-tarif-listrik-tetap`
- `sources/en-esdm-tariff/esdm_20240314.html`: sha256 `b821256b4a85253827904ea4751ece2aa7bd26c2aaa684bd30d7bdae98a3d2f1`, `https://www.esdm.go.id/id/media-center/arsip-berita/jaga-daya-beli-masyarakat-menjelang-idul-fitri-pemerintah-putuskan-tarif-listrik-tetap`
- `sources/en-esdm-tariff/esdm_20240628.html`: sha256 `a5f0b640226c258cff7ee3f4108fae43eb241aab0c691a086804ca8e3010bebe`, `https://www.esdm.go.id/id/media-center/arsip-berita/kendalikan-inflasi-dan-jaga-daya-saing-pemerintah-putuskan-tarif-listrik-triwulan-iii-tidak-naik`
- `sources/en-esdm-tariff/esdm_20240930.html`: sha256 `39990d67952b588180fa460a4260fae79fdd41ce24b1d8b3a76b2b5a529b94b4`, `https://www.esdm.go.id/id/media-center/arsip-berita/tarif-listrik-periode-triwulan-iv-2024-tetap`
- `sources/en-esdm-tariff/esdm_20241231.html`: sha256 `8e3c9b1e1fb64d69e846a53e37230cec6da70365ae70ec39138a8f4a9eed1309`, `https://www.esdm.go.id/id/media-center/arsip-berita/masuki-awal-tahun-2025-pemerintah-putuskan-tarif-listrik-tetap-dan-berikan-diskon-untuk-rumah-tangga`
- `sources/en-esdm-tariff/esdm_202412_diskon.html`: sha256 `feab4354cf6b741e1058ff8fd7c5d83371287a6890c835cff3c156888fcb1e28`, `https://www.esdm.go.id/id/media-center/arsip-berita/agar-kesejahteraan-masyarakat-tetap-terjaga-pemerintah-siapkan-insentif-berupa-diskon-50-biaya-listrik`
- `sources/en-esdm-tariff/esdm_20250327.html`: sha256 `15931d6b4578a7317b69fb7b7da8bb0558c628e2ace779e599d364042b05d11c`, `https://www.esdm.go.id/id/media-center/arsip-berita/jelang-idul-fitri-menteri-bahlil-pertahankan-subsidi-tarif-listrik-tidak-naik`
- `sources/en-esdm-tariff/esdm_20250627.html`: sha256 `3bb762afc98f63c198d3ecc759180782e22763165236d6a6a9dde2d09ccd1d75`, `https://www.esdm.go.id/id/media-center/arsip-berita/tarif-listrik-pln-triwulan-iii-2025-tetap-pemerintah-jaga-daya-beli-dan-daya-saing`
- `sources/en-esdm-tariff/esdm_20250924.html`: sha256 `b5b5e0f6b20439e1f9d6f27ea5ee8144e4e0b711b6049c27c28c9a5f1902a98e`, `https://www.esdm.go.id/id/media-center/arsip-berita/pemerintah-putuskan-tarif-listrik-triwulan-iv-2025-tetap-`
- `sources/en-esdm-tariff/esdm_20251231.html`: sha256 `be531be85e69d44eb2d13f8d643534a6474bfd0fcca753400ed438981df08c8e`, `https://www.esdm.go.id/id/media-center/arsip-berita/jaga-stabilitas-awal-tahun-2026-pemerintah-putuskan-tarif-listrik-tidak-naik`
- `sources/en-esdm-tariff/esdm_20260317.html`: sha256 `c3c211aa190085d9494d31a154103208facd8152431ab70a139461aa10090166`, `https://www.esdm.go.id/id/media-center/arsip-berita/lebaran-tenang-tarif-listrik-triwulan-ii-2026-tidak-naik`
- `sources/en-esdm-tariff/esdm_20260630.html`: sha256 `a1d1146fa82176b9089e2b8b2961fc9c694d53fd3a1e40c21a9fcca3439ee828`, `https://www.esdm.go.id/id/media-center/arsip-berita/jaga-daya-beli-menteri-esdm-tarif-listrik-tidak-naik`
- `sources/pet-esdm/esdm-20261218-nataru.html`: sha256 `c084b92a0d1eef47ed06c3c9afd3abf2a22c74972cb907d1306808a5c38aa796`, `https://www.esdm.go.id/id/media-center/arsip-berita/menteri-bahlil-buka-posko-nataru-pemerintah-jamin-pasokan-energi-dan-stabilitas-harga`
- `sources/en-heesi-2025/heesi-2025.pdf`: sha256 `7e4a75eb00b99208f3004b8b934b6cb304241699f6ffe97526f938c1738fdec2`, `https://esdm.go.id/assets/media/content/content-handbook-of-energy-and-economic-statistics-of-indonesia-2025.pdf`
- `sources/en-pln/pln-ta-2016-03.pdf`: sha256 `d79798a9c0176b53a7cd125ca21cd7dd9fb03cb2358874f54a4eadf41e00f694`, `https://web.archive.org/web/20261122071000id_/https://www.pln.co.id/webapi/media/file/webkorp/asset/37514db2-04a0-40d9-be31-607c36fbbfd1.pdf`
- `sources/en-pln/pln-ta-2016-04.pdf`: sha256 `9c5a4d5c4f583b5806dd52d840a94cb7d5474fca45217849a3c40fb869216701`, `https://web.archive.org/web/20261122070958id_/https://www.pln.co.id/webapi/media/file/webkorp/asset/d175ff9e-b7c2-46da-bcb7-dd35da57bb0b.pdf`
- `sources/en-pln/pln-ta-2016-05.jpg`: sha256 `8b774fd430949c1b7dc8206a354d1dcb8b2f3b81bf6b1cf846f6e71c98678a5d`, `https://web.archive.org/web/20261122071008id_/https://www.pln.co.id/webapi/media/file/webkorp/asset/dbadeb04-2de5-4780-8dcc-db65fe62488b.jpg`
- `sources/en-pln/pln-ta-2016-06.jpg`: sha256 `8a3a2ec2da51cc1eb6dd4ca9836695fef0a78d487809fff9e80b608e1292a021`, `https://web.archive.org/web/20261122070958id_/https://www.pln.co.id/webapi/media/file/webkorp/asset/130166f7-05a2-4812-837d-c1d71e43b51e.jpg`
- `sources/en-pln/pln-ta-2016-07.png`: sha256 `fdbde6c3b9c64596e98fa2e496c1b628ec8956c391754c5417a2d053a06cc103`, `https://web.archive.org/web/20261122070958id_/https://www.pln.co.id/webapi/media/file/webkorp/asset/d9463603-a1d3-4ec2-944d-2dea403532ab.png`
- `sources/en-pln/pln-ta-2016-09.png`: sha256 `2cfa8be3fb93ac6388269276eea70abf6feb85c3b75483861d0b6bee97733b37`, `https://web.archive.org/web/20261122070959id_/https://www.pln.co.id/webapi/media/file/webkorp/asset/37440159-d56d-4799-9179-3cbcd4fd8eb2.png`
- `sources/en-pln/pln-ta-2016-11.png`: sha256 `48e53c04fb7a53156d7bb0cc57d5b32aa516b02908bb50a368bc3054995d56d6`, `https://web.archive.org/web/20261122070956id_/https://www.pln.co.id/webapi/media/file/webkorp/asset/4a727f0e-c6f1-4fa8-ac44-c8abe0d50b9b.png`
- `sources/en-pln/pln-ta-2016-12.jpg`: sha256 `db57ad2313296fcd015423dc6a39d40e82ab3276c4d713d6b499bf900d1b2fe3`, `https://web.archive.org/web/20261122070956id_/https://www.pln.co.id/webapi/media/file/webkorp/asset/1496ddef-f007-4f8f-ad5f-f357aa16f3ea.jpg`
- `sources/en-pln/pln-ta-2026-q4.pdf`: sha256 `ec44652d1a30df72e9afe1546fad4a35d6aa84bb22b385293ff8f1da9e52a45c`, `https://web.archive.org/web/20261207023305id_/https://www.pln.co.id/webapi/media/file/webkorp/asset/TARIFF-ADJUSTMENT-Okt-Des-2026.pdf`
- `sources/en-pln/wb_pln_blog_201504_nohike.html`: sha256 `058200bcb3b4c2e190f02c3688ee41a6f5286f588d475dcbf2bc09113c7dd136`, `https://web.archive.org/web/20150411151853id_/http://www.pln.co.id:80/blog/pln-tidak-berencana-menaikkan-tarif-listrik-pelanggan-rumah-tangga-1-300-va-dan-2-200-va-hingga-desember-2015/`
- `sources/en-pln/wb_pln_blog_201505_nohike.html`: sha256 `065141e0a2d82cbb6da514e33923ea01107027e5a9528383329feacffe66c9aa`, `https://web.archive.org/web/20150521233624id_/http://www.pln.co.id/blog/tarif-listrik-rumah-tangga-1-300-va-dan-2-200-va-tidak-naik-bulan-ini/`
- `sources/en-pln/wb_pln_blog_jan2016.html`: sha256 `0134c05a2203798b67cde3c96dbb1db1ca7c313928429400996dc6ceb707983e`, `https://web.archive.org/web/20160106033843id_/http://www.pln.co.id:80/blog/tarif-listrik-januari-2016-turun/`
- `sources/en-pln/wb_pln_tos_2015.html`: sha256 `f5b59ec29a8f21bc8f6a44f0a4e4bc2de60beea5c0a7febbebd9efc57658b5b1`, `https://web.archive.org/web/20150410010050id_/http://www.pln.co.id:80/?p=2069`

The `pln-ta-2026-q4.pdf` file is an image only PLN determination kept as corroboration of the last quarter; nothing is quoted from it here, since PLN's terms require consent (the machine text copy is empty, as is the one for `pln-ta-2016-03.pdf`).

## 10. KEM-PPKF `2027`: electricity tariff direction
Ministry of Finance, updated edition, printed page `109` (PDF page `135`).

- **direction** (`sources/en-kemenkeu-kemppkf/kemppkf-2027-pemutakhiran.txt`, printed page 109):
  "Subsidi listrik juga diarahkan agar semakin berkeadilan dengan menargetkan hanya kepada masyarakat yang kurang mampu. Upaya ini dilakukan antara lain melalui penerapan tariff adjustment pada golongan nonsubsidi"
  Use: May say: The fiscal policy framework says targeting will be pursued partly by applying tariff adjustment to non-subsidised classes. May not say: that any rise is decided, or give an amount, date or class size.
- **households** (`sources/en-kemenkeu-kemppkf/kemppkf-2027-pemutakhiran.txt`, printed page 109):
  "Subsidi listrik untuk Rumah Tangga diberikan kepada Rumah Tangga miskin dan rentan sesuai dengan data terpadu (DTSEN) disertai dengan penyesuaian tarif (tariff adjustment) untuk pelanggan non subsidi."
  Use: May say: The stated direction keeps the household subsidy for poor and vulnerable households, with tariff adjustment for non-subsidised customers. May not say: that the 1,300 VA tariff will rise in 2027.

## 11. Electricity relief for 450 and 900 VA households, 2020 and 2021
This concerns HEESI's household average, not the 1,300 VA series. No stored document says that the relief explains the movement in HEESI's household figure.

- **start, April to June 2020** (`sources/en-esdm-relief/relief_2020q2.txt`, ESDM, 31 March 2020):
  "gratis untuk golongan pelanggan rumah tangga 450VA selama 3 bulan (April-Juni 2020), dan diskon 50 persen untuk golongan 900VA subsidi untuk periode yang sama (3 bulan)."
  Use: May say: Subsidised 450 VA households paid nothing and subsidised 900 VA households got half off for April to June 2020. May not say: that 900 VA households judged better off, or 1,300 VA households, got it.
- **extended to December 2020** (`sources/en-esdm-relief/relief_2020_ext_dec.txt`, ESDM, 11 August 2020):
  "Pemerintah memperpanjang stimulus keringanan tagihan listrik hingga Desember 2020. Keringanan ini berlaku bagi pelanggan rumah tangga daya 450 VA dengan diskon 100% dan pelanggan rumah tangga daya 900 VA bersubsidi dengan diskon 50% yang dimulai sejak April 2020."
  Use: May say: The relief was extended to December 2020 at the same rates. May not say: that it applied to all 900 VA households.
- **450 VA halved in 2021** (`sources/en-esdm-relief/relief_2021q2.txt`, ESDM, March 2021):
  "Diskon tarif tenaga listrik sebesar 50% untuk golongan rumah tangga daya 450 VA (R1/TR 450 VA)"
  Use: May say: For April to June 2021 the 450 VA household discount was 50%. May not say: that it stayed free in 2021 throughout.
- **900 VA quartered in 2021** (`sources/en-esdm-relief/relief_2021q2.txt`, same release):
  "Diskon tarif tenaga listrik sebesar 25% untuk golongan rumah tangga daya 900 VA bersubsidi (R1/TR 900 VA);"
  Use: May say: For April to June 2021 the subsidised 900 VA discount was 25%. May not say: that this is a tariff change.
- **extended to December 2021** (`sources/en-esdm-relief/relief_2021_ext_dec.txt`, ESDM, July 2021):
  "stimulus program ketenagalistrikan ini akan diperpanjang hingga akhir tahun 2021."
  Use: May say: The programme was extended to the end of 2021. May not say: that it continued into 2022.

## 13. Added originals
The KEM-PPKF PDF is a copy of the one already downloaded at the vet step. Reuse: Kemenkeu reserves its content and requires permission for commercial use (vet record; terms page not stored here); quote briefly with credit.

- `sources/en-esdm-relief/relief_2020q2.html`: sha256 `8304a51981cb3b72cdfd713e0b0418e0776e5528f685bae6802ce0d581901797`, `https://www.esdm.go.id/id/media-center/arsip-berita/bagian-perlindungan-sosial-pemerintah-bebaskan-tagihan-pelanggan-listrik-450-va-dan-beri-keringanan-pelanggan-900va-bersubsidi` retrieved `2026-12-25T22:44:23Z`
- `sources/en-esdm-relief/relief_2020_ext_dec.html`: sha256 `29fc7bd53b828c8ec3c0aef14eb9ec9caa3bec7d707a70ede2b1b4f573b50584`, `https://www.esdm.go.id/en/media-center/news-archives/pemerintah-perpanjang-stimulus-keringanan-tagihan-listrik-hingga-desember` retrieved `2026-12-25T22:44:25Z`
- `sources/en-esdm-relief/relief_2021q2.html`: sha256 `832b2586916477415b328bf1bcfbf156e5d36e19bbef783a0b1eaa29274b7806`, `https://www.esdm.go.id/id/media-center/arsip-berita/stimulus-tarif-tenaga-listrik-dilanjutkan-pada-triwulan-ii-tahun-2021` retrieved `2026-12-25T22:44:27Z`
- `sources/en-esdm-relief/relief_2021_ext_dec.html`: sha256 `2a4a53cf00c77654dfeae42918c0b3d542a2d8ed9f13f36c1b0d4be988d28c4e`, `https://www.esdm.go.id/id/media-center/arsip-berita/pemerintah-perpanjang-stimulus-program-ketenagalistrikan-hingga-desember-2021` retrieved `2026-12-25T22:44:29Z`
- `sources/en-kemenkeu-kemppkf/kemppkf-2027-pemutakhiran.pdf`: sha256 `6cc186ab6187f85db33f3a2bc037068e75636c689f1ce23a634c57757f640cf0`, `https://fiskal.kemenkeu.go.id/files/kemppkf/file/1784516761_pemutakhiran_kem_ppkf_tahun_2027.pdf` retrieved `2026-12-25T13:24:25Z`

## 14. Canonical copies and gaps
- Canonical copies for documents stored by more than one group: fuel releases (April 2016, September 2022) in `sources/pet-esdm/`; the ESDM statement of 18 December 2026 in `sources/pet-esdm/` (see `docs/prov/duplicates.md`). The duplicates under `sources/en-esdm-other/` are no longer referenced.
- Not available: the `2027` first quarter tariff (not announced in any stored document as of `2026-12-25`; recheck after `2026-12-31`).
- Not available: a stored document defining HEESI's household figure as average revenue per kWh.
- Not stored: the scanned Permen ESDM regulations other than `7` of `2024` (no text layer).
