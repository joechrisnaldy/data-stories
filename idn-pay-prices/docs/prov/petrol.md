# Provenance: petrol prices and fuel sales

Stored 2026-12-25. Data files: `data/petrol_prices.csv` and `data/heesi_fuel_sales.csv`. Every CSV row carries its own document and quote.

Status in `petrol_prices.csv`: `documented` means a stored document gives the price with the date in the row (the date may come from a companion quote below, and a list dates a step when an earlier list shows another price). `bounded` means the price is documented as in force by or on that date but the day of the step is not. `inferred` means a part of the row (here the area) is our reading, not printed. `confirmation` means the row is not a price step; it shows the price still in force on that date and does not change a time-weighted average. The bounded rows are Pertalite 8,250 (dated the last day before the next step), Pertalite 7,500 of 14 March 2016 (placeholder date of the same kind), Pertalite 7,400 (first stored list showing it) and Java Premium 6,450 of February 2019 (dated by a news report). The inferred row is Java Premium 7,600 of 1 January 2015. The `note` column says why for each. Status `matched_by_row_order` in the sales file marks continued-table rows that carry no label on their own page. Both files carry a numeric column computed by script from the printed value.

Prices are kept as printed, so the thousands separator is a full stop in Indonesian documents and a comma in the archived Pertamina lists that use one; both mean rupiah per litre.

Open limits: Pertalite's path from 5 January to 15 March 2016 is not documented (not used by the petrol line); several Java Premium prices rest on news reports; no 2022 Premium price was found.

## 1. Retail price definition: ESDM decrees and releases
- **price includes both taxes, 2017** (`sources/pet-esdm/esdm-20170929-bbm.txt`, price table, Premium row):
  "3 Bensin premium RON 88 Rp 6.450 per liter (termasuk Pajak Pertambahan Nilai dan Pajak Bahan Bakar Kendaraan Bermotor)"
  Use: May say: the government-set Premium price is a retail price per litre that includes VAT and the regional motor fuel tax (PBBKB). May not say: that every list price from Pertamina or a news report states its tax treatment; the stored Pertamina lists for petrol were not found to say so.
- **price includes both taxes, 2022** (`sources/pet-migas/migas-20220905-kepmen218.txt`, second dictum):
  "untuk jenis bensin (gasoline) RON 90 di titik serah, untuk setiap liternya ditetapkan sebesar Rp10.000,00 (sepuluh ribu rupiah) sudah termasuk Pajak Pertambahan Nilai (PPN) dan Pajak Bahan Bakar Kendaraan Bermotor (PBBKB)."
  Use: May say: the RON 90 price of Rp10,000 includes VAT and PBBKB. May not say: that the price is the unsubsidised or economic price.
- **decree text, 2022** (`sources/pet-kepmen/kepmen218-2022.txt`, PDF page 4, third dictum):
  "mulai berlaku terhitung sejak tanggal 3 September 2022 pukul 14.30 WIB."
  Use: May say: Kepmen 218.K/MG.01/MEM.M/2022 took effect on 3 September 2022 at 14.30 WIB. May not say: that the OCR text of the amount is clean; it reads the letter l for the digit one, so quote the amount from the Ditjen Migas page.

- **one price at the start of 2015** (`sources/pet-esdm/esdm-20141231-price-policy.txt`, release of 31 December 2014):
  "Dan karena ini masih masa transisi maka semua harga-harga akan ditetapkan pemerintah (single price)"
  Use: May say: at the start of 2015 ESDM described all the prices as government set. May not say: that the release names Java, Madura and Bali or any other area for the Premium price of 1 January 2015; it names none, so the Java row of that date is marked inferred.

## 2. Fuel categories: Perpres 191 of 2014 (as explained by ESDM) and Perpres 43 of 2018
- **three categories** (`sources/pet-esdm/esdm-20171103-perpres191.txt`, body, list introduction):
  "Pemerintah telah menglasifikasikan BBM menjadi tiga jenis kategori, yaitu BBM Tertentu, BBM Khusus Penugasan dan BBM Umum melalui Peraturan Presiden (Perpres) Nomor 191 Tahun 2014"
  Use: May say: Perpres 191 of 2014 sorts fuels into specific (subsidised), special assignment and general fuels. May not say: that the decree itself was stored; this is the ministry's explanation of it.
- **assigned fuel area** (`sources/pet-esdm/esdm-20171103-perpres191.txt`, list item 2):
  "Wilayah penugasan meliputi seluruh Wilayah Negara Kesatuan Republik Indonesia kecuali di wilayah Provinsi Daerah Khusus Ibukota Jakarta, Provinsi Banten, Provinsi Jawa Barat, Provinsi Jawa Tengah, Provinsi Jawa Timur, Provinsi Daerah Istimewa Yogyakarta, dan Provinsi Bali."
  Use: May say: as of 2017, assigned Premium covered Indonesia except Jakarta, Banten, West, Central and East Java, Yogyakarta and Bali. May not say: that the assignment area was the same after Perpres 43 of 2018.
- **JMB Premium was a general fuel** (`sources/pet-esdm/esdm-20171103-perpres191.txt`, body):
  "Premium yang diecerkan di wilayah Jamali juga bukanlah merupakan BBM Khusus Penugasan, namun masuk kategori BBM Umum yang harganya ditetapkan oleh PT Pertamina (Persero)"
  Use: May say: in 2017, Premium in Java, Madura and Bali was priced by Pertamina, not by the government. May not say: that this still held after 2018.
- **JMB Premium price confirmation, 2017** (`sources/pet-esdm/esdm-20171103-perpres191.txt`, body):
  "di wilayah Jamali, harga eceran untuk BBM Premium di SPBU Pertamina sebesar Rp 6.550 per liter, bukan Rp. 6.450 per liter sebagaimana ditetapkan Pemerintah."
  Use: May say: in November 2017, Premium cost Rp6,550 in Java, Madura and Bali and Rp6,450 by government price elsewhere. May not say: the date on which 6,550 began.
- **Premium mandatory in JMB, 2018** (`sources/pet-esdm/esdm-20180531-perpres43.txt`, body):
  "maka BBM jenis bensin (gasoline) RON minimum 88 (Premium) wajib tersedia di SPBU-SPBU wilayah Jawa, Madura dan Bali."
  Use: May say: Perpres 43 of 2018 required stations in Java, Madura and Bali to stock Premium. May not say: that every station did stock it.

## 3. RON 90 becomes the assigned fuel: Kepmen ESDM 37 of 2022
- **replacement of Premium** (`sources/pet-esdm/esdm-20220329-pertalite-jbkp.txt`, first paragraph, 29 March 2022 release):
  "Pemerintah menetapkan jenis bensin RON 90 dengan nama dagang Pertalite menjadi Jenis Bahan Bakar Khusus Penugasan (JBKP) menggantikan bensin RON 88 atau Premium."
  Use: May say: the government made Pertalite (RON 90) the assigned fuel in place of Premium (RON 88). May not say: that the change was announced before 1 January 2022; the decree is backdated.
- **one price of Rp7,650** (`sources/pet-kepmen/kepmen37-2022-abstract.txt`, PDF page 1 of the abstract):
  "Gasoline) RON 90 di titik serah, setiap liternya ditetapkan sebesar Rp 7.650,00 (tujuh ribu enam ratus lima puluh rupiah)"
  Use: May say: Kepmen 37.K/HK.02/MEM.M/2022 sets one RON 90 retail price of Rp7,650, taxes included. May not say: the word national as a quotation; it is our reading of a single price with no regional tiers.
- **backdating** (`sources/pet-kepmen/kepmen37-2022-abstract.txt`, PDF page 1, notes):
  "Kepmen ini mulai berlaku pada tanggal ditetapkan dan berlaku surut sejak tanggal 1 Januari 2022.."
  Use: May say: the decree applies from 1 January 2022. May not say: that stations outside Jakarta charged Rp7,650 from that day; the first stored uniform list is dated 1 April 2022.
- **signing date** (`sources/pet-kepmen/kepmen37-2022-abstract.txt`, PDF page 1, notes):
  "Ditetapkan di Jakarta, 10 Maret 2022."
  Use: May say: the decree was signed on 10 March 2022. May not say: that the full decree text was read; only the abstract has a text layer.
- **first stored uniform list** (`sources/pet-pertamina/bbk-20220401.txt`, price table):
  "Prov. DKI Jakarta 7.650 12.500"
  Use: May say: Pertalite cost Rp7,650 in Jakarta on the 1 April 2022 list (the list shows the same figure in every area). May not say: a price for January to March 2022 outside Jakarta.

## 4. The 3 September 2022 rise and the latest confirmations of Rp10,000
- **rise from 7,650 to 10,000** (`sources/pet-esdm/esdm-20220903-price-rise.txt`, release body):
  "tanggal 3 September 2022, pukul 14.30 WIB, Pemerintah memutuskan untuk menyesuaikan harga BBM antara lain Pertalite dari Rp7.650 per liter menjadi Rp10.000 per liter,"
  Use: May say: on 3 September 2022 at 14.30 WIB Pertalite went from Rp7,650 to Rp10,000 per litre. May not say: that other fuels rose by the same share.
- **official price, October 2026** (`sources/pet-kemenkeu/kemenkeu-apbnkita-202611.txt`, PDF page 27, APBN KiTa deck, November 2026):
  "Pertalite Okt: Rp10.000 jual, Rp18.102 keekonomian"
  Use: May say: the Finance Ministry showed Pertalite selling at Rp10,000 in October 2026. May not say: a price for November or December 2026 from this document.
- **no-rise pledge, 18 December 2026** (`sources/pet-esdm/esdm-20261218-nataru.txt`, first paragraph):
  "tidak akan menaikkan harga BBM, LPG, dan tarif listrik hingga 31 Desember 2026."
  Use: May say: on 18 December 2026 ESDM said fuel prices would not rise before the end of 2026. May not say: that this sentence names the Pertalite price; it does not.
- **latest stored mention of the price, 17 December 2026** (`sources/scen-owrite/owrite-20261217.txt`, news report quoting the Indef GTI expert):
  "harga Pertalite yang saat ini Rp10.000 per liter berpotensi naik menjadi Rp11.000 per liter pada Januari 2027."
  Use: May say: a news report of 17 December 2026 gave Rp10,000 as the current Pertalite price. May not say: that a rise to Rp11,000 is decided; it is a proposal.

## 5. Regional tiers until 2021: the series uses DKI Jakarta

On every stored Pertamina list from March 2017 on that prints a Jakarta row, no province or zone read by script shows a Pertalite price below Jakarta's, so the Jakarta line is the lowest tier: many buyers outside Jakarta paid the same, and some paid more.
- **tiers, 2021 list, lowest tier** (`sources/pet-pertamina/bbk-20210918.txt`, price table, 18 September 2021):
  "Prov. DKI Jakarta 7.650 9.000 12.300 9.500 11.150"
  Use: May say: on the 18 September 2021 list Jakarta Pertalite (first column) was Rp7,650. May not say: that Rp7,650 was a national price.
- **tiers, 2021 list, higher tier** (`sources/pet-pertamina/bbk-20210918.txt`, price table, 18 September 2021):
  "Prov. Sumatera Utara 7.850 9.200 12.500 9.700 11.350"
  Use: May say: some provinces paid more than Jakarta, for example Rp7,850 in North Sumatra. May not say: the size of the gap in every year.
- **tiers, 2021 list, top tier** (`sources/pet-pertamina/bbk-20210918.txt`, price table, 18 September 2021):
  "Prov. Bengkulu 8.000 9.400 12.700 9.900 11.550"
  Use: May say: the highest tier on that list was Rp8,000. May not say: that the same provinces were in the top tier in other years.
- **tiers already in March 2017** (`sources/pet-pertamina/bbk-20170321.txt`, price table, Riau row):
  "Riau 7,800 8,250 9250 7,500 9,050"
  Use: May say: on the 21 March 2017 list Riau Pertalite (first column) was above Jakarta's Rp7,400, so regional tiers existed by then. May not say: when they began.
- **a tier change, January 2021** (`sources/pet-pertamina-checks/bbk-20210101.txt`, list introduction):
  "kecuali di Provinsi Bengkulu karena adanya perubahan kebijakan PBBKB pemerintah daerah Bengkulu dari sebelumnya 5% menjadi 10%."
  Use: May say: the Bengkulu price changed on the 1 January 2021 list because the province raised its motor fuel tax. May not say: that Jakarta's price changed.
- **a tier change, April 2021** (`sources/pet-pertamina-checks/bbk-20210401.txt`, list introduction):
  "kecuali di Provinsi Sumatera Utara karena adanya perubahan kebijakan PBBKB pemerintah daerah Provinsi Sumatera Utara dari sebelumnya 5% menjadi 7,5%."
  Use: May say: North Sumatra's price changed on the 1 April 2021 list because the province raised its motor fuel tax. May not say: the same cause for every regional tier.
- **column order, 2016 list** (`sources/pet-pertamina/bbk-20160515.txt`, table header):
  "terhitung mulai tanggal 15 Mei 2016 : Propinsi PERTAMAX PERTAMAX PLUS Pertamina DEX Pertalite"
  Use: May say: in the 2016 list Pertalite is the fourth price column. May not say: anything about rows with fewer values than columns.
- **column order, January 2017 list** (`sources/pet-pertamina/bbk-20170105.txt`, table header):
  "Propinsi PERTAMAX PERTAMAX PLUS Pertamina DEX Dexlite Pertalite Pertamax Turbo"
  Use: May say: in the January 2017 list Pertalite is the fifth price column. May not say: that later lists use the same order; from March 2017 Pertalite comes first.
- **column order, later lists** (`sources/pet-pertamina/bbk-20170321.txt`, table header):
  "WILAYAH PERTALITE PERTAMAX PERTAMAX TURBO PERTAMAX RACING DEXLITE PERTAMINA DEX"
  Use: May say: from the March 2017 list on, Pertalite is the first price column. May not say: a price from the header alone.

## 6. Pertalite steps and their limits, 2015 to 2019
- **launch, 24 July 2015** (`sources/pet-migas/migas-20150724-pertalite-launch.txt`, Ditjen Migas release dated 24 July 2015):
  "Peluncuran Pertalite yang saat ini dibandrol Rp 8.400 per liter"
  Use: May say: Pertalite launched at Rp8,400. May not say: that this was a national price; it was a market test in a few cities.
- **cut dated 1 October 2015** (`sources/pet-migas/migas-20151008-package3.txt`, Ditjen Migas release on policy package three):
  "Pertalite turun dari Rp 8.400 per liter menjadi Rp 8.300 per liter dan berlaku sejak 1 Oktober 2015"
  Use: May say: the ministry dated the cut to Rp8,300 to 1 October 2015. May not say: that the date is undisputed.
- **conflicting date in a news report** (`sources/pet-news/kontan-20150904.txt`, body):
  "harga bensin Pertalite turun Rp 100 per liter sejak 1 September 2015."
  Use: May say: Kontan dated the same cut to 1 September 2015; the series follows the ministry. May not say: that 1 September is the series date.
- **price before 5 January 2016** (`sources/pet-setkab/setkab-20160104.txt`, Setkab page of 4 January 2016):
  "Pertalite turun Rp350 dari Rp8.250 ke Rp7.900,"
  Use: May say: Pertalite went from Rp8,250 to Rp7,900 on 5 January 2016. May not say: when Rp8,300 became Rp8,250; no stored document dates it (the CSV row is marked bounded).
- **1 March 2016 price period, other fuels** (`sources/pet-setkab/setkab-20160315.txt`, quote of the Pertamina spokesperson):
  "Harga bahan bakar tersebut turun sebesar Rp200 per liter dari harga yang berlaku pada periode 1 Maret 2016 lalu"
  Use: May say: this sentence refers to the fuels named before it, Pertamax, Pertamax Plus and Pertamina Dex among them, and Pertalite's level is given separately below. May not say: that Rp7,500 was in force from 1 March 2016; the date is not attached to Pertalite, and the row is marked bounded.
- **the 1 March 2016 list has no Pertalite column** (`sources/pet-pertamina-checks/bbk-20160301.txt`, table header):
  "terhitung mulai tanggal 01 Maret 2016 : Propinsi PERTAMAX PERTAMAX PLUS Pertamina DEX Kepulauan Riau"
  Use: May say: the stored 1 March 2016 list does not print a Pertalite price. May not say: that the price did or did not change that day.
- **15 March 2016** (`sources/pet-setkab/setkab-20160315.txt`, Setkab page of 15 March 2016):
  "Pertalite juga turun Rp200 per liter, dimana di Jakarta Pertalite dijual di harga Rp7.300 per liter, turun dari Rp7.500 per liter."
  Use: May say: Jakarta Pertalite went from Rp7,500 to Rp7,300 on 15 March 2016 (Rp7,500 is known only as the price in force just before). May not say: that every region had these two levels.
- **30 March 2016** (`sources/pet-setkab/setkab-20160330.txt`, Setkab page of 30 March 2016):
  "Untuk BBM Umum jenis Pertalite turun dari harga Rp7.300 per liter, menjadi Rp7.100 per liter."
  Use: May say: Pertalite went from Rp7,300 to Rp7,100 from 30 March 2016. May not say: that these levels applied outside the lowest tier.
- **unreliable 1 March report** (`sources/pet-news/liputan6-20160301.txt`, body):
  "Pertalite, turun harga dari Rp 100 per liter menjadi Rp 7.600 dari harga sebelumnya rp 7.500 per liter."
  Use: May say: only that a news report printed a garbled cut on 1 March 2016 naming 7,600 and 7,500; it suggests an undated step through 7,600. May not say: a dated Rp7,600 price; the sentence contradicts itself and no CSV row uses it.
- **conflicting ministry release** (`sources/pet-esdm/esdm-20160315-bbu.txt`, body):
  "dimana di Jakarta Pertalite dijual di harga Rp7.5000 per liter, turun dari Rp7.700 per liter."
  Use: May say: the ESDM release of 15 March 2016 disagrees with Setkab (and misprints the figure); the series follows Setkab and the Pertamina list. May not say: Rp7,500 as the price after 15 March.
- **15 May 2016 date** (`sources/pet-news/merdeka-20160515.txt`, quote of the Pertamina director):
  "perubahan harga terhitung mulai pukul 00.00 WIB tanggal 15 Mei 2016," kata Dwi pada acara Gerakan Potong 10 Persen"
  Use: May say: Pertamina changed non-subsidised prices on 15 May 2016. May not say: the Jakarta level from this page; the level comes from the Pertamina list.
- **16 December 2016 date** (`sources/pet-news/cnnindonesia-20161216.txt`, first paragraph):
  "mengerek harga sebesar Rp150 per liter mulai tanggal 16 Desember 2016 pukul 00.00 WIB."
  Use: May say: Pertalite rose by Rp150 on 16 December 2016. May not say: that this is an official document; it is a news report.
- **5 January 2017 confirmation** (`sources/pet-setkab/setkab-20170106.txt`, body):
  "Adapun, di daerah yang sama Pertalite menjadi Rp7.350 per liter dari sebelumnya Rp7.050 per liter."
  Use: May say: Setkab confirms the step from Rp7,050 to Rp7,350 in Jakarta, Java and Bali. May not say: that the step held outside those areas.
- **22 April 2017 list** (`sources/pet-pertamina/bbk-20170422.txt`, price table):
  "DKI Jakarta 7,400 8,250 9250 42,000 7,300 8,500"
  Use: May say: Rp7,400 still held on the 22 April 2017 list. May not say: the day Rp7,400 began; the CSV row dated by the 21 March list is bounded.
- **13 January 2018 list** (`sources/pet-pertamina/bbk-20180113.txt`, price table):
  "Prov. DKI Jakarta 7500 8600 9600 42000 7300 9250"
  Use: May say: Rp7,500 still held on the 13 January 2018 list. May not say: the price between lists for dates not listed.
- **24 February 2018 list** (`sources/pet-pertamina/bbk-20180224.txt`, price table):
  "Prov. DKI Jakarta 7,600 8,900 10,100 42,000 8,100 10,000 7,500 9,600"
  Use: May say: Rp7,600 still held on the 24 February 2018 list. May not say: the price of any other fuel without its column header.
- **10 October 2018 list** (`sources/pet-pertamina/bbk-20181010.txt`, price table):
  "Prov. DKI Jakarta Rp7,800 Rp10,400 Rp12,250 Rp42,000 Rp10,500 Rp11,850 Rp9,800 Rp12,870"
  Use: May say: Rp7,800 still held on 10 October 2018, before the cut on the 5 January 2019 list. May not say: the day the cut was decided.

## 7. Effective dates of the rows
- **launch release date** (`sources/pet-migas/migas-20150724-pertalite-launch.txt`, dateline):
  "Post 24 Juli 2015"
  Use: May say: the 8,400 row is dated 24 July 2015, the day of the release. May not say: that the first sale was not earlier.
- **market test cities** (`sources/pet-migas/migas-20150724-pertalite-launch.txt`, body):
  "Uji pasar Pertalite dilakukan di 101 SPBU tiga kota yaitu Jakarta & Bandung (68 SPBU) dan Surabaya (33 SPBU)."
  Use: May say: the launch was a market test at 101 stations in Jakarta, Bandung and Surabaya. May not say: that Pertalite was sold nationwide in July 2015.
- **5 January 2016** (`sources/pet-setkab/setkab-20160104.txt`, body):
  "harga baru BBM yang berlaku mulai Selasa (5/1) pukul 00.00 WIB."
  Use: May say: the January 2016 prices took effect on 5 January 2016. May not say: the date of any earlier step.
- **15 March 2016** (`sources/pet-setkab/setkab-20160315.txt`, first paragraph):
  "terhitung mulai Selasa (15/3) ini menurunkan harga"
  Use: May say: the March cut to Rp7,300 is dated 15 March 2016. May not say: more than the date.
- **30 March 2016** (`sources/pet-setkab/setkab-20160330.txt`, first paragraph):
  "terhitung mulai Rabu (30/3) pukul 00.00 WIB ini."
  Use: May say: the cut to Rp7,100 is dated 30 March 2016. May not say: more than the date.
- **list date 2017-01-05** (`sources/pet-pertamina/bbk-20170105.txt`, list title):
  "terhitung mulai tanggal 05 Januari 2017"
  Use: May say: the Pertamina list is effective from the date in its title. May not say: that the price changed on that day, unless an earlier list shows another price.
- **list date 2017-03-21** (`sources/pet-pertamina/bbk-20170321.txt`, list title):
  "terhitung mulai tanggal 21 Maret 2017"
  Use: May say: the Pertamina list is effective from the date in its title. May not say: that the price changed on that day, unless an earlier list shows another price.
- **list date 2017-04-29** (`sources/pet-pertamina/bbk-20170429.txt`, list title):
  "Daftar Harga BBK Tmt 29 April 2017 2017-04-28"
  Use: May say: the Pertamina list is effective from the date in its title. May not say: that the price changed on that day, unless an earlier list shows another price.
- **list date 2018-01-20** (`sources/pet-pertamina/bbk-20180120.txt`, list title):
  "Daftar Harga BBK Tmt 20 Januari 2018 2018-01-19"
  Use: May say: the Pertamina list is effective from the date in its title. May not say: that the price changed on that day, unless an earlier list shows another price.
- **list date 2018-03-24** (`sources/pet-pertamina/bbk-20180324.txt`, list title):
  "Daftar Harga BBK Tmt 24 Maret2018 2018-03-23"
  Use: May say: the Pertamina list is effective from the date in its title. May not say: that the price changed on that day, unless an earlier list shows another price.
- **list date 2019-01-05** (`sources/pet-pertamina/bbk-20190105.txt`, list title):
  "Daftar Harga BBK Tmt 5 Januari 2019 2019-01-04"
  Use: May say: the Pertamina list is effective from the date in its title. May not say: that the price changed on that day, unless an earlier list shows another price.
- **list date 2018-01-13** (`sources/pet-pertamina/bbk-20180113.txt`, list title):
  "Daftar Harga BBK Tmt 13 Januari 2018 2018-01-12"
  Use: May say: the Pertamina list is effective from the date in its title. May not say: that the price changed on that day, unless an earlier list shows another price.

## 8. Premium steps and their limits
- **outside JMB, 28 March 2015 date** (`sources/pet-esdm/esdm-20150328-bbm.txt`, body):
  "per tanggal 28 Maret 2015 pukul 00.00 WIB harga BBM jenis Bensin Premium RON 88 di Wilayah Penugasan Luar Jawa-Madura-Bali"
  Use: May say: the outside-JMB step to Rp7,300 (table row) took effect on 28 March 2015. May not say: the Java price from this release.
- **5 January 2016 date** (`sources/pet-esdm/esdm-20160105-bbm.txt`, body):
  "tanggal5 Januari 2016 pukul 00.00 WIB, Pemerintah memutuskanuntuk menurunkan harga BBM jenis Bensin Premium RON 88"
  Use: May say: the outside-JMB step to Rp6,950 took effect on 5 January 2016. May not say: anything from the missing spaces; they are in the page itself.
- **1 April 2016 date** (`sources/pet-news/aktual-20160330.txt`, first paragraph):
  "mulai 1 April 2016 pukul 00.00 WIB, harga jual BBM jenis Premium dan Solar turun Rp500 per liter."
  Use: May say: the April 2016 cut took effect on 1 April 2016. May not say: that the Java figure is official; it rests on this news report.
- **outside JMB unchanged, 2021** (`sources/pet-kepmen/kepmen125-2021.txt`, second dictum):
  "setiap liternya ditetapkan sebesar Rp6.450,00 (enam ribu empat ratus lima puluh rupiah)"
  Use: May say: the government Premium price was still Rp6,450 under Kepmen 125.K of 2021, effective 1 July 2021. May not say: a Java price from this decree.
- **2019 report dateline** (`sources/pet-news/detik-20190211.txt`, article head):
  "Senin, 11 Feb 2019 06:26 WIB"
  Use: May say: the Java cut to Rp6,450 was reported as already in force in a report of 11 February 2019. The same page quotes the Director General of Oil and Gas speaking on 10 February 2019 about the cut; that sentence is printed twice on the page, so it is not quoted here. The CSV row is dated 10 February and marked bounded. May not say: that an official document fixes the day.
- **2019 equal prices** (`sources/pet-news/detik-20190211.txt`, intro):
  "Dengan demikian, harga Premium di Jamali dan non-Jamali sama."
  Use: May say: from February 2019 Premium cost the same inside and outside Java, Madura and Bali. May not say: that Premium was still widely sold.

## 9. No 2022 Premium price
- **BPH Migas FAQ, 2022** (`sources/pet-bphmigas/bphmigas-2022-faq.txt`, PDF page 12):
  "Premium sudah tidak didistribusikan lagi dan sudah digantikan dengan Pertalite."
  Use: May say: by the 2022 FAQ Premium was no longer distributed. No Premium retail price for 2022 was found in the stored documents, so the series has none. May not say: that the price was zero, or that the last decree price applied to actual sales in 2022.

## 10. Fuel sales by grade: ESDM HEESI 2025, table 6.2.4
- **table title and first columns** (`sources/en-heesi-2025/heesi-2025.txt`, PDF page 96):
  "6.2.4 Domestic Oil Fuels Sales Fuel Types 2015 2016 2017 2018 2019"
  Use: May say: table 6.2.4 gives domestic oil fuel sales by fuel type and year. May not say: that these are consumption surveys or litres bought by households.
- **unit** (`sources/en-heesi-2025/heesi-2025.txt`, PDF page 97, header of the continued table):
  "(Kilo Liter) 2020 2021 2022 2023 20243) 2025"
  Use: May say: the table is in kilolitres. May not say: that the year label 20243 is a year; the trailing digit is a footnote mark for revised data.
- **RON 88 rows** (`sources/en-heesi-2025/heesi-2025.txt`, PDF page 96):
  "RON 88 28,107,022 21,679,698 12,492,553 10,754,461 11,685,293"
  Use: May say: Premium (RON 88) sales for 2015 to 2019. May not say: sales by region.
- **RON 90 rows** (`sources/en-heesi-2025/heesi-2025.txt`, PDF page 96):
  "Gasoline RON 90 379,959 5,805,228 14,487,098 17,706,790 19,410,819"
  Use: May say: Pertalite (RON 90) sales for 2015 to 2019. May not say: sales by region.
- **RON 88 continued** (`sources/en-heesi-2025/heesi-2025.txt`, PDF page 97, third data row):
  "(Kilo Liter) 2020 2021 2022 2023 20243) 2025 1,453 1,047 1,409 1,670 1,212 1,230 2,774,198 2,031,726 3,320,023 4,331,309 4,576,158 4,648,137 8,640,647 3,461,421 6,303 0 0 0"
  Use: May say: RON 88 sales for 2020 to 2025 (the last six figures of the quote). May not say: that the row carries its own label on that page; it is matched by row order, confirmed by the column totals.
- **RON 90 continued** (`sources/en-heesi-2025/heesi-2025.txt`, PDF page 97, tenth data row):
  "18,143,189 23,297,401 29,697,521 30,223,847 29,857,094 28,215,883"
  Use: May say: RON 90 sales for 2020 to 2025. May not say: that the row carries its own label on that page; it is matched by row order, confirmed by the column totals.
- **RON 92 rows** (`sources/en-heesi-2025/heesi-2025.txt`, PDF page 96):
  "Gasoline RON 92 2,761,956 4,780,929 6,188,300 5,643,055 4,254,343"
  Use: May say: from 2017 Pertalite was the best-selling petrol grade in HEESI's table. May not say: that most petrol sold in 2017 was Pertalite (it was under half of the four grades listed).
- **RON 92 continued** (`sources/en-heesi-2025/heesi-2025.txt`, PDF page 97, ninth data row):
  "4,056,945 5,713,190 5,776,110 5,438,351 6,390,432 7,872,099"
  Use: May say: Pertalite outsold RON 92 in every year from 2020 to 2025. May not say: the row's label from this page alone (rows continue in the order of the previous page).
- **sources line** (`sources/en-heesi-2025/heesi-2025.txt`, PDF page 96, foot of table):
  "Sources : 1. Directorate General of Oil and Gas 2. Regulatory Body for Oil and Gas Downstream Activity"
  Use: May say: the figures come from Ditjen Migas and BPH Migas. May not say: that ESDM audited them.
- **gasoline definition** (`sources/en-heesi-2025/heesi-2025.txt`, glossary, PDF page 166):
  "available in the market as gasoline RON 88, gasoline RON 90, gasoline RON 92, and"
  Use: May say: HEESI counts these grades as motor gasoline. May not say: that grade shares equal shares of vehicles or buyers.

## 11. The petrol line, its years, and confirmations

Line used by the design: Premium RON 88 at the government price outside Java, Madura and Bali (`area` = `outside_jmb`) through 2016; Pertalite RON 90 at the Jakarta price (`dki`) from 2017, starting the year at the 16 December 2016 price; one national price (`national`) from 2022. Every other row is context.

Time-weighted averages in rupiah per litre, computed by `avg.py` in the scratch folder from `petrol_prices.csv` (the build script must recompute them): 2015 `7,199.2`; 2016 `6,578.1`; 2017 `7,453.6` to `7,463.7` (bounded); 2018 `7,749.9`; 2019 `7,651.6`; 2020 `7,650`; 2021 `7,650`; 2022 `8,422.6`; 2023 `10,000`; 2024 `10,000`.

Only 2017 is bounded: the step from Rp7,350 to Rp7,400 took place after 5 January 2017 and by the 21 March 2017 list, and no list between those two was found in the Internet Archive index. The upper figure assumes the step on 6 January.

Holding assumptions: a price is carried forward until the next dated step. 2023 has no row of its own; it carries the September 2022 price, and HEESI table 4.4 (another group's `heesi_t44.csv`) records the same gasoline value for 2022, 2023 and 2024. The 2016 average agrees with HEESI's 2016 gasoline figure after conversion (a check for the build, not a source for the line).

- **2024 retail price** (`sources/pet-kemenkeu-2025/kemenkeu-apbnkita-202503.txt`, APBN KiTa deck of March 2025, subsidy table, Pertalite line):
  "Rp11.700 Rp10.000 Rp1.700/L > 157,4 juta"
  Use: May say: the Finance Ministry showed Pertalite's retail price as Rp10,000, against a full price of Rp11,700, in a subsidy table with 2024 beneficiaries. May not say: that the table dates the retail price day by day.

## 12. Reuse terms
- **ESDM** (`sources/pet-esdm/esdm-20220903-price-rise.txt`, page footer):
  "Hak Cipta © 2026 Kementerian Energi dan Sumber Daya Mineral"
  Use: May say: the ministry claims copyright on its site. No terms of use or licence statement was found in the stored ESDM pages, the decree PDFs or the HEESI book. May not say: that reuse is licensed.
- **Ditjen Migas** (`sources/pet-migas/migas-20150724-pertalite-launch.txt`, page footer):
  "Copyright © 2026. Kementerian ESDM Ditjen Migas. All Rights Reserved."
  Use: May say: rights are reserved. No terms page was found among the stored pages. May not say: that reuse is licensed.
- **BPH Migas** (`sources/pet-bphmigas/bphmigas-20150301-premium.txt`, page footer):
  "© 2021- Hak Cipta Dilindungi Undang-Undang"
  Use: May say: BPH Migas states the content is protected by copyright law. No terms page was found among the stored pages. May not say: that reuse is licensed.
- **Setkab** (`sources/pet-setkab/setkab-20160315.txt`, page footer):
  "Copyright © Sekretariat Kabinet Republik Indonesia All rights reserved."
  Use: May say: rights are reserved. No terms page was found among the stored pages. May not say: that reuse is licensed.
- **Pertamina** (`sources/pet-pertamina/bbk-20220903.txt`, page footer):
  "© Copyright PT Pertamina(Persero) 2020. All Right Reserved"
  Use: May say: rights are reserved; print dated prices as facts with attribution. May not say: that the lists may be reproduced.
- **Kemenkeu JDIH terms** (`sources/pet-terms/jdih-kemenkeu-terms.txt`, Prasyarat, Copyright heading):
  "Segala bentuk penggunaan material yang bersifat komersial harus mendapatkan izin dari Biro Hukum Kementerian Keuangan."
  Use: May say: commercial use of material on the JDIH Kemenkeu site needs permission from the ministry's legal bureau. May not say: that these terms cover the APBN KiTa deck on media.kemenkeu.go.id; no terms statement was found for that host (the main site's terms page returned only a script shell).
- **copyright law, article 42** (`sources/pet-terms/uu28-2014.txt`, PDF page 20):
  "Tidak ada Hak Cipta atas hasil karya berupa: a. hasil rapat terbuka lembaga negara; b. peraturan perundang-undangan;"
  Use: May say: Indonesian regulations, such as the price decrees, carry no copyright. May not say: that government websites, press releases or statistics books are free of copyright.
- **news: detik** (`sources/pet-news/detik-20190211.txt`, page footer):
  "Copyright @ 2026 detikcom. All right reserved"
  Use: May say: quote briefly with attribution. No licence was looked up for news sites beyond the stored pages. May not say: that republication is allowed.
- **news: Liputan6** (`sources/pet-news/liputan6-20150328.txt`, page footer):
  "Copyright © 2026 Liputan6.com KLY KapanLagi Youniverse All Right Reserved."
  Use: May say: quote briefly with attribution (Merdeka pages carry the same group's notice). May not say: that republication is allowed.
- **news: Aktual** (`sources/pet-news/aktual-20160330.txt`, page footer):
  "© Copyright 2012-2026 Aktual.Com"
  Use: May say: quote briefly with attribution. May not say: that republication is allowed.
- **news: Kontan** (`sources/pet-news/kontan-20150904.txt`, page foot, disclaimer):
  "Seluruh konten berita yang ditayangkan di kontan.co.id ini merupakan tanggung jawab Pemimpin Redaksi."
  Use: May say: Kontan states editorial responsibility; no reuse licence was found on the stored page. The same holds for the stored CNN Indonesia and Owrite pages. May not say: that republication is allowed.

## 13. Stored documents, addresses and checksums

- `sources/pet-bphmigas/bphmigas-20150301-premium.html`: `https://www.bphmigas.go.id/per-1-maret-2015-harga-bensin-premium-rp-6-800-per-liter` retrieved `2026-12-25T14:29:54Z`, sha256 `8eba212011741a524ce6acf6a4e1525b40512e97a040aaa9c53512e97ac6af70`
- `sources/pet-bphmigas/bphmigas-2022-faq.pdf`: `https://www.bphmigas.go.id/wp-content/uploads/2022/07/Fre-1k.pdf` retrieved `2026-12-25T14:36:51Z`, sha256 `dd0c61c3a7af34ced1c20826c1294ab09ffdbbb227399222e38be8fe53c32b0d`
- `sources/pet-esdm/esdm-20141231-price-policy.html`: `https://esdm.go.id/id/media-center/arsip-berita/kebijakan-baru-penetapan-harga-bahan-bakar-minyak` retrieved `2026-12-25T14:11:33Z`, sha256 `7eae8430ad2388a1b053639b0e926b7458cee304d092f65eec4c9576001af914`
- `sources/pet-esdm/esdm-20150119-premium.html`: `https://esdm.go.id/id/media-center/arsip-berita/per-19-januari-2015-harga-premium-rp-6600-liter-dan-solar-rp-6400-liter` retrieved `2026-12-25T14:11:35Z`, sha256 `a179de109bb6fc63c4b51ddca048b36ea9f372bfa42bbf101595810f95e42615`
- `sources/pet-esdm/esdm-20150328-bbm.html`: `https://esdm.go.id/id/media-center/arsip-berita/penetapan-harga-bbm-berlaku-mulai-28-maret-2015` retrieved `2026-12-25T14:11:39Z`, sha256 `e6b926cb4c3dd303510b67c88f6b2de23e98342cd804801fde0e480aefd38380`
- `sources/pet-esdm/esdm-20160105-bbm.html`: `https://www.esdm.go.id/id/media-center/arsip-berita/penetapan-harga-bbm-berlaku-mulai-5-januari-2016` retrieved `2026-12-25T14:11:40Z`, sha256 `42ad24ac354c72f5b6397cf0372bd9ee4de3c6a9f497d6e2f29d9e0ef77cb864`
- `sources/pet-esdm/esdm-20160315-bbu.html`: `https://www.esdm.go.id/id/media-center/arsip-berita/pertamina-turunkan-harga-bahan-bakar-umum-rp200-per-liter` retrieved `2026-12-25T14:28:35Z`, sha256 `54785a1db15b1b05471ee769d61a331a991a849390f5c9d09a2c3c574cdf42d7`
- `sources/pet-esdm/esdm-20160401-bbm.html`: `https://www.esdm.go.id/id/media-center/arsip-berita/penetapan-harga-bbm-berlaku-1-april-2016` retrieved `2026-12-25T14:11:42Z`, sha256 `0cf818d6f4e602fde82abbc14eaa49bf390ea3f5d56c66297018d8891a0f386f`
- `sources/pet-esdm/esdm-20170929-bbm.html`: `https://www.esdm.go.id/id/media-center/arsip-berita/harga-bbm-mulai-1-oktober-2017-tidak-naik` retrieved `2026-12-25T14:11:46Z`, sha256 `55d1db7bda67db907cb4e28385b7510204d25760a3f9be59fc8f71d3c7fcf154`
- `sources/pet-esdm/esdm-20171103-perpres191.html`: `https://www.esdm.go.id/id/media-center/arsip-berita/memahami-jenis-bbm-sesuai-perpres-no-191-2014` retrieved `2026-12-25T14:28:31Z`, sha256 `89c86369f31e10b53d991545f078bd4e115cd378c7919458869f5a7c1f061f33`
- `sources/pet-esdm/esdm-20180531-perpres43.html`: `https://www.esdm.go.id/id/berita-unit/direktorat-jenderal-minyak-dan-gas-bumi/presiden-jokowi-teken-perpres-nomor-43-tahun-2018-premium-wajib-tersedia-di-jamali` retrieved `2026-12-25T14:29:00Z`, sha256 `5994a194de3feb7898e01721f3000ec5aa76a4f1ef65690cbac5bc9fbd7958a7`
- `sources/pet-esdm/esdm-20220329-pertalite-jbkp.html`: `https://www.esdm.go.id/id/berita-unit/direktorat-jenderal-minyak-dan-gas-bumi/pemerintah-tetapkan-pertalite-jadi-bbm-khusus-penugasan` retrieved `2026-12-25T14:28:39Z`, sha256 `8a0f226fdd88694bdbc44841c1d53de36fffa1d9eda3579de36eb43911c46f13`
- `sources/pet-esdm/esdm-20220903-price-rise.html`: `https://esdm.go.id/id/media-center/arsip-berita/pengalihan-subsidi-bbm-demi-subsidi-tepat-sasaran-dan-antisipasi-gejolak-minyak-dunia` retrieved `2026-12-25T14:11:58Z`, sha256 `a07719ff4de9a5c55cc36954ecc7c0f91756531f380c24841bc8a56a91780bdc`
- `sources/pet-esdm/esdm-20261218-nataru.html`: `https://www.esdm.go.id/id/media-center/arsip-berita/menteri-bahlil-buka-posko-nataru-pemerintah-jamin-pasokan-energi-dan-stabilitas-harga` retrieved `2026-12-25T14:31:50Z`, sha256 `c084b92a0d1eef47ed06c3c9afd3abf2a22c74972cb907d1306808a5c38aa796`
- `sources/pet-kemenkeu/kemenkeu-apbnkita-202611.pdf`: `https://media.kemenkeu.go.id/getmedia/e15f6400-fc1e-4c21-aa7f-903cc971721d/Publikasi-Web-Konpers-APBN-KITA-Nov-2026.pdf?ext=.pdf` retrieved `2026-12-25T14:32:11Z`, sha256 `7ba35c1bec065bec7591bc2c14338a06a7a0a8627ee91e555f46e9d78ad9b96f`
- `sources/pet-kepmen/kepmen125-2021.pdf`: `https://jdih.esdm.go.id/dokumen/download?id=Kepmen+ESDM+No.+125.K_HK.02-MEM.M-2021.pdf` retrieved `2026-12-25T14:36:40Z`, sha256 `e6768efd5055cea50e18525f36619341a4f3dacf0d92b2024599e77b19abb790`
- `sources/pet-kepmen/kepmen218-2022.pdf`: `https://jdih.esdm.go.id/dokumen/download?id=SALINAN+KEPMEN+218+K+MG+01+MEM+M+2022_HJE+JBT+JBKP.pdf` retrieved `2026-12-25T14:28:55Z`, sha256 `2848fd533425394ff28bab9cef89ac6e37fb5ee3318a14a304cb18e5685cf87a`
- `sources/pet-kepmen/kepmen37-2022-abstract.pdf`: `https://jdih.esdm.go.id/dokumen/download?id=Abstrak+Kepmen+ESDM+No.+37.K-HK.02-MEM.M-2022.pdf` retrieved `2026-12-25T14:29:13Z`, sha256 `ed90648e68ced4356fe9c55b62d9ea3ae540c9c55304ce4eda148d3ef233e63f`
- `sources/pet-migas/migas-20150724-pertalite-launch.html`: `https://www.migas.esdm.go.id/post/pemerintah-apresiasi-peluncuran-pertalite` retrieved `2026-12-25T14:11:52Z`, sha256 `4d952564c83cc04573230c9150cdc14781e66e92ea72b40d0a94f3959d4df782`
- `sources/pet-migas/migas-20151008-package3.html`: `https://migas.esdm.go.id/post/paket-kebijakan-iii--solar-turun-rp-200-liter,-premium-tetap` retrieved `2026-12-25T14:53:28Z`, sha256 `ae2ed2a8be7bce42d0717be1c2fff1d1fbdd4542e682ef1f9adf1ef327a38365`
- `sources/pet-migas/migas-20220905-kepmen218.html`: `https://migas.esdm.go.id/post/kepmen-esdm-tentang-harga-jual-eceran-bbm-jenis-tertentu-dan-khusus-penugasan` retrieved `2026-12-25T14:28:42Z`, sha256 `494fed28d90d2df23523046d16bb5cb9055bf9ee654f325124504023d0378a72`
- `sources/pet-news/aktual-20160330.html`: `https://aktual.com/pemerintah-resmi-turunkan-harga-premium-dan-solar-rp500-per-liter` retrieved `2026-12-25T14:36:26Z`, sha256 `ec0f78aaea1b8d470124bde7a75ab8c740624c70debeb82ba982f21b704eb23b`
- `sources/pet-news/cnnindonesia-20161216.html`: `https://www.cnnindonesia.com/ekonomi/20161216082109-85-179997/harga-pertamax-pertalite-dan-dexlite-naik-rp150-per-liter` retrieved `2026-12-25T14:35:28Z`, sha256 `9d61cfb30518851711b15db3b3c72b37e24f5fb1bd8533f0ec51000bc8a1cec5`
- `sources/pet-news/detik-20150119.html`: `https://finance.detik.com/energi/d-2807129/premium-di-jawa-madura-bali-lebih-mahal-ini-kata-menteri-esdm` retrieved `2026-12-25T14:35:04Z`, sha256 `c3ee4c16c0153c9b61fa94b458da59451b7cf8d38bf68332ab085d70a1ea8f45`
- `sources/pet-news/detik-20190211.html`: `https://finance.detik.com/energi/d-4422267/lumayan-harga-bbm-premium-di-jawa-turun-rp-100-liter` retrieved `2026-12-25T14:35:46Z`, sha256 `bd07f5d99598956b4330709d5b6d05ac4798d3e0dc15dd67e0ea2859582335ba`
- `sources/pet-news/kontan-20150904.html`: `https://industri.kontan.co.id/news/harga-pertalite-turun-jadi-rp-8300-per-liter` retrieved `2026-12-25T14:35:18Z`, sha256 `dd9d65caae4acab3d93aa61a5498fd064223d52cac0e4609273c53043ddabeea`
- `sources/pet-news/liputan6-20150301.html`: `https://www.liputan6.com/bisnis/read/2183628/harga-premium-di-jawa-madura-dan-bali-jadi-rp-6900-per-liter` retrieved `2026-12-25T14:36:01Z`, sha256 `307c788f88ad158083b507b1411bbb9113b0203707d4a1cedbb5f78400c9bf74`
- `sources/pet-news/liputan6-20150328.html`: `https://www.liputan6.com/bisnis/read/2198469/harga-premium-jawa-madura-dan-bali-naik-jadi-rp-7400liter` retrieved `2026-12-25T14:53:51Z`, sha256 `5228cbaf07136deefd8f0085bb0ff65eae8e89c21370146a42a53bb10ebc865b`
- `sources/pet-news/liputan6-20160301.html`: `https://www.liputan6.com/bisnis/read/2448816/harga-bbm-hingga-tarif-listrik-kompak-turun` retrieved `2026-12-25T14:52:52Z`, sha256 `64e62fe74ee1815470196aa684bdf919b66be77e12b5ce80f08d308cfdbbd56c`
- `sources/pet-news/merdeka-20160515.html`: `https://www.merdeka.com/uang/read/7025710/bos-pertamina-penurunan-harga-pertamax-sesuai-kebijakan-perusahaan` retrieved `2026-12-25T14:52:54Z`, sha256 `6ac1e6bd96cbeb7dfb0f0b4d016a3b2d507391d4932fc139d6f66930e9839957`
- `sources/pet-pertamina/bbk-20160515.html`: `https://web.archive.org/web/20240523090231id_/https://www.pertamina.com/id/news-room/announcement/daftar-harga-bbk-tmt-15-mei-2016` retrieved `2026-12-25T14:15:23Z`, sha256 `feccae219ba7ba3a4dfe23181e4a2f3448c21c0d606e12e53da98566a9515c4c`
- `sources/pet-pertamina/bbk-20170105.html`: `https://web.archive.org/web/20180108201211id_/http://www.pertamina.com:80/id/news-room/announcement/daftar-harga-bbk-tmt-05-januari-2017` retrieved `2026-12-25T14:15:30Z`, sha256 `8874f95da728ea6fc39fac5fa3b9751a5cf980650fc5a347e48f711030c252c5`
- `sources/pet-pertamina/bbk-20170321.html`: `https://web.archive.org/web/20180110002957id_/http://www.pertamina.com:80/id/news-room/announcement/daftar-harga-bbk-tmt-21-maret-2017` retrieved `2026-12-25T14:15:33Z`, sha256 `31c531e49e48fb6e737c90cb3e1ec27129ed8329b82163ecf32f4a8f1752ec9e`
- `sources/pet-pertamina/bbk-20170422.html`: `https://web.archive.org/web/20180108200807id_/http://www.pertamina.com:80/id/news-room/announcement/daftar-harga-bbk-tmt-22-april-2017` retrieved `2026-12-25T14:15:35Z`, sha256 `a025d39ce48f32cd218f650a2e63b08c88f51f6ac5b839e287350ecd8857659f`
- `sources/pet-pertamina/bbk-20170429.html`: `https://web.archive.org/web/20180104173920id_/http://www.pertamina.com:80/id/news-room/announcement/daftar-harga-bbk-tmt-29-april-2017` retrieved `2026-12-25T14:15:38Z`, sha256 `52e1ad0c58bfb478d57f0d7efb120a6122ebd54f1531b0362e03962b39f90ef3`
- `sources/pet-pertamina/bbk-20180113.html`: `https://web.archive.org/web/20180115082102id_/http://www.pertamina.com:80/id/news-room/announcement/daftar-harga-bbk-tmt-13-januari-2018` retrieved `2026-12-25T14:17:48Z`, sha256 `f7f0946ee6db2394ad729c51b49ef538227eb1625544ec45cf1e11eceaf517f8`
- `sources/pet-pertamina/bbk-20180120.html`: `https://web.archive.org/web/20180122014239id_/http://www.pertamina.com:80/id/news-room/announcement/daftar-harga-bbk-tmt-20-januari-2018` retrieved `2026-12-25T14:22:17Z`, sha256 `3351ac138ce115d4df180ded8fc32f07f57acfbf7d160e41fab267132dda7acc`
- `sources/pet-pertamina/bbk-20180224.html`: `https://web.archive.org/web/20180226130423id_/http://www.pertamina.com:80/id/news-room/announcement/daftar-harga-bbk-tmt-24-februari-2018` retrieved `2026-12-25T14:22:30Z`, sha256 `471dbfb361a83f9df4d8644020049f8402716338908705277782ce4b6ae128a4`
- `sources/pet-pertamina/bbk-20180324.html`: `https://web.archive.org/web/20180326195210id_/http://www.pertamina.com:80/id/news-room/announcement/daftar-harga-bbk-tmt-24-maret2018` retrieved `2026-12-25T14:22:46Z`, sha256 `cf0b54182aaee3af365e708b7521f348650d23363727c5072b5ca62df230dc1d`
- `sources/pet-pertamina/bbk-20181010.html`: `https://web.archive.org/web/20181225223233id_/https://www.pertamina.com/id/news-room/announcement/daftar-harga-bbk-tmt-10-oktober-2018` retrieved `2026-12-25T14:19:11Z`, sha256 `569d71ae505ebe19729cff3457b2f3c6d033c4c52df4a789bc5c147cbdcf91da`
- `sources/pet-pertamina/bbk-20190105.html`: `https://web.archive.org/web/20190308012353id_/https://www.pertamina.com/id/news-room/announcement/daftar-harga-bbk-tmt-5-januari-2019` retrieved `2026-12-25T14:19:24Z`, sha256 `8d806717fbca71e038169824f6cea73e4a106e842860dd04e53805670669c2bc`
- `sources/pet-pertamina/bbk-20210918.html`: `https://web.archive.org/web/20210919224701id_/https://www.pertamina.com/id/news-room/announcement/daftar-harga-bbk-tmt-18-september-2021-Zona-all` retrieved `2026-12-25T14:20:08Z`, sha256 `595e40bd99d924e9110b43d682ea243653b6a0574aaa9d9244cf7308918e808f`
- `sources/pet-pertamina/bbk-20220401.html`: `https://web.archive.org/web/20220331232235id_/https://www.pertamina.com/id/news-room/announcement/daftar-harga-bbk-tmt-01-april-2022-Zona-3` retrieved `2026-12-25T14:20:40Z`, sha256 `83024e40cde560e140b979b24f951ffebf67e95b28883088348043423a5eefdb`
- `sources/pet-pertamina/bbk-20220903.html`: `https://web.archive.org/web/20220903105108id_/https://www.pertamina.com/id/news-room/announcement/daftar-harga-bbk-tmt-3-september-2022` retrieved `2026-12-25T14:21:23Z`, sha256 `5cb72609d7abf1e7aad9350215b8a328d855320a8a5a05f00ad81e669a408fee`
- `sources/pet-setkab/setkab-20160104.html`: `https://web.archive.org/web/20160106222854id_/http://setkab.go.id/inilah-harga-bbm-yang-berlaku-mulai-selasa-besok-pukul-00-00-wib/` retrieved `2026-12-25T14:30:48Z`, sha256 `d9e60b7cd7357aa36751466d14c2cbd0da41ceedca4fa58ca6a26c96b27a9930`
- `sources/pet-setkab/setkab-20160315.html`: `https://web.archive.org/web/20160317232032id_/http://setkab.go.id:80/per-hari-ini-harga-pertamax-pertalite-dan-pertamax-plus-turun-rp-200/` retrieved `2026-12-25T14:52:50Z`, sha256 `7696de70e0975ae12386b1075dd29df7903ac31564b7640787d757f64822eec4`
- `sources/pet-setkab/setkab-20160330.html`: `https://web.archive.org/web/20160402100216id_/http://setkab.go.id:80/mulai-hari-ini-harga-pertamax-pertamax-plus-pertamina-dex-dan-pertalite-turun-rp-200liter/` retrieved `2026-12-25T15:04:50Z`, sha256 `6e998a027613dbd4f6ab290b6ce2ff932abf8ce480ce30c8e0efcd3cbd1e6ad1`
- `sources/pet-setkab/setkab-20170106.html`: `https://web.archive.org/web/20170108171632id_/http://setkab.go.id/baru-akan-dikaji-maret-pemerintah-pastikan-harga-premium-solar-dan-minyak-tanah-tidak-naik/` retrieved `2026-12-25T14:30:55Z`, sha256 `cbdf9f1def2db5e9197ae37ced949f00fd6a448c6a52dd289ff87e62a78f4c3d`
- `sources/pet-terms/jdih-kemenkeu-terms.html`: `https://jdih.kemenkeu.go.id/prasyarat` retrieved `2026-12-25T14:59:39Z`, sha256 `1f2b5931003a2344c57f1b5c0e5bf21980719b59f89761f4524a590ccb332357`
- `sources/pet-terms/uu28-2014.pdf`: `https://jdih.kemenkeu.go.id/api/download/fulltext/2014/28TAHUN2014UU.pdf` retrieved `2026-12-25T14:38:21Z`, sha256 `b66ed22e73de2437ed0770b1a0d7927b7c17edb1bf31ecdcb05a65b0b4f9c03e`
- `sources/scen-owrite/owrite-20261217.html` (the identical copy in `sources/pet-news/` is no longer referenced): `https://www.owrite.id/ekbis/2026/12/17/demi-menahan-inflasi-harga-pertalite-diusulkan-naik-bertahap-pada-2027/`, sha256 `a5328f7aaebdc3275465061a9d3842b7bdc991758a82b9617508a285503a84fe`
- `sources/en-heesi-2025/heesi-2025.pdf`: `https://esdm.go.id/assets/media/content/content-handbook-of-energy-and-economic-statistics-of-indonesia-2025.pdf` stored by the energy group, sha256 `7e4a75eb00b99208f3004b8b934b6cb304241699f6ffe97526f938c1738fdec2`
- `sources/pet-pertamina-checks/bbk-20160301.html`: `https://web.archive.org/web/20240523093923id_/https://www.pertamina.com/id/news-room/announcement/daftar-harga-bbk-tmt-01-maret-2016` retrieved `2026-12-25T22:44:00Z`, sha256 `d3c75cf3078dd0e41e111fda6de6a33a53a3f341eef3a1bbe9b1c10e78ea9855`
- `sources/pet-pertamina-checks/bbk-20170801.html`: `https://web.archive.org/web/20180104173323id_/http://www.pertamina.com:80/id/news-room/announcement/daftar-harga-bbk-tmt-01-agustus-2017` retrieved `2026-12-25T22:44:00Z`, sha256 `978de4c88c4d2eebb64d101a26e67129638b30656fee8b010e090f9a63d85fbf`
- `sources/pet-pertamina-checks/bbk-20171117.html`: `https://web.archive.org/web/20180104173726id_/http://www.pertamina.com:80/id/news-room/announcement/daftar-harga-bbk-tmt-17-november-2017` retrieved `2026-12-25T22:44:00Z`, sha256 `119e10a17382b10dc4c3c7b8c89401ac1aae3136a613554aacf9c0ec0b5a912a`
- `sources/pet-pertamina-checks/bbk-20180701.html`: `https://web.archive.org/web/20180710174744id_/https://www.pertamina.com/id/news-room/announcement/daftar-harga-bbk-tmt-1-juli-2018` retrieved `2026-12-25T22:44:00Z`, sha256 `2fe404ab0075a50cd159be7e891f8f91b18a97a0ff22c9607a6345b208fc7946`
- `sources/pet-pertamina-checks/bbk-20190210.html`: `https://web.archive.org/web/20190819204840id_/https://www.pertamina.com/id/news-room/announcement/daftar-harga-bbk-tmt-10-februari-2019` retrieved `2026-12-25T22:44:00Z`, sha256 `b1aadc30a592d919d6070e917e21e06a6da2bc37e49d357f74f0d7f6d335019c`
- `sources/pet-pertamina-checks/bbk-20200105.html`: `https://web.archive.org/web/20200111173711id_/https://www.pertamina.com/id/news-room/announcement/daftar-harga-bbk-tmt-05-januari-2020` retrieved `2026-12-25T22:44:00Z`, sha256 `ef3b6b9026a93c8d25bf7268379e1b4dc4f5cd5052b25cde536c67d7180e5a4e`
- `sources/pet-pertamina-checks/bbk-20200201.html`: `https://web.archive.org/web/20200316080100id_/https://www.pertamina.com/id/news-room/announcement/daftar-harga-bbk-tmt-01-februari-2020` retrieved `2026-12-25T22:44:00Z`, sha256 `1d985052eb8f1ac531e234bbebf7250f7543b41359a1a5e21ce51ac60153c618`
- `sources/pet-pertamina-checks/bbk-20210101.html`: `https://web.archive.org/web/20210124130851id_/https://www.pertamina.com/id/news-room/announcement/Daftar-Harga-BBK-Tmt-01-Januari-2021` retrieved `2026-12-25T22:44:00Z`, sha256 `787345f81271d162d07544ae9792bb0ebb6bbc60e7ba682b19d5e9283e1aa82a`
- `sources/pet-pertamina-checks/bbk-20210401.html`: `https://web.archive.org/web/20210918160529id_/https://pertamina.com/id/news-room/announcement/daftar-harga-bbk-tmt-01-april-2021` retrieved `2026-12-25T22:44:00Z`, sha256 `ea576a949298dce6672aa7bbdee1821ee9e0a5a48e649243f1e06c512e8d1aa4`
- `sources/pet-kemenkeu-2025/kemenkeu-apbnkita-202503.pdf`: `https://media.kemenkeu.go.id/getmedia/b6026682-cd60-48f9-9183-f03d51df9479/Publikasi-Web-Konpers-APBN-Kita-(Maret-2025).pdf?ext=.pdf` retrieved `2026-12-25T22:48:33Z`, sha256 `52ac47f412b1aced54af9251fc16569e2c9ef242ac3c0a4209003d21a382e194`

## 14. Canonical copies and items not available

- ESDM releases of 3 September 2022 and 1 April 2016, ESDM release of 18 December 2026, and the November 2026 APBN KiTa deck: the `sources/pet-esdm/` and `sources/pet-kemenkeu/` copies are the ones to pin. The energy group's file names its `sources/en-esdm-tariff/` copy for the 18 December release while the scenarios group names the `pet-esdm` one; `docs/sources.json` does not exist yet and whoever writes it picks one.
- OWRITE of 17 December 2026: `sources/scen-owrite/owrite-20261217.txt`.
- **Day of the Rp7,400 step in 2017: not available.** The Internet Archive index of Pertamina price lists holds none between 5 January and 21 March 2017, and a web search found only reports of the 5 January step.
- **Pertalite from 5 January to 15 March 2016: not available.** The archived lists of 5 February and 1 March 2016 print no Pertalite column. It does not affect the petrol line.
- **A 2023 government page naming Rp10,000: not stored.** `bumn.go.id` answered with a bot challenge and was not retried; `menpan.go.id` did not connect. The year rests on the September 2022 step, the holding assumption above and the HEESI value.
- **Start of the regional tiers: not available.** They are on the 21 March 2017 list; no stored document dates their beginning.
