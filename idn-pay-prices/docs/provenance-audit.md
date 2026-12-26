# Provenance audit: Post 35 (idn-pay-prices)

Every variable and external figure the post leans on, with the defining document, its place and the verbatim quote.
Documents are stored under `sources/` (gitignored), each web page and PDF with a plain-text copy written by
`store_text.py`; the quotes are copied from those text copies, where `check_provenance.py` finds each exactly once
under the gate's own rule (PDF page = 1 plus the form feeds before the quote). Quotes from data files name the field
or cell. A data file's label is not a definition: each variable below is defined by its publisher's own description.
Each entry's last line says what the post may and may not say on the strength of the quote. This file is written by
`assemble_docs.py` from `docs/prov/<group>.md`; edit the fragments, not this file.

## Part 1. Pay: ILOSTAT mean and median monthly earnings of employees

Stored 2026-12-25. File hashes and URLs of the data files are in `pay-files.json`.

### 1. What the earnings series are: ILOSTAT indicator descriptions

The indicator table was downloaded whole (`sources/ilo-indicators/toc_indicator_en.csv`); each `toc-row-*.csv` beside it is its header plus one unchanged row, cut because the mean and median rows share the same wording. Field: `description.label`.

- **mean, what earnings are** (`sources/ilo-indicators/toc-row-EAR_EMTA_SEX_NB_A.csv`, field description.label):
  "The earnings of employees relate to the gross remuneration in cash and in kind paid to employees, as a rule at regular intervals, for time worked or work done together with remuneration for time not worked"
  Use: May say: ILOSTAT defines earnings of employees as pay in cash and in kind for time worked and paid time off. May not say: that the Indonesian figures are gross; the stored survey records for 2004 to 2016 define net pay, and none is stored for 2017 to 2024 (section 3).
- **mean, what is excluded** (`sources/ilo-indicators/toc-row-EAR_EMTA_SEX_NB_A.csv`, field description.label):
  "Earnings exclude employers' contributions in respect of their employees paid to social security and pension schemes and also the benefits received by employees under these schemes. Earnings also exclude severance and termination pay."
  Use: May say: Employers' social security and pension contributions, scheme benefits and severance pay are not in the figure. May not say: that employee contributions or income tax are excluded on the strength of this sentence.
- **mean, national difference** (`sources/ilo-indicators/toc-row-EAR_EMTA_SEX_NB_A.csv`, field description.label):
  "statistics presented on ILOSTAT are based on standard international definitions wherever feasible and may differ from official national figures."
  Use: May say: These are ILOSTAT figures and may differ from the official Indonesian ones. May not say: that they equal the figures published by Statistics Indonesia.
- **median, definition** (`sources/ilo-indicators/toc-row-EAR_EMTM_SEX_NB_A.csv`, field description.label):
  "The median is the middle value, with half of employees earning less and half earning more."
  Use: May say: The median is the middle earner among employees. May not say: that it describes the middle household or the middle class.
- **median, same earnings concept** (`sources/ilo-indicators/toc-row-EAR_EMTM_SEX_NB_A.csv`, field description.label):
  "The earnings of employees relate to the gross remuneration in cash and in kind paid to employees"
  Use: May say: The median uses the same earnings concept as the mean. May not say: that the two are computed the same way; the median method is not documented in any stored file.
- **mean, series label** (`sources/ilo-indicators/toc-row-EAR_EMTA_SEX_NB_A.csv`, field indicator.label):
  "Average monthly earnings of employees by sex (local currency)"
  Use: May say: The annual mean series is average monthly earnings of employees in local currency. May not say: that it is an annual, hourly or household figure.
- **median, series label** (`sources/ilo-indicators/toc-row-EAR_EMTM_SEX_NB_A.csv`, field indicator.label):
  "Median monthly earnings of employees by sex (local currency)"
  Use: May say: The annual median series is median monthly earnings of employees in local currency. May not say: that it is an annual, hourly or household figure.
- **source of the series** (`data/ilostat_EAR_EMTA_SEX_NB_Q_IDN.csv`, row 2024Q3, sex total, fields source and source.label):
  "IDN,Indonesia,BA:510,LFS - National Labour Force Survey,EAR_EMTA_SEX_NB,Average monthly earnings of employees by sex (local currency),SEX_T,Total,2024Q3,2961407.652"
  Use: May say: ILOSTAT source BA:510, the only source code in the stored mean and median files, is the national labour force survey. May not say: that ILOSTAT itself prints the name Sakernas; the next row supplies that name.
- **the survey is Sakernas** (`sources/ilo-sakernas-ihsn/ihsn-8557-fields.txt`, study_desc.title_statement.idno and title):
  "IDN_2015_SAKERNAS-AUG_v01-ID_M [study_desc.title_statement.title] National Labor Force Survey 2015"
  Use: May say: The IHSN catalog files the Indonesian National Labor Force Survey under the name SAKERNAS. May not say: that this record is the ILO file, or that the ILO names it; the link rests on the survey name (ILOSTAT: National Labour Force Survey) and the country.
- **currency note** (`data/ilostat_note_indicator_en.csv`, row T30:122):
  "T30:122,Currency: IDN - Indonesian rupiah (IDR)"
  Use: May say: Values are Indonesian rupiah. Every row of both annual files carries this note. May not say: that the values are deflated. No stored ILOSTAT field says "nominal"; nominal is an inference from the absence of any price base and from the survey question (pay received in the past month), and the post must deflate.
- **who computed the figures** (`data/ilostat_note_source_en.csv`, row R1:3513 (on every row of both annual files)):
  "R1:3513,Repository: ILO-STATISTICS - Micro data processing"
  Use: May say: The ILO computed these figures from survey microdata. May not say: that they are tables published by Statistics Indonesia.
- **ILO figures against national ones** (`sources/ilo-microdata-guide/ilo-microdata-quick-guide.txt`, ILOSTAT Microdata Processing Quick Guide):
  "Estimates produced and disseminated by the ILO may differ from those derived and published at the national level."
  Use: May say: ILO estimates may differ from national publications. May not say: by how much they differ for Indonesia; no national figure is stored.

### 2. Who counts as an employee, and their share of employment

Computed from `data/ilostat_EMP_TEMP_SEX_STE_NB_A_IDN.csv`, year 2024, sex total: aggregate employees divided by aggregate total employment = 47.0% (67281.579 of 143257.26 thousand). The classification in that file has employees, employers, own-account workers and contributing family workers, with no separate casual-worker line. For 2024, employees (67281.579), employers (4835.704), own-account workers (51474.363) and contributing family workers (19665.614) add to 143257.260 thousand against a total of 143257.26 (computed), so the survey's casual workers must sit inside one of these categories. Which one, and which Sakernas status codes the ILO maps to employees, is not documented in any stored file (the survey's own employee definition below excludes casual workers). Design decision 7 says the pay lines cover employees only, "not the self-employed or informal workers": the stored files support leaving out the self-employed, not leaving out informal or casual workers.

- **ILOSTAT definition of employees** (`sources/ilo-indicators/toc-row-EES_TEES_SEX_AGE_NB_A.csv`, field description.label of the employees indicator):
  "Employees are all those workers who hold paid employment jobs, which are those where the incumbents hold employment contracts which give them a basic remuneration not directly dependent upon the revenue of the unit for which they work."
  Use: May say: Employees are people in paid employment jobs; the self-employed are not in the pay series. May not say: that every employee has a written or formal contract, or that all informal workers are outside the series.
- **survey definition of employee, 2015** (`sources/ilo-sakernas-ihsn/ihsn-8557-fields.txt`, variables[30].var_txt, Sakernas August 2015):
  "Buruh/karyawan/pegawai adalah seseorang yang bekerja pada orang lain atau instansi/kantor/perusahaan secara tetap dengan menerima upah/gaji baik berupa uang maupun barang. Buruh yang tidak mempunyai majikan tetap tidak digolongkan sebagai buruh/karyawan/pegawai, tetapi sebagai pekerja bebas."
  Use: May say: In the survey an employee works regularly for someone else for a wage; a worker without a fixed employer is classed as a casual worker. May not say: that the ILO series leaves casual workers out; the ILO mapping is not documented.
- **employees, 2024** (`data/ilostat_EMP_TEMP_SEX_STE_NB_A_IDN.csv`, row STE_AGGREGATE_EES, 2024, sex total):
  "Status in employment (Aggregate): Employees,2024,67281.579"
  Use: May say: Employees were about 47% of the employed in 2024 (computed with the next row). May not say: that this share equals the share of the survey category buruh/karyawan/pegawai, or that casual or informal workers are left out of the ILO employee count.
- **employers, 2024** (`data/ilostat_EMP_TEMP_SEX_STE_NB_A_IDN.csv`, row STE_ICSE93_2, 2024, sex total):
  "Status in employment (ICSE-93): 2. Employers,2024,4835.704"
  Use: May say: Employers are a separate category from employees. May not say: anything about their pay.
- **own-account workers, 2024** (`data/ilostat_EMP_TEMP_SEX_STE_NB_A_IDN.csv`, row STE_ICSE93_3, 2024, sex total):
  "Status in employment (ICSE-93): 3. Own-account workers,2024,51474.363"
  Use: May say: Own-account workers are a separate category from employees. May not say: that no casual worker is counted here; the mapping is not documented.
- **contributing family workers, 2024** (`data/ilostat_EMP_TEMP_SEX_STE_NB_A_IDN.csv`, row STE_ICSE93_5, 2024, sex total):
  "Status in employment (ICSE-93): 5. Contributing family workers,2024,19665.614"
  Use: May say: Contributing family workers are a separate category from employees. May not say: that no casual worker is counted here.
- **total employment, 2024** (`data/ilostat_EMP_TEMP_SEX_STE_NB_A_IDN.csv`, row STE_AGGREGATE_TOTAL, 2024, sex total):
  "Status in employment (Aggregate): Total,2024,143257.26"
  Use: May say: Total employment in the same file and year. May not say: that this is the labour force; it excludes the unemployed.

### 3. Net pay, main job: the Sakernas earnings question

Survey records are IHSN catalog metadata exports (`sources/ilo-sakernas-ihsn/metadata_<id>.json`); each `ihsn-<id>-fields.txt` copies named fields from the export unchanged, path in square brackets. Stored records document net pay for August 2004; February and November 2005; February and August 2006; August 2007; February and August 2008, 2009, 2010 and 2011; February 2012; February and August 2013; August 2014; February and August 2015; and February and August 2016. So every year from 2004 to 2016 has at least one round. No record for 2017 to 2024 is stored, and an IHSN catalog search for those years found none (section 8). The post May not say that the stored questionnaires show net pay for 2017 to 2024, or for every round from 2004 to 2016. The February 2010 record gives August 2010 field dates, so its own metadata is inconsistent.

- **net pay, August 2004** (`sources/ilo-sakernas-ihsn/ihsn-4834-fields.txt`, variables[35].var_txt):
  "[variables[35].var_txt] Net Wage Salary: is a net wage/salary normally collected for a period of one month from a company/enterprise, employer. This net wage/salary is after deduction of compulsory contribution, income tax, etc. by company/enterprise/employer."
  Use: May say: The August 2004 record defines the wage item as net of compulsory contributions and income tax. May not say: anything about rounds or years without a stored record.
- **net pay, February 2005** (`sources/ilo-sakernas-ihsn/ihsn-4791-fields.txt`, variables[34].var_txt):
  "[variables[34].var_txt] Net Wage Salary: is a net wage/salary normally collected for a period of one month from a company/enterprise, employer. This net wage/salary is after deduction of compulsory contribution, income tax, etc. by company/enterprise/employer."
  Use: May say: The February 2005 record defines the wage item as net of compulsory contributions and income tax. May not say: anything about rounds or years without a stored record.
- **net pay, November 2005** (`sources/ilo-sakernas-ihsn/ihsn-4832-fields.txt`, variables[40].var_txt):
  "[variables[40].var_txt] Net Wage Salary: is a net wage/salary normally collected for a period of one month from a company/enterprise, employer. This net wage/salary is after deduction of compulsory contribution, income tax, etc. by company/enterprise/employer."
  Use: May say: The November 2005 record defines the wage item as net of compulsory contributions and income tax. May not say: anything about rounds or years without a stored record.
- **net pay, February 2006** (`sources/ilo-sakernas-ihsn/ihsn-4829-fields.txt`, variables[35].var_txt):
  "[variables[35].var_txt] Net Wage Salary: is a net wage/salary normally collected for a period of one month from a company/enterprise, employer. This net wage/salary is after deduction of compulsory contribution, income tax, etc. by company/enterprise/employer."
  Use: May say: The February 2006 record defines the wage item as net of compulsory contributions and income tax. May not say: anything about rounds or years without a stored record.
- **net pay, August 2006** (`sources/ilo-sakernas-ihsn/ihsn-4831-fields.txt`, variables[35].var_txt):
  "[variables[35].var_txt] Net Wage Salary: is a net wage/salary normally collected for a period of one month from a company/enterprise, employer. This net wage/salary is after deduction of compulsory contribution, income tax, etc. by company/enterprise/employer."
  Use: May say: The August 2006 record defines the wage item as net of compulsory contributions and income tax. May not say: anything about rounds or years without a stored record.
- **net pay, August 2007** (`sources/ilo-sakernas-ihsn/ihsn-4824-fields.txt`, variables[39].var_txt):
  "[variables[39].var_txt] Net Wage Salary: is a net wage/salary normally collected for a period of one month from a company/enterprise, employer. This net wage/salary is after deduction of compulsory contribution, income tax, etc. by company/enterprise/employer."
  Use: May say: The August 2007 record defines the wage item as net of compulsory contributions and income tax. May not say: anything about rounds or years without a stored record.
- **net pay, February 2008** (`sources/ilo-sakernas-ihsn/ihsn-4822-fields.txt`, variables[49].var_txt):
  "[variables[49].var_txt] Net Wage Salary: is a net wage/salary normally collected for a period of one month from a company/enterprise, employer. This net wage/salary is after deduction of compulsory contribution, income tax, etc. by company/enterprise/employer."
  Use: May say: The February 2008 record defines the wage item as net of compulsory contributions and income tax. May not say: anything about rounds or years without a stored record.
- **net pay, August 2008** (`sources/ilo-sakernas-ihsn/ihsn-4820-fields.txt`, variables[43].var_txt):
  "[variables[43].var_txt] Net Wage Salary: is a net wage/salary normally collected for a period of one month from a company/enterprise, employer. This net wage/salary is after deduction of compulsory contribution, income tax, etc. by company/enterprise/employer."
  Use: May say: The August 2008 record defines the wage item as net of compulsory contributions and income tax. May not say: anything about rounds or years without a stored record.
- **net pay, February 2009** (`sources/ilo-sakernas-ihsn/ihsn-4818-fields.txt`, variables[39].var_txt):
  "[variables[39].var_txt] Net Wage Salary: is a net wage/salary normally collected for a period of one month from a company/enterprise, employer. This net wage/salary is after deduction of compulsory contribution, income tax, etc. by company/enterprise/employer."
  Use: May say: The February 2009 record defines the wage item as net of compulsory contributions and income tax. May not say: anything about rounds or years without a stored record.
- **net pay, August 2009** (`sources/ilo-sakernas-ihsn/ihsn-4816-fields.txt`, variables[38].var_txt):
  "[variables[38].var_txt] Net Wage Salary: is a net wage/salary normally collected for a period of one month from a company/enterprise, employer. This net wage/salary is after deduction of compulsory contribution, income tax, etc. by company/enterprise/employer."
  Use: May say: The August 2009 record defines the wage item as net of compulsory contributions and income tax. May not say: anything about rounds or years without a stored record.
- **net pay, February 2010** (`sources/ilo-sakernas-ihsn/ihsn-4814-fields.txt`, variables[34].var_txt):
  "[variables[34].var_txt] Net Wage Salary: is a net wage/salary normally collected for a period of one month from a company/enterprise, employer. This net wage/salary is after deduction of compulsory contribution, income tax, etc. by company/enterprise/employer."
  Use: May say: The February 2010 record defines the wage item as net of compulsory contributions and income tax. May not say: anything about rounds or years without a stored record.
- **net pay, August 2010** (`sources/ilo-sakernas-ihsn/ihsn-4812-fields.txt`, variables[33].var_txt):
  "[variables[33].var_txt] Net Wage Salary: is a net wage/salary normally collected for a period of one month from a company/enterprise, employer. This net wage/salary is after deduction of compulsory contribution, income tax, etc. by company/enterprise/employer."
  Use: May say: The August 2010 record defines the wage item as net of compulsory contributions and income tax. May not say: anything about rounds or years without a stored record.
- **net pay, February 2011** (`sources/ilo-sakernas-ihsn/ihsn-4810-fields.txt`, variables[26].var_txt):
  "[variables[26].var_txt] Net Wage Salary: is a net wage/salary normally collected for a period of one month from a company/enterprise, employer. This net wage/salary is after deduction of compulsory contribution, income tax, etc. by company/enterprise/employer."
  Use: May say: The February 2011 record defines the wage item as net of compulsory contributions and income tax. May not say: anything about rounds or years without a stored record.
- **net pay, August 2011** (`sources/ilo-sakernas-ihsn/ihsn-4808-fields.txt`, variables[27].var_txt):
  "[variables[27].var_txt] Net Wage Salary: is a net wage/salary normally collected for a period of one month from a company/enterprise, employer. This net wage/salary is after deduction of compulsory contribution, income tax, etc. by company/enterprise/employer."
  Use: May say: The August 2011 record defines the wage item as net of compulsory contributions and income tax. May not say: anything about rounds or years without a stored record.
- **net pay, February 2012** (`sources/ilo-sakernas-ihsn/ihsn-4807-fields.txt`, variables[27].var_txt):
  "[variables[27].var_txt] Net Wage Salary: is a net wage/salary normally collected for a period of one month from a company/enterprise, employer. This net wage/salary is after deduction of compulsory contribution, income tax, etc. by company/enterprise/employer."
  Use: May say: The February 2012 record defines the wage item as net of compulsory contributions and income tax. May not say: anything about rounds or years without a stored record.
- **net pay, February 2013** (`sources/ilo-sakernas-ihsn/ihsn-8716-fields.txt`, variables[39].var_txt):
  "[variables[39].var_txt] Upah/gaji bersih selama sebulan adalah imbalan yang diterima selama sebulan yang lalu oleh buruh/karyawan/pegawai, baik berupa uang ataupun barang yang dibayarkan oleh perusahaan/kantor/majikan setelah dikurangi dengan iuran wajib (askes, taspen, taperum, astek, pajak penghasilan dan lain sebagainya)"
  Use: May say: The February 2013 record defines the wage item as pay after compulsory contributions and income tax, in money or goods. May not say: anything about rounds or years without a stored record.
- **net pay, August 2013** (`sources/ilo-sakernas-ihsn/ihsn-8675-fields.txt`, variables[38].var_txt):
  "[variables[38].var_txt] Upah/gaji bersih selama sebulan adalah imbalan yang diterima selama sebulan yang lalu oleh buruh/karyawan/pegawai, baik berupa uang ataupun barang yang dibayarkan oleh perusahaan/kantor/majikan setelah dikurangi dengan iuran wajib (askes, taspen, taperum, astek, pajak penghasilan dan lain sebagainya)"
  Use: May say: The August 2013 record defines the wage item as pay after compulsory contributions and income tax, in money or goods. May not say: anything about rounds or years without a stored record.
- **net pay, August 2014** (`sources/ilo-sakernas-ihsn/ihsn-6769-fields.txt`, variables[31].labl):
  "[variables[31].labl] Uang - Upah/Gaji/Pendapatan Bersih sebulan lalu dari Pekerjaan Utama"
  Use: May say: The August 2014 record labels the wage item as net wage (bersih) of the past month from the main job. May not say: the full definition for this round; this record stores the label only.
- **net pay, February 2015** (`sources/ilo-sakernas-ihsn/ihsn-6770-fields.txt`, variables[29].labl):
  "[variables[29].labl] Uang - Upah/Gaji/Pendapatan Bersih sebulan lalu dari Pekerjaan Utama"
  Use: May say: The February 2015 record labels the wage item as net wage (bersih) of the past month from the main job. May not say: the full definition for this round; this record stores the label only.
- **question, August 2015: main job** (`sources/ilo-sakernas-ihsn/ihsn-8557-fields.txt`, variables[31].var_qstn_qstnlit):
  "Berapakah upah/gaji/pendapatan bersih yang diterima (NAMA) selama sebulan yang lalu dari pekerjaan utama berupa uang?"
  Use: May say: The question asks for net wage received in the past month from the main job (the goods part is asked separately). May not say: that second jobs are counted, or that the wording is the same in every year.
- **definition of net wage, August 2015** (`sources/ilo-sakernas-ihsn/ihsn-8557-fields.txt`, variables[31].var_txt):
  "Upah/gaji bersih selama sebulan adalah imbalan yang diterima selama sebulan yang lalu oleh buruh/karyawan/pegawai, baik berupa uang ataupun barang yang dibayarkan oleh perusahaan/kantor/majikan setelah dikurangi dengan iuran wajib (askes, taspen, taperum, astek, pajak penghasilan, dan lain sebagainya)"
  Use: May say: Pay is net of compulsory contributions and income tax, and includes pay in goods. May not say: that it is take-home pay after voluntary deductions or loan repayments.
- **question, February 2016** (`sources/ilo-sakernas-ihsn/ihsn-8550-fields.txt`, variables[84].var_qstn_qstnlit):
  "[variables[84].var_qstn_qstnlit] How much did (NAME) receive wage/salary/net income that (NAME) during a month ago from main job either in money or good ? In cash :Rp..............................."
  Use: May say: The February 2016 question asks for wage, salary or net income of the past month from the main job. May not say: anything about 2017 to 2024, for which no questionnaire record is stored.
- **definition of net wage, August 2016: main job** (`sources/ilo-sakernas-ihsn/ihsn-8224-fields.txt`, variables[82].var_txt):
  "Upah/gaji bersih selama sebulan adalah imbalan yang diterima selama sebulan yang lalu dari pekerjaan utama oleh buruh/karyawan/pegawai"
  Use: May say: The August 2016 definition is of net pay (upah/gaji bersih) for the past month from the main job. May not say: anything about 2017 to 2024, for which no questionnaire record is stored.
- **question wording, August 2004** (`sources/ilo-sakernas-ihsn/ihsn-4834-fields.txt`, variables[35].var_qstn_qstnlit):
  "[variables[35].var_qstn_qstnlit] Total monthly net salary/wage generally received from main job? In cash: Rp..................................................................."
  Use: May say: In August 2004 the question (English catalog text) asks for the net wage generally received. May not say: that the reference period was the past month in this round.
- **question wording, February 2012** (`sources/ilo-sakernas-ihsn/ihsn-4807-fields.txt`, variables[27].var_qstn_qstnlit):
  "[variables[27].var_qstn_qstnlit] How much do (NAME) usually get a salary/wage/income of a main job per month? Cash : Rp. ...................................................................."
  Use: May say: In February 2012 the question (English catalog text) asks what the person usually gets per month. May not say: that the change to past month wording by February 2013 caused the 2013 break flag; the two only coincide.
- **question wording, February 2013** (`sources/ilo-sakernas-ihsn/ihsn-8716-fields.txt`, variables[39].var_qstn_qstnlit):
  "[variables[39].var_qstn_qstnlit] Berapakah upah/gaji/pendapatan bersih yang diterima selama sebulan yang lalu dari pekerjaan utama baik berupa uang maupun barang? Rp...................... (uang)"
  Use: May say: By February 2013 the question asks for net pay received in the past month. May not say: that the earlier English texts translate the Indonesian question exactly.

### 4. Break flags in 2008, 2013 and 2021

Both annual files (sex total, male, female) carry `obs_status` B and note `I11:264` in 2008, 2013 and 2021; the quarterly file carries them in 2008Q1, 2013Q3 and 2021Q3. ILOSTAT gives no cause for any of them in the stored files.

- **flag meaning** (`data/ilostat_obs_status_en.csv`, row B):
  "B,Break in series"
  Use: May say: The flagged years are breaks in series. May not say: what changed.
- **note meaning** (`data/ilostat_note_indicator_en.csv`, row I11:264):
  "I11:264,Break in series: Methodology revised"
  Use: May say: ILOSTAT marks a revised methodology. May not say: which part of the method was revised.
- **mean flag, 2008** (`data/ilostat_EAR_EMTA_SEX_NB_A_IDN.csv`, annual row, sex total, 2008):
  "IDN,BA:510,EAR_EMTA_SEX_NB,SEX_T,2008,1139076.349,B,T30:122_I11:264,R1:3513"
  Use: May say: The mean is flagged in 2008; a change across it crosses a break. May not say: that the mean change into 2008 is a pay change alone.
- **mean flag, 2013** (`data/ilostat_EAR_EMTA_SEX_NB_A_IDN.csv`, annual row, sex total, 2013):
  "IDN,BA:510,EAR_EMTA_SEX_NB,SEX_T,2013,1575305.674,B,T30:122_I11:264,R1:3513"
  Use: May say: The mean is flagged in 2013; a change across it crosses a break. May not say: that the mean change into 2013 is a pay change alone.
- **mean flag, 2021** (`data/ilostat_EAR_EMTA_SEX_NB_A_IDN.csv`, annual row, sex total, 2021):
  "IDN,BA:510,EAR_EMTA_SEX_NB,SEX_T,2021,2511508.115,B,T30:122_I11:264,R1:3513"
  Use: May say: The mean is flagged in 2021; a change across it crosses a break. May not say: that the mean change into 2021 is a pay change alone.
- **median flag, 2008** (`data/ilostat_EAR_EMTM_SEX_NB_A_IDN.csv`, annual row, sex total, 2008):
  "IDN,BA:510,EAR_EMTM_SEX_NB,SEX_T,2008,805976.607,B,T30:122_I11:264,R1:3513"
  Use: May say: The median is flagged in 2008; a change across it crosses a break. May not say: that the median change into 2008 is a pay change alone.
- **median flag, 2013** (`data/ilostat_EAR_EMTM_SEX_NB_A_IDN.csv`, annual row, sex total, 2013):
  "IDN,BA:510,EAR_EMTM_SEX_NB,SEX_T,2013,1098836.524,B,T30:122_I11:264,R1:3513"
  Use: May say: The median is flagged in 2013; a change across it crosses a break. May not say: that the median change into 2013 is a pay change alone.
- **median flag, 2021** (`data/ilostat_EAR_EMTM_SEX_NB_A_IDN.csv`, annual row, sex total, 2021):
  "IDN,BA:510,EAR_EMTM_SEX_NB,SEX_T,2021,2000000,B,T30:122_I11:264,R1:3513"
  Use: May say: The median is flagged in 2021; a change across it crosses a break. May not say: that the median change into 2021 is a pay change alone.
- **quarterly flag, 2008Q1** (`data/ilostat_EAR_EMTA_SEX_NB_Q_IDN.csv`, row 2008Q1, sex total):
  "SEX_T,Total,2008Q1,1122359.187,B,Break in series"
  Use: May say: The quarterly series begins in February 2008 with a break flag against what came before. May not say: that the break falls between the two 2008 rounds.
- **quarterly flag, 2013Q3** (`data/ilostat_EAR_EMTA_SEX_NB_Q_IDN.csv`, row 2013Q3, sex total):
  "SEX_T,Total,2013Q3,1678384.623,B,Break in series"
  Use: May say: The break sits on the August 2013 round. May not say: that the other round of that year is on the new basis.
- **quarterly flag, 2021Q3** (`data/ilostat_EAR_EMTA_SEX_NB_Q_IDN.csv`, row 2021Q3, sex total):
  "SEX_T,Total,2021Q3,2448126.782,B,Break in series"
  Use: May say: The break sits on the August 2021 round. May not say: that the other round of that year is on the new basis.

### 5. The annual value pools the February and August rounds

From 2008 the quarterly file has only Q1 and Q3 periods. Computed from `data/ilostat_EAR_EMTA_SEX_NB_Q_IDN.csv` weighted by employees in `sources/ilo-pooling/EES_TEES_SEX_AGE_NB_Q_IDN.csv`: the annual mean matches the employee-weighted average of the two rounds within 0.038% in every year 2008 to 2024 (2016: annual 2,125,593.661, weighted 2,125,593.662). So the 2013 and 2021 annual values mix a round before the flag (February, weights 0.506 and 0.491) with a round after it (August). Before 2008 no round-level ILOSTAT data exist, so the round behind 2004 to 2007 is undocumented. This is a check on the mean only; ILOSTAT publishes no quarterly median (section 8). The rows below give the field dates of the stored survey records for 2004 to 2007; they do not say which round ILOSTAT used.

- **two rounds a year** (`data/ilostat_note_indicator_en.csv`, row I12:453):
  "I12:453,Frequency: Twice a year: February and August"
  Use: May say: The quarterly figures are February and August rounds. May not say: that pay is measured all year.
- **how annual values are built** (`sources/ilo-microdata-guide/ilo-microdata-quick-guide.txt`, section on processing):
  "perform indicator calculations, and compute annual averages based on monthly and quarterly values."
  Use: May say: The ILO computes annual averages from within-year values. May not say: that this sentence names Indonesia or the weights used; the pooling for Indonesia is shown by the arithmetic above.
- **annual from data points** (`sources/ilo-microdata-guide/ilo-microdata-quick-guide.txt`, section on national differences):
  "In some instances, published annual figures are derived from annual averages of monthly or quarterly data points."
  Use: May say: Annual ILO figures can be averages of rounds. May not say: that a single month is representative of the year.
- **field dates, August 2004** (`sources/ilo-sakernas-ihsn/ihsn-4834-fields.txt`, study_desc.study_info.coll_dates):
  "[study_desc.study_info.coll_dates] [{"start": "2004-08-09", "end": "2004-08-26", "cycle": ""}]"
  Use: May say: A August 2004 round was fielded on these dates. May not say: that ILOSTAT used this round for its annual value.
- **field dates, February 2005** (`sources/ilo-sakernas-ihsn/ihsn-4791-fields.txt`, study_desc.study_info.coll_dates):
  "[study_desc.study_info.coll_dates] [{"start": "2005-02", "end": "2005-03", "cycle": "1"}]"
  Use: May say: A February 2005 round was fielded on these dates. May not say: that ILOSTAT used this round for its annual value.
- **field dates, November 2005** (`sources/ilo-sakernas-ihsn/ihsn-4832-fields.txt`, study_desc.study_info.coll_dates):
  "[study_desc.study_info.coll_dates] [{"start": "2005-11", "end": "2005-11", "cycle": "2"}]"
  Use: May say: A November 2005 round was fielded on these dates. May not say: that ILOSTAT used this round for its annual value.
- **field dates, February 2006** (`sources/ilo-sakernas-ihsn/ihsn-4829-fields.txt`, study_desc.study_info.coll_dates):
  "[study_desc.study_info.coll_dates] [{"start": "2006-02-08", "end": "2006-03-01", "cycle": "1"}]"
  Use: May say: A February 2006 round was fielded on these dates. May not say: that ILOSTAT used this round for its annual value.
- **field dates, August 2006** (`sources/ilo-sakernas-ihsn/ihsn-4831-fields.txt`, study_desc.study_info.coll_dates):
  "[study_desc.study_info.coll_dates] [{"start": "2006-08-08", "end": "2006-08-31", "cycle": "2"}]"
  Use: May say: A August 2006 round was fielded on these dates. May not say: that ILOSTAT used this round for its annual value.
- **field dates, August 2007** (`sources/ilo-sakernas-ihsn/ihsn-4824-fields.txt`, study_desc.study_info.coll_dates):
  "[study_desc.study_info.coll_dates] [{"start": "2007-08-08", "end": "2007-08-31", "cycle": "2"}]"
  Use: May say: A August 2007 round was fielded on these dates. May not say: that ILOSTAT used this round for its annual value.
- **employee weight, February 2016** (`sources/ilo-pooling/EES_TEES_SEX_AGE_NB_Q_IDN.csv`, row 2016Q1, sex total):
  "SEX_T,Total,AGE_YTHADULT_YGE15,"Age (Youth, adults): 15+",2016Q1,58544.216"
  Use: May say: Weight used in the check. May not say: anything about pay.
- **employee weight, August 2016** (`sources/ilo-pooling/EES_TEES_SEX_AGE_NB_Q_IDN.csv`, row 2016Q3, sex total):
  "SEX_T,Total,AGE_YTHADULT_YGE15,"Age (Youth, adults): 15+",2016Q3,58293.189"
  Use: May say: Weight used in the check; employee numbers barely moved across the step. May not say: that a change in who counts as an employee is fully ruled out as a cause.

### 6. The unflagged step in 2016

Computed: annual mean 2015 to 2016 +16.92%, median +31.66%; mean February 2016 to August 2016 +16.1%, February 2016 to February 2017 +23.2%. No ILOSTAT flag. The survey record has 70 variables for August 2015 and 147 for February 2016 (count of entries in `variables`), and the wage item moves from `B5_R13A` to `b5_r26a`. The cause of the step is not established; the redesign and the sample change coincide with it.

- **mean, February 2016 round** (`data/ilostat_EAR_EMTA_SEX_NB_Q_IDN.csv`, row 2016Q1, sex total):
  "SEX_T,Total,2016Q1,1967752.079"
  Use: May say: Mean pay in the February 2016 round. May not say: that the step is real pay growth.
- **mean, August 2016 round** (`data/ilostat_EAR_EMTA_SEX_NB_Q_IDN.csv`, row 2016Q3, sex total):
  "SEX_T,Total,2016Q3,2284114.955"
  Use: May say: Mean pay jumped between the two 2016 rounds. May not say: that pay really rose that much in six months.
- **questionnaire redesign** (`sources/ilo-sakernas-ihsn/ihsn-8550-fields.txt`, study_desc.study_notes, Sakernas February 2016):
  "In the Sakernas 2016 questionnaire, several new variables adopted the standard, size, and classification of labor statistics based on ICLS 19"
  Use: May say: The questionnaire was redesigned in February 2016, the year of the unflagged step. May not say: that the redesign caused the step.
- **old wage item name** (`sources/ilo-sakernas-ihsn/ihsn-8557-fields.txt`, variables[31].name):
  "[variables[31].name] B5_R13A"
  Use: May say: The August 2015 wage item is R13A. May not say: that the move alone changed answers.
- **new wage item name** (`sources/ilo-sakernas-ihsn/ihsn-8550-fields.txt`, variables[84].name):
  "[variables[84].name] b5_r26a"
  Use: May say: The February 2016 wage item is R26A. May not say: that the move alone changed answers.
- **August 2016 sample** (`sources/ilo-sakernas-ihsn/ihsn-8224-fields.txt`, study_desc.study_info.abstract):
  "Jumlah sampel Sakernas pada Agustus 2015 sekitar 200.000 rumah tangga, sedangkan pada Agustus 2016 sekitar 50.000 rumah tangga. Pada Sakernas Agustus 2016 direncanakan kembali untuk jumlah sampel sebanyak 200.000 rumah tangga."
  Use: May say: The record gives about 50,000 households for August 2016 and in the next sentence says 200,000 were planned again for August 2016. May not say: that 50,000 is the August 2016 sample.
- **February 2016 sample** (`sources/ilo-sakernas-ihsn/ihsn-8550-fields.txt`, study_desc.method.data_collection.time_method):
  "The sample size of Sakernas in February 2016 is 5,000 census blocks or 50,000 households to obtain data estimation up to provincial level"
  Use: May say: The February 2016 sample was 50,000 households, so the 50,000 figure may describe February. May not say: that this settles the August 2016 sample.
- **contradiction in the same record** (`sources/ilo-sakernas-ihsn/ihsn-8224-fields.txt`, study_desc.series_statement.series_info):
  "Jumlah sampel yang terpilih sebanyak 200.000 rumah tangga dengan 98,47 persen diantaranya memberikan respon."
  Use: May say: The same record also says 200,000 households were selected, so the sample size is not settled by this record. May not say: a definite August 2016 sample size from the metadata.
- **August 2016 coverage, World Bank paper** (`sources/ilo-sakernas-wb/wb-prwp-10337.txt`, footnote 13):
  "Except for 2016, where the August round is only representative up to the province level."
  Use: May say: The August 2016 round was representative only to province level (World Bank working paper, secondary). May not say: that this explains the step; the higher level persists into 2017.

### 7. No 2025 pay value

Queries with `timefrom=2025` for the mean and the median returned a header and no rows (`sources/ilo-no-2025/`), on 25 December 2026. Both annual files end at 2024 and the quarterly file at 2024Q3.

- **mean, query from 2025** (`sources/ilo-no-2025/EAR_EMTA_SEX_NB_A_IDN_from2025.csv`, whole file (header only)):
  "ref_area,source,indicator,sex,time,obs_value,obs_status,note_indicator,note_source"
  Use: May say: ILOSTAT had no 2025 mean for Indonesia on the retrieval date. May not say: that no 2025 wage figure exists anywhere.
- **median, query from 2025** (`sources/ilo-no-2025/EAR_EMTM_SEX_NB_A_IDN_from2025.csv`, whole file (header only)):
  "ref_area,source,indicator,sex,time,obs_value,obs_status,note_indicator,note_source"
  Use: May say: ILOSTAT had no 2025 median for Indonesia on the retrieval date. May not say: that no 2025 wage figure exists anywhere.
- **latest mean** (`data/ilostat_EAR_EMTA_SEX_NB_A_IDN.csv`, first data row):
  "IDN,BA:510,EAR_EMTA_SEX_NB,SEX_T,2024,2861252.442,,T30:122,R1:3513"
  Use: May say: The mean ends in 2024. May not say: anything about pay in 2025 or 2026.
- **latest median** (`data/ilostat_EAR_EMTM_SEX_NB_A_IDN.csv`, first data row):
  "IDN,BA:510,EAR_EMTM_SEX_NB,SEX_T,2024,2302539.127,,T30:122,R1:3513"
  Use: May say: The median ends in 2024. May not say: anything about pay in 2025 or 2026.

### 7b. Statistics Indonesia's own averages after 2024

- **August 2025** (`sources/pay-bps-news/cnbc-20251105.txt`, CNBC Indonesia, 5 November 2025, relaying Statistics Indonesia):
  "rata-rata upah sebesar Rp 3,33 juta, naik sekitar 1,94% dibandingkan dengan catatan pada Agustus 2024 yang senilai Rp 3,27 juta"
  Use: May say: Statistics Indonesia's average wage from the August survey rose about 1.94 percent in the year to August 2025. May not say: that its level joins the ILO series (the ILO's figure is about a tenth lower), or that the figure is after inflation.
- **August 2026** (`sources/pay-bps-news/cnbc-20261105.txt`, CNBC Indonesia, 5 November 2026, relaying Statistics Indonesia):
  "Rata-rata upah buruh pada periode itu sebesar Rp 3,42 juta, atau naik sekitar 2,7% dibanding catatan dalam Sakernas Agustus 2025 yang sebesar Rp 3,33 juta"
  Use: May say: it rose about 2.7 percent in the year to August 2026. May not say: that Statistics Indonesia's own release was read (its site is not fetched).
- **the survey behind both** (`sources/pay-bps-news/cnbc-20261105.txt`, same report):
  "berdasarkan hasil Survei Angkatan Kerja Nasional (Sakernas) Agustus 2026."
  Use: May say: the averages come from the national labour force survey, the survey behind the ILO series. May not say: that the two use the same definitions.

- **February 2024 level** (`sources/pay-bps-news/republika-20250615.txt`, Republika, 15 June 2025, relaying Statistics Indonesia):
  "Angka itu naik 1,78 persen dibandingkan dengan rata-rata upah buruh pada periode yang sama di tahun sebelumnya yang sebesar Rp 3,04 juta."
  Use: May say: the February survey put average pay at Rp3.04 million in 2024, and 1.78 percent higher a year later. May not say: the August figures without the February ones: the two months give opposite answers against prices.
- **February 2026 level** (`sources/pay-bps-news/cnbc-20260507.txt`, CNBC Indonesia, 7 May 2026, relaying Statistics Indonesia):
  "rata-rata upah buruh/karyawan/pegawai di Indonesia sebesar Rp 3,29 juta per bulan, berdasarkan hasil Sakernas Februari 2026."
  Use: May say: the February 2026 survey put average pay at Rp3.29 million. May not say: a rise more exact than about 8 percent over the two years, since both levels are rounded.

### 8. What is not published or not found

Not available from the stored material: any round-level median; the method ILOSTAT uses for the median; which round stands behind each 2004 to 2007 value; how Sakernas status codes map to ILO employees; a questionnaire record for 2017 to 2024; the ILOSTAT COND database description and terms of use (bot challenge, not retried). The catalog search rows record one search on one catalog, not a proof that no questionnaire exists.

- **no round-level median** (`sources/ilo-no-round-median/EAR_EMTM_SEX_NB_Q_IDN_response.json`, API response, field error):
  "deprecated or invalid dataset id=EAR_EMTM_SEX_NB_Q"
  Use: May say: A request for a quarterly median returned an invalid dataset error. May not say: that no round-level median exists anywhere.
- **search, no hits** (`sources/ilo-ihsn-search/search_sakernas_2017_2024.json`, field result.found):
  ""result":{"found":0,"total":13111"
  Use: May say: The IHSN catalog search returned no record. May not say: that no record exists elsewhere.
- **search, terms** (`sources/ilo-ihsn-search/search_sakernas_2017_2024.json`, fields params):
  ""study_keywords":"Sakernas","countries":[103],"topics":"","regions":[],"data_class":[],"from":"2017","to":"2024""
  Use: May say: The search was for Sakernas, Indonesia, 2017 to 2024. May not say: that other search words were covered by it.

### 9. Reuse terms and credit

ILO data and metadata: CC BY 4.0 (quotes below). ILOSTAT's own terms page (`https://ilostat.ilo.org/about/terms-of-use/`) and database description pages returned a bot challenge (HTTP 403) and were not read. Credit wording (ours, following the attribution duty quoted below): International Labour Organization. (2026). Average monthly earnings of employees by sex (local currency), annual, Indonesia [Data set]. ILOSTAT. Retrieved December 25, 2026, from the data URL in `pay-files.json`. Licensed CC BY 4.0. Same form for the median. Changes (deflating, indexing) are to be indicated; the ILO name and logo are not used as endorsement. IHSN catalog metadata: no reuse licence statement was found in the four first stored exports, and the later ones were not searched for one (looked in `study_desc.data_access`); the IHSN site terms were not read; only short quotes are used. World Bank working paper: no licence statement was found in the stored PDF text; only one short quote is used and the PDF should not be published. ILO Quick Guide: its own copyright page states CC BY 4.0.

- **ILO data licence** (`sources/ilo-terms/ilo-rights-and-permissions.txt`, section Data, published as of 3 May 2023):
  "As of 3 May 2023, databases and datasets together with the accompanying referential metadata are covered by the Creative Commons CC BY 4.0 licence."
  Use: May say: The ILO data used here are CC BY 4.0. May not say: that every ILO page, photo or publication is under the same licence.
- **older data caveat** (`sources/ilo-terms/ilo-rights-and-permissions.txt`, section Data, published before 3 May 2023):
  "Databases and datasets together with the accompanying referential metadata produced prior to 3 May 2023 do not automatically benefit from a Creative Commons licence."
  Use: May say: There is a caveat for material produced before May 2023. The stored pages do not settle the licence status of values first produced before then, which may include the older years of these series. May not say: that the licence reaches back without question, or that a later release date settles it.
- **mean, last update** (`sources/ilo-indicators/toc-row-EAR_EMTA_SEX_NB_A.csv`, fields data.start to subject, last.update):
  "units,1989,2025,18/12/2026 07:00:32,5333,5940,158,,EAR"
  Use: May say: ILOSTAT last updated the mean indicator on 18 December 2026. May not say: that each value was first produced on that date.
- **median, last update** (`sources/ilo-indicators/toc-row-EAR_EMTM_SEX_NB_A.csv`, fields data.start to subject, last.update):
  "units,1989,2025,17/12/2026 07:24:15,5170,5741,151,,EAR"
  Use: May say: ILOSTAT last updated the median indicator on 17 December 2026. May not say: that each value was first produced on that date.
- **microdata exclusion** (`sources/ilo-terms/ilo-rights-and-permissions.txt`, section Data):
  "This licence does not apply to microdata submitted by or obtained from constituents and partner institutions that is restricted solely to the ILO's use."
  Use: May say: The licence covers the aggregates, not restricted microdata. May not say: that the survey microdata are open.
- **credit duty** (`sources/ilo-terms/rilostat-readme.txt`, ILOSTAT data licensing):
  "Users may reuse, share and adapt this material in accordance with the terms of the licence and must give appropriate credit to the International Labour Organization (ILO) as the source."
  Use: May say: Credit the International Labour Organization. May not say: that the ILO endorses the post.
- **Quick Guide licence** (`sources/ilo-microdata-guide/ilo-microdata-quick-guide.txt`, copyright page):
  "The user must clearly credit the ILO as the source of the material and indicate if changes were made to the original content."
  Use: May say: The guide may be quoted with credit. May not say: that the same page licenses the data.
- **World Bank paper, access statement** (`sources/ilo-sakernas-wb/wb-prwp-10337.txt`, title page note):
  "It is part of a larger effort by the World Bank to provide open access to its research and make a contribution to development policy discussions around the world."
  Use: May say: The paper is open access to read. May not say: that a reuse licence was found.
- **survey data ownership** (`sources/ilo-sakernas-ihsn/ihsn-4834-fields.txt`, study_desc.data_access.dataset_use.conditions):
  "Data is owned by BPS (Statistics Indonesia). Please contact BPS for more information about data request."
  Use: May say: The survey data belong to Statistics Indonesia. May not say: that this covers the ILO aggregates, or grants any reuse of the metadata text.

## Part 2. Prices in general: the consumer price index (SEKI and BIS)

Stored 2026-12-25 from the vet downloads in the session scratchpad (`post35-vet/cpi/`); nothing was downloaded again for them (the documents of section 2b are later downloads). Each copied original has the sha256 the vet report recorded. The `cpi-seki-cells` text files were written by script from the SEKI workbook (cell reference, then cell text); the workbook itself is `data/bi_seki_TABEL8_1.xls`.


### 1. SEKI table VIII.1: what it is and whose index it carries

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

### 1b. Last data month in the stored workbook

- **last year header** (`sources/cpi-seki-cells/seki-last-month.txt`, cell 8.1!CO5):
  "8.1!CO5 | year header | 2026"
  Use: May say: the last year column block of sheet 8.1 is 2026. May not say: that 2026 is a full year.
- **last month header** (`sources/cpi-seki-cells/seki-last-month.txt`, cell 8.1!CO6):
  "8.1!CO6 | month header | Nov"
  Use: May say: the stored workbook ends at November 2026 (column CO is the last filled data column of row 41, asserted by the script that wrote the dump). May not say: that December 2026 is available, or that a later download ends in the same month.
- **general index, last month** (`sources/cpi-seki-cells/seki-last-month.txt`, cell 8.1!CO41 (row label in cell 8.1!C40)):
  "8.1!CO41 | Indeks | Nov 2026 | 112.51"
  Use: May say: the general index for November 2026 is as printed, on the 2022 base. May not say: that it compares directly with index levels on earlier bases.

### 2. Base years, rebasing months and city coverage (SEKI footnotes, sheet 8.1, cell A48)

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


### 2b. What the index measures, formula and coverage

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

### 3. The May 2013 typo (sheet Th 2010-2019)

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

### 4. BIS long consumer price series for Indonesia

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


### 5. Reuse terms: Bank Indonesia (and Badan Pusat Statistik)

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


### 6. Reuse terms: BIS

- **permitted use** (`sources/cpi-bis-docs/data_bis_help_legal.txt`, Terms of permitted use of BIS statistics):
  "The use of the statistics is unrestricted, provided that: if the statistics are reproduced, the BIS must be cited in your publication or product as the source of the statistics;"
  Use: May say: BIS statistics may be reused with BIS cited, subject to the other listed conditions. May not say: use is free of all conditions (no implied endorsement, translation notice, no extra charge, no investment advice also apply).
- **pointer from general terms** (`sources/cpi-bis-docs/terms_conditions.txt`, section on use of BIS Material):
  "Users may use the statistics published in the BIS Data Portal in accordance with the terms set out under the heading "About BIS statistics"."
  Use: May say: the general terms send statistics users to the statistics terms. May not say: the general terms alone govern the data.
- **FAQ on republishing** (`sources/cpi-bis-docs/cp.txt`, FAQ):
  "BIS statistics are subject to the terms for permitted use described at https://data.bis.org/help/legal ."
  Use: May say: the data set page points to those terms. May not say: BIS uses a Creative Commons licence.

### 7. Credit wording

- **BIS citation form** (`sources/cpi-bis-docs/cp_long_documentation.txt`, page 1):
  "Any use of the long series should be cited as follows: “Sources: National sources; BIS long consumer prices database, www.bis.org/statistics/cp.htm.”"
  Use: May say: use that citation for any BIS figure or chart. May not say: BIS endorses the post.
Credit for SEKI figures (project wording, following Pasal 21 ayat (4) and the workbook source line): "Bank Indonesia, SEKI table VIII.1; source: Badan Pusat Statistik". Credit for BIS figures: "Sources: National sources; BIS long consumer prices database, www.bis.org/statistics/cp.htm."

## Part 3. Rice: Bank Indonesia PIHPS and FAO GIEWS FPMA

### 1. Rice price, traditional markets: Bank Indonesia PIHPS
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

### 2. National average retail rice price: FAO GIEWS FPMA (source BPS)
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

### 3. The January 2023 basis break (rice and wheat flour)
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

### 3b. FAO GIEWS Country Brief on rice prices around January 2023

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

### 4. Reuse terms: FAO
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

### 5. Not used: WFP national rice series on HDX
- The WFP series is not used and no file is stored for it: the vet found no document defining its national rice average (source, qualities, aggregation), and the owner chose two unspliced lines, FAO and PIHPS (`docs/dataset-vet.md`, item 8 and answer D).

### 6. Not available, and open for others

- **FAO rice: the BPS survey, rice qualities, weighting and the start of the `90` district basis.** Not available. None of the stored FAO pages, records or briefs states them, and the publisher of the survey (bps.go.id) is on the no fetch list.
- **PIHPS: how the Beras category price combines its six qualities.** Not available. The FAQ, manual and table page state no weighting; the FAQ's national average sentence (section 1) speaks of a commodity, not of the category.
- **PIHPS: the type `3` monthly report.** Not available. No document found defines how its month value is computed.
- **PIHPS: start date of the price series.** Not available as a statement by Bank Indonesia. The press release above dates the system (`2016`), not the data; the coverage files show the first national value in the stored requests (March `2017`).
- **Design text.** T2 and chart `ip-2` in `docs/2026-12-25-idn-pay-prices-design.md` must follow the owner's answer D (FAO `2008` to `2022` and PIHPS `2018` to `2024`, not spliced). The design text read on `2026-12-25` under T2 and under Charts already says so; its Data list still names the WFP series (item `4`), which section 5 records as not used. This group does not edit design documents.

## Part 4. Electricity and the energy handbook: HEESI and the 1,300 VA tariff

### 1. HEESI 2025 table 4.4: gasoline and household electricity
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

### 2. HEESI 2025 conversion factors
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

### 3. The 1,300 VA tariff: class definition and adjustment rule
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

### 4. The 1,300 VA tariff: quarterly history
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

### 5. 2017 subsidy change for 900 VA households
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

### 6. January and February 2025 discount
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

### 7. No tariff rise until the end of 2026
- **statement** (`sources/pet-esdm/esdm-20261218-nataru.txt`, ESDM, 18 December 2026):
  "pemerintah memastikan pasokan energi nasional tetap aman serta tidak akan menaikkan harga BBM, LPG, dan tarif listrik hingga 31 Desember 2026."
  Use: May say: On 18 December 2026 ESDM said fuel, LPG and electricity tariffs would not rise before 31 December 2026. May not say: that the tariff was unchanged in Q4 2026 (the statement rules out only a rise), or anything about 2027; no decision for it was found.

### 8. Reuse terms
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

### 9. Stored originals, their hashes and URLs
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

### 10. KEM-PPKF `2027`: electricity tariff direction
Ministry of Finance, updated edition, printed page `109` (PDF page `135`).

- **direction** (`sources/en-kemenkeu-kemppkf/kemppkf-2027-pemutakhiran.txt`, printed page 109):
  "Subsidi listrik juga diarahkan agar semakin berkeadilan dengan menargetkan hanya kepada masyarakat yang kurang mampu. Upaya ini dilakukan antara lain melalui penerapan tariff adjustment pada golongan nonsubsidi"
  Use: May say: The fiscal policy framework says targeting will be pursued partly by applying tariff adjustment to non-subsidised classes. May not say: that any rise is decided, or give an amount, date or class size.
- **households** (`sources/en-kemenkeu-kemppkf/kemppkf-2027-pemutakhiran.txt`, printed page 109):
  "Subsidi listrik untuk Rumah Tangga diberikan kepada Rumah Tangga miskin dan rentan sesuai dengan data terpadu (DTSEN) disertai dengan penyesuaian tarif (tariff adjustment) untuk pelanggan non subsidi."
  Use: May say: The stated direction keeps the household subsidy for poor and vulnerable households, with tariff adjustment for non-subsidised customers. May not say: that the 1,300 VA tariff will rise in 2027.

### 11. Electricity relief for 450 and 900 VA households, 2020 and 2021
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

### 13. Added originals
The KEM-PPKF PDF is a copy of the one already downloaded at the vet step. Reuse: Kemenkeu reserves its content and requires permission for commercial use (vet record; terms page not stored here); quote briefly with credit.

- `sources/en-esdm-relief/relief_2020q2.html`: sha256 `8304a51981cb3b72cdfd713e0b0418e0776e5528f685bae6802ce0d581901797`, `https://www.esdm.go.id/id/media-center/arsip-berita/bagian-perlindungan-sosial-pemerintah-bebaskan-tagihan-pelanggan-listrik-450-va-dan-beri-keringanan-pelanggan-900va-bersubsidi` retrieved `2026-12-25T22:44:23Z`
- `sources/en-esdm-relief/relief_2020_ext_dec.html`: sha256 `29fc7bd53b828c8ec3c0aef14eb9ec9caa3bec7d707a70ede2b1b4f573b50584`, `https://www.esdm.go.id/en/media-center/news-archives/pemerintah-perpanjang-stimulus-keringanan-tagihan-listrik-hingga-desember` retrieved `2026-12-25T22:44:25Z`
- `sources/en-esdm-relief/relief_2021q2.html`: sha256 `832b2586916477415b328bf1bcfbf156e5d36e19bbef783a0b1eaa29274b7806`, `https://www.esdm.go.id/id/media-center/arsip-berita/stimulus-tarif-tenaga-listrik-dilanjutkan-pada-triwulan-ii-tahun-2021` retrieved `2026-12-25T22:44:27Z`
- `sources/en-esdm-relief/relief_2021_ext_dec.html`: sha256 `2a4a53cf00c77654dfeae42918c0b3d542a2d8ed9f13f36c1b0d4be988d28c4e`, `https://www.esdm.go.id/id/media-center/arsip-berita/pemerintah-perpanjang-stimulus-program-ketenagalistrikan-hingga-desember-2021` retrieved `2026-12-25T22:44:29Z`
- `sources/en-kemenkeu-kemppkf/kemppkf-2027-pemutakhiran.pdf`: sha256 `6cc186ab6187f85db33f3a2bc037068e75636c689f1ce23a634c57757f640cf0`, `https://fiskal.kemenkeu.go.id/files/kemppkf/file/1784516761_pemutakhiran_kem_ppkf_tahun_2027.pdf` retrieved `2026-12-25T13:24:25Z`

### 14. Canonical copies and gaps
- Canonical copies for documents stored by more than one group: fuel releases (April 2016, September 2022) in `sources/pet-esdm/`; the ESDM statement of 18 December 2026 in `sources/pet-esdm/` (see `docs/prov/duplicates.md`). The duplicates under `sources/en-esdm-other/` are no longer referenced.
- Not available: the `2027` first quarter tariff (not announced in any stored document as of `2026-12-25`; recheck after `2026-12-31`).
- Not available: a stored document defining HEESI's household figure as average revenue per kWh.
- Not stored: the scanned Permen ESDM regulations other than `7` of `2024` (no text layer).

## Part 5. Petrol: Premium and Pertalite retail prices

Stored 2026-12-25. Data files: `data/petrol_prices.csv` and `data/heesi_fuel_sales.csv`. Every CSV row carries its own document and quote.

Status in `petrol_prices.csv`: `documented` means a stored document gives the price with the date in the row (the date may come from a companion quote below, and a list dates a step when an earlier list shows another price). `bounded` means the price is documented as in force by or on that date but the day of the step is not. `inferred` means a part of the row (here the area) is our reading, not printed. `confirmation` means the row is not a price step; it shows the price still in force on that date and does not change a time-weighted average. The bounded rows are Pertalite 8,250 (dated the last day before the next step), Pertalite 7,500 of 14 March 2016 (placeholder date of the same kind), Pertalite 7,400 (first stored list showing it) and Java Premium 6,450 of February 2019 (dated by a news report). The inferred row is Java Premium 7,600 of 1 January 2015. The `note` column says why for each. Status `matched_by_row_order` in the sales file marks continued-table rows that carry no label on their own page. Both files carry a numeric column computed by script from the printed value.

Prices are kept as printed, so the thousands separator is a full stop in Indonesian documents and a comma in the archived Pertamina lists that use one; both mean rupiah per litre.

Open limits: Pertalite's path from 5 January to 15 March 2016 is not documented (not used by the petrol line); several Java Premium prices rest on news reports; no 2022 Premium price was found.

### 1. Retail price definition: ESDM decrees and releases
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

### 2. Fuel categories: Perpres 191 of 2014 (as explained by ESDM) and Perpres 43 of 2018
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

### 3. RON 90 becomes the assigned fuel: Kepmen ESDM 37 of 2022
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

### 4. The 3 September 2022 rise and the latest confirmations of Rp10,000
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

### 5. Regional tiers until 2021: the series uses DKI Jakarta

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

### 6. Pertalite steps and their limits, 2015 to 2019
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

### 7. Effective dates of the rows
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

### 8. Premium steps and their limits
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

### 9. No 2022 Premium price
- **BPH Migas FAQ, 2022** (`sources/pet-bphmigas/bphmigas-2022-faq.txt`, PDF page 12):
  "Premium sudah tidak didistribusikan lagi dan sudah digantikan dengan Pertalite."
  Use: May say: by the 2022 FAQ Premium was no longer distributed. No Premium retail price for 2022 was found in the stored documents, so the series has none. May not say: that the price was zero, or that the last decree price applied to actual sales in 2022.

### 10. Fuel sales by grade: ESDM HEESI 2025, table 6.2.4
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

### 11. The petrol line, its years, and confirmations

Line used by the design: Premium RON 88 at the government price outside Java, Madura and Bali (`area` = `outside_jmb`) through 2016; Pertalite RON 90 at the Jakarta price (`dki`) from 2017, starting the year at the 16 December 2016 price; one national price (`national`) from 2022. Every other row is context.

Time-weighted averages in rupiah per litre, computed by `avg.py` in the scratch folder from `petrol_prices.csv` (the build script must recompute them): 2015 `7,199.2`; 2016 `6,578.1`; 2017 `7,453.6` to `7,463.7` (bounded); 2018 `7,749.9`; 2019 `7,651.6`; 2020 `7,650`; 2021 `7,650`; 2022 `8,422.6`; 2023 `10,000`; 2024 `10,000`.

Only 2017 is bounded: the step from Rp7,350 to Rp7,400 took place after 5 January 2017 and by the 21 March 2017 list, and no list between those two was found in the Internet Archive index. The upper figure assumes the step on 6 January.

Holding assumptions: a price is carried forward until the next dated step. 2023 has no row of its own; it carries the September 2022 price, and HEESI table 4.4 (another group's `heesi_t44.csv`) records the same gasoline value for 2022, 2023 and 2024. The 2016 average agrees with HEESI's 2016 gasoline figure after conversion (a check for the build, not a source for the line).

- **2024 retail price** (`sources/pet-kemenkeu-2025/kemenkeu-apbnkita-202503.txt`, APBN KiTa deck of March 2025, subsidy table, Pertalite line):
  "Rp11.700 Rp10.000 Rp1.700/L > 157,4 juta"
  Use: May say: the Finance Ministry showed Pertalite's retail price as Rp10,000, against a full price of Rp11,700, in a subsidy table with 2024 beneficiaries. May not say: that the table dates the retail price day by day.

### 12. Reuse terms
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

### 13. Stored documents, addresses and checksums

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

### 14. Canonical copies and items not available

- ESDM releases of 3 September 2022 and 1 April 2016, ESDM release of 18 December 2026, and the November 2026 APBN KiTa deck: the `sources/pet-esdm/` and `sources/pet-kemenkeu/` copies are the ones to pin. The energy group's file names its `sources/en-esdm-tariff/` copy for the 18 December release while the scenarios group names the `pet-esdm` one; `docs/sources.json` does not exist yet and whoever writes it picks one.
- OWRITE of 17 December 2026: `sources/scen-owrite/owrite-20261217.txt`.
- **Day of the Rp7,400 step in 2017: not available.** The Internet Archive index of Pertamina price lists holds none between 5 January and 21 March 2017, and a web search found only reports of the 5 January step.
- **Pertalite from 5 January to 15 March 2016: not available.** The archived lists of 5 February and 1 March 2016 print no Pertalite column. It does not affect the petrol line.
- **A 2023 government page naming Rp10,000: not stored.** `bumn.go.id` answered with a bot challenge and was not retried; `menpan.go.id` did not connect. The year rests on the September 2022 step, the holding assumption above and the HEESI value.
- **Start of the regional tiers: not available.** They are on the 21 March 2017 list; no stored document dates their beginning.

## Part 6. The 2027 scenarios

Built 2026-12-25. News pages are secondary sources and are labelled as such in the post. Indef GTI footer and site terms are covered under the release and terms sections.

### 1. Fuel proposal: Andry Satrio Nugroho, Indef GTI (two steps)
- **maker, as the outlet names him** (`sources/scen-bloombergtechnoz/btz-131160-p1.txt`, Bloomberg Technoz, 19 December 2026, page 1):
  "Head of Industrial and Transport Decarbonization Institute for Development of Economics and Finance Green Transition Initiative (Indef GTI) Andry Satrio Nugroho"
  Use: May say: the proposal is by Andry Satrio Nugroho of Indef GTI. May not say: it is an Indef report or an Indef release; none was found.
- **outlet byline and date** (`sources/scen-bloombergtechnoz/btz-131160-p1.txt`, Bloomberg Technoz 131160, byline):
  "Ibnu Affan 19 December 2026 21:00"
  Use: May say: Bloomberg Technoz ran the interview on 19 December 2026. May not say: 19 December is when the proposal was first made (OWRITE has it on 17 December).
- **the two steps and months** (`sources/scen-bloombergtechnoz/btz-131160-p1.txt`, page 1, direct quote):
  ""Kenaikan sebaiknya dibagi dua, yaitu Rp1.000 pada Januari sebelum puasa dan Rp1.000 pada April setelah Lebaran," ujarnya"
  Use: May say: he proposes Rp1.000 in January before the fasting month and Rp1.000 in April after Lebaran. May not say: the government has adopted or scheduled these steps.
- **price path from Rp10.000 to Rp12.000** (`sources/scen-owrite/owrite-20261217.txt`, OWRITE, 17 December 2026):
  "Dengan skema tersebut, harga Pertalite yang saat ini Rp10.000 per liter berpotensi naik menjadi Rp11.000 per liter pada Januari 2027. Kemudian, tiga bulan berikutnya harga kembali naik menjadi Rp12.000 per liter."
  Use: May say: Pertalite is Rp10.000 now; under the proposal it could be Rp11.000 in January 2027 and Rp12.000 three months later. May not say: these prices are decided.
- **earliest stored date of the proposal** (`sources/scen-owrite/owrite-20261217.txt`, OWRITE):
  "kata Andry dalam keterangan resmi, Kamis, 17 Desember 2026."
  Use: May say: the earliest stored statement of the two-step plan is dated 17 December 2026. May not say: no earlier statement exists anywhere.
- **condition: cash aid first** (`sources/scen-bloombergtechnoz/btz-131160-p1.txt`, page 1, reported speech):
  "turut harus disertai syarat pencairan bantuan tunai pada Desember 2026 sebelum tahap pertama berlaku untuk menopang daya beli masyarakat rentan."
  Use: May say: the proposal is conditioned on cash aid being paid in December 2026 before the first step. May not say: the aid has been approved.
- **inflation under the two steps** (`sources/scen-bloombergtechnoz/btz-131160-p2.txt`, page 2, direct quote):
  ""Dengan cara ini, inflasi menjelang Lebaran tertahan di sekitar 3,5% dan baru mendekati 4% sesudahnya," kata Andry."
  Use: May say: the expert estimates inflation near 3.5 percent before Lebaran and close to 4 percent after it under the two steps. May not say: this is a model forecast or an official one.
- **cost of phasing** (`sources/scen-bloombergtechnoz/btz-131160-p2.txt`, page 2):
  "dia mengakui skema tersebut akan mengurangi potensi penghematan anggaran 2027 sekitar Rp12 triliun dibandingkan dengan kenaikan sekaligus yang memberi penghematan lebih besar yakni sekitar Rp97 triliun/tahun bagi APBN."
  Use: May say: he says phasing saves about Rp12 triliun less in 2027 than a single rise. May not say: the figures are Ministry of Finance estimates.

### 2. Fuel inflation estimate (context only, not charted)
- **about 4 percent, with its condition on both fuels** (`sources/scen-bloombergtechnoz/btz-131160-p2.txt`, page 2, reported speech):
  "apabila pemerintah menaikkan harga BBM subsidi sekaligus sebesar Rp2.000/liter pada Januari 2027 sehingga Pertalite naik menjadi Rp12.000/liter dan Biosolar menjadi Rp8.800/liter, inflasi tahunan diproyeksikan melonjak sekitar 1 poin persentase dari 3,01% menjadi sekitar 4%."
  Use: May say: if Pertalite and Solar both rose by Rp2.000 at once in January 2027, the expert projects annual inflation rising from 3.01 to about 4 percent. May not say: a Pertalite rise alone gives about 4 percent, or the two-step plan does so immediately.
- **direct wording of the estimate** (`sources/scen-owrite/owrite-20261217.txt`, OWRITE, direct quote):
  "Kalau kenaikan Rp 2.000 per liter diberlakukan sekaligus, inflasi tahunan akan naik sekitar 1 poin, dari 3,01 persen menjadi sekitar 4 persen," ujar dia."
  Use: May say: quote the expert directly on the 4 percent. May not say: this sentence alone states the Solar condition.
- **JawaPos version, reported speech** (`sources/scen-jawapos/jawapos-2612180105.txt`, JawaPos, 18 December 2026):
  "Sebaliknya, apabila kenaikan sebesar Rp 2.000 per liter diberlakukan sekaligus, inflasi tahunan berpotensi meningkat sekitar 1 poin persentase, dari 3,01 persen menjadi sekitar 4 persen."
  Use: May say: JawaPos reports the same estimate. May not say: this is a direct quotation.
- **JawaPos byline and date** (`sources/scen-jawapos/jawapos-2612180105.txt`, JawaPos byline):
  "Penulis: Djati Waluyo Jumat, 18 Desember 2026 | 09.53 WIB"
  Use: May say: the JawaPos article is dated 18 December 2026. May not say: more than that.
- **the different figure of 16 December** (`sources/scen-bloombergtechnoz/btz-130817-p2.txt`, Bloomberg Technoz, 16 December 2026, page 2):
  "Kenaikan Rp1.000/liter untuk Pertalite dan Solar akan menambah inflasi sekitar 0,5 poin persentase, dari 3,01% menjadi sekitar 3,5%, yang merupakan batas atas sasaran pemerintah. Jika kenaikannya Rp2.300/liter, inflasi bisa melewati 4%,"
  Use: May say: Rp2.300 is paired with inflation possibly passing 4 percent. May not say: Rp2.300 is paired with about 4 percent, or with Rp12.000.

### 3. Government option reported (Reuters as relayed by Bloomberg Technoz)
- **up to 30 percent** (`sources/scen-bloombergtechnoz/btz-130723-p1.txt`, Bloomberg Technoz 130723, 15 December 2026):
  "Pemerintah dikabarkan tengah mempertimbangkan untuk mengerek harga bahan bakar minyak (BBM) bersubsidi hingga 30% tahun depan."
  Use: May say: a rise of up to 30 percent in subsidised fuel was reported as under consideration. May not say: Pertalite would rise 30 percent (Rp2.000 on Rp10.000 is 20 percent); it is decided.
- **source chain and Rp2.000** (`sources/scen-bloombergtechnoz/btz-130723-p1.txt`, page 1):
  "Menurut laporan Reuters , mengutip tiga narasumber, dilansir Selasa (15/12/2026), salah satu rencana yang diusulkan adalah memangkas subsidi bensin RON 90 (Pertalite) dan Biosolar masing-masing sebesar Rp2.000/liter."
  Use: May say: Reuters, citing three sources, reported a plan to cut the subsidy by Rp2.000 on Pertalite and Biosolar. May not say: the Reuters article itself was read (it was not; it answered with a bot challenge and is not stored).
- **January 2027 start in the report** (`sources/scen-bloombergtechnoz/btz-130723-p1.txt`, page 1):
  "Jika rencana itu diputuskan, kata salah satu sumber, kenaikan harga tersebut bakal mulai berlaku Januari 2027, dan juga mencakup LPG 3 Kg."
  Use: May say: one source said it would start in January 2027 if decided. May not say: it will start in January 2027.
- **the President decides** (`sources/scen-bloombergtechnoz/btz-130723-p2.txt`, page 2):
  "Keputusan akhir untuk menerapkan kebijakan ini sepenuhnya ada di tangan Prabowo, kata salah satu sumber."
  Use: May say: the report says the final decision is the President's. May not say: he has decided.

### 4. No rise before 31 December 2026, and no 2027 decision found
- **ESDM statement of 18 December 2026** (`sources/pet-esdm/esdm-20261218-nataru.txt`, ESDM press release 065.Pers/04/SJI/2026):
  "pemerintah memastikan pasokan energi nasional tetap aman serta tidak akan menaikkan harga BBM, LPG, dan tarif listrik hingga 31 Desember 2026."
  Use: May say: ESDM said on 18 December 2026 that fuel, LPG and electricity prices would not rise before 31 December 2026. May not say: this as a settled fact without naming ESDM, or anything about 2027.
- **release number and date** (`sources/pet-esdm/esdm-20261218-nataru.txt`, header):
  "SIARAN PERS NOMOR: 065.Pers/04/SJI/2026 Tanggal: 18 Desember 2026"
  Use: May say: cite the release by number and date. May not say: nothing further.
- **no decision as of 17 December** (`sources/scen-owrite/owrite-20261217.txt`, OWRITE):
  "Menteri Koordinator Bidang Perekonomian Airlangga Hartarto menyatakan belum ada keputusan terkait penyesuaian harga tersebut."
  Use: May say: on 17 December the coordinating minister said no decision had been taken. May not say: that holds after later dates without the next row.
- **still to be discussed on 22 December** (`sources/scen-bloombergtechnoz/btz-131390-p1.txt`, Bloomberg Technoz 131390):
  ""Tidak, tidak dibahas. Itu akan kita bahas dalam waktu dekat," kata Airlangga ditemui di Gedung KPK, Jakarta, Selasa (22/12/2026)."
  Use: May say: on 22 December the minister said the matter would be discussed soon; no 2027 decision was found in the stored pages (the next row is the latest stored statement). May not say: no decision exists (a search result, not proof; recheck before publishing).
- **no plan yet, 23 December** (`sources/scen-cnbc/cnbc-20261223.txt`, CNBC Indonesia, 23 December 2026, news, secondary):
  ""Belum ada, sampai jam ini belum ada," katanya saat ditanya mengenai kemungkinan kenaikan harga BBM subsidi tahun depan kepada awak media di kantornya pada Rabu (23/12/2026)."
  Use: May say: on 23 December the coordinating minister (Airlangga Hartarto) said that, as of that hour, there was none yet, asked about a possible subsidised fuel rise next year. May not say: the government has ruled out a rise.
- **Pertamina not tasked, 15 December** (`sources/scen-bloombergtechnoz/btz-130731-p1.txt`, Bloomberg Technoz 130731):
  "PT Pertamina Patra Niaga mengaku belum mendapatkan penugasan dari pemerintah untuk menaikkan harga bahan bakar minyak (BBM) bersubsidi mulai Januari 2027."
  Use: May say: on 15 December Pertamina Patra Niaga had no assignment to raise prices. May not say: anything after 15 December.

### 5. Pertalite at Rp10,000: since when
- **3 September 2022 change** (`sources/pet-esdm/esdm-20220903-price-rise.txt`, ESDM press release 340.Pers/04/SJI/2022):
  "terhitung mulai hari Sabtu, tanggal 3 September 2022, pukul 14.30 WIB, Pemerintah memutuskan untuk menyesuaikan harga BBM antara lain Pertalite dari Rp7.650 per liter menjadi Rp10.000 per liter"
  Use: May say: Pertalite went from Rp7.650 to Rp10.000 on 3 September 2022. May not say: this release alone shows the price never changed since.
- **price in force, October 2026** (`sources/pet-kemenkeu/kemenkeu-apbnkita-202611.txt`, PDF page 27, Kementerian Keuangan APBN KiTa deck, November 2026; this is `pertalite_now` in the data file):
  "Pertalite Okt: Rp10.000 jual"
  Use: May say: the Finance Ministry showed the Pertalite sale price at Rp10.000 a litre for October 2026. May not say: this alone gives the price on a later day.

### 6. Rice: World Bank Indonesia Economic Prospects, December 2026, Box A.3 (PDF pages 35 and 36)
- **the what-if (the margin heading of the page layout sits inside the sentence in the text copy)** (`sources/scen-worldbank/wb-iep-dec2026.txt`, PDF page 36, printed page 27):
  "A 15- B.3.Reorienting Policy 20 percent rise in rice prices46 could push 2.5 million people into poverty (equivalent to a 0.9 pp increase in poverty rate)."
  Use: May say: a 15 to 20 percent rise in rice prices could push about 2.5 million people into poverty. May not say: rice will rise 15 to 20 percent, or a 20 percent rise pushes 2.5 million.
- **benchmark** (`sources/scen-worldbank/wb-iep-dec2026.txt`, footnote 46):
  "Benchmarked from 2023 El Niño with around 19 percent price increase."
  Use: May say: the range is benchmarked on the 2023 El Nino. May not say: it is a price forecast.
- **figures use an indicative 20 percent** (`sources/scen-worldbank/wb-iep-dec2026.txt`, PDF page 36, two figure subtitles interleaved by the layout):
  "poverty rate after a 20 percent Priorities expenditure, percent, based on an indicative 20 percent rice price increase)"
  Use: May say: the figures illustrate an indicative 20 percent rise. May not say: the box forecasts 20 percent.
- **stabilisation not counted** (`sources/scen-worldbank/wb-iep-dec2026.txt`, PDF page 36):
  "However, these estimates do not take into account the effects of price stabilization policies, such as BULOG market operations"
  Use: May say: the estimate leaves out stabilisation policies. May not say: the policies will fail.
- **stated inflation effect, a different scenario** (`sources/scen-worldbank/wb-iep-dec2026.txt`, PDF page 35, the El Nino macro estimate):
  "Headline inflation would rise by less than 0.1 pp, while GDP growth in 2027 could be 0.13 pp below baseline"
  Use: May say: the Bank expects the El Nino scenario to add less than 0.1 point to headline inflation. May not say: the 15 to 20 percent rice what-if adds less than 0.1 point; the Bank gives poverty effects for that one.
- **rice pressure timing** (`sources/scen-worldbank/wb-iep-dec2026.txt`, PDF page 35):
  "Rice price pressures could intensify in early 2027, even though record reserves have so far kept retail prices broadly"
  Use: May say: pressure could intensify in early 2027. May not say: a peak month is forecast.
- **report date** (`sources/scen-worldbank/wb-okr-item.json`, JSON field metadata["dc.date.issued"][0].value):
  "2026-12-07"
  Use: May say: the report was issued on 7 December 2026. May not say: nothing further.

### 7. Primary Indef release: none found
- **Indef GTI site footer** (`sources/scen-indefgti/indefgti-our-work.txt`, indefgti.or.id/our-work):
  "© 2026 INDEF GTI. All rights reserved."
  Use: May say: the GTI site list was checked and shows no December 2026 release on 2027 fuel prices; indef.or.id is behind a bot challenge and was not read. May not say: Indef published no release.
- **latest critical minerals release listed** (`sources/scen-indefgti/indefgti-our-work.txt`, our-work list):
  "Beyond Downstreaming: Strengthening Local Industries, Jobs, and Energy Security through Critical Minerals Siaran Pers No. 01/10/SP/2026"
  Use: May say: the list shows this release and none about 2027 fuel prices. May not say: the list is complete beyond the items the page loads.

### 8. Reuse terms
- **World Bank rights statement** (`sources/scen-worldbank/wb-iep-dec2026.txt`, PDF page 2):
  "this work may be reproduced, in whole or in part, for noncommercial purposes as long as full attribution to this work is given."
  Use: May say: quote and derive figures with full attribution on a non-commercial blog. May not say: commercial reuse is allowed.
- **World Bank licence in the repository record** (`sources/scen-worldbank/wb-okr-item.json`, JSON field metadata["dc.rights"][0].value):
  "CC BY-NC 3.0 IGO"
  Use: May say: the report is under CC BY-NC 3.0 IGO. May not say: third-party photos are covered.
- **licence deed condition** (`sources/scen-worldbank/cc-by-nc-3-igo-deed.txt`, Creative Commons deed):
  "NonCommercial - You may not use the material for commercial purposes ."
  Use: May say: the licence bars commercial use. May not say: more than the deed says.
- **Bloomberg Technoz footer** (`sources/scen-bloombergtechnoz/btz-131160-p1.txt`, page footer; disclaimer and media guideline pages hold no reuse licence):
  "Hak Cipta © 2023 - Berita Mediatama Indonesia"
  Use: May say: brief attributed quotes only; no reuse licence was found. May not say: the content is free to republish.
- **JawaPos footer** (`sources/scen-jawapos/jawapos-2612180105.txt`, page footer):
  "©2026 PT JAWA POS GRUP MULTIMEDIA"
  Use: May say: brief attributed quotes only. May not say: a reuse licence exists.
- **JawaPos media guideline on copyright** (`sources/scen-jawapos/jawapos-pedoman.txt`, Pedoman Pemberitaan, clause 7):
  "Media siber wajib menghormati hak cipta sebagaimana diatur dalam peraturan perundang-undangan yang berlaku."
  Use: May say: it binds the outlet to respect copyright. May not say: it licenses readers.
- **OWRITE footer** (`sources/scen-owrite/owrite-20261217.txt`, page footer; media guideline page holds no reuse licence):
  "© PT. OWRITE Media Digital. All Rights Reserved."
  Use: May say: brief attributed quotes only. May not say: a reuse licence exists.
- **ESDM footer** (`sources/pet-esdm/esdm-20261218-nataru.txt`, esdm.go.id footer; no reuse licence page was found):
  "Hak Cipta © 2026 Kementerian Energi dan Sumber Daya Mineral Kementerian Energi"
  Use: May say: brief attributed quotes with credit. May not say: a reuse licence exists.
- **CNBC Indonesia footer** (`sources/scen-cnbc/cnbc-20261223.txt`, page footer):
  "©2026 CNBC Indonesia, A Transmedia Company"
  Use: May say: brief attributed quotes only; no reuse licence was looked up beyond this footer. May not say: a reuse licence exists.
- **Kementerian Keuangan deck**: reuse terms are in `docs/prov/petrol.md`.

### 9. Canonical copies of pages stored by more than one group
- ESDM release of 18 December 2026: `sources/pet-esdm/esdm-20261218-nataru.txt`. The copies in `sources/scen-esdm/` and `sources/en-esdm-tariff/` should not be pinned.
- ESDM release of 3 September 2022: `sources/pet-esdm/esdm-20220903-price-rise.txt`. The Ditjen Migas page in `sources/scen-esdm/` and the copy in `sources/en-esdm-other/` should not be pinned.
- Kemenkeu APBN KiTa deck of November 2026: `sources/pet-kemenkeu/kemenkeu-apbnkita-202611.txt`.
- World Bank Indonesia Economic Prospects: `sources/scen-worldbank/wb-iep-dec2026.txt`. OWRITE of 17 December: `sources/scen-owrite/owrite-20261217.txt`.

### 10. Not available, and open items
- **Indef GTI primary statement of 17 December: not available.** A further search on 25 December found only outlets relaying a statement sent to them; no page of the maker's own was found. `indef.or.id` is behind a bot challenge and was not read.
- **Reuters original of 15 December: not available.** It answered with a bot challenge and was not retried; Bloomberg Technoz's relay is the stored source.
- **2027 first quarter tariff and a 2027 fuel decision: not available yet.** A search on 25 December found no decision; recheck after 31 December 2026.
- **Earlier wording of the two-step plan (lead, not stored):** Bisnis Indonesia of 17 December quotes the expert giving the same two steps on 16 December. So the OWRITE date is the earliest stored one, not the first.
- The design credits Bloomberg Technoz of 19 December for the proposal; OWRITE of 17 December is the earliest stored statement.
- The reported option of up to 30 percent is for subsidised fuel generally and is never attached to Pertalite.
- The World Bank box does not say which poverty line its figure uses.

### 11. Stored documents, addresses and checksums
Originals in `sources/scen-*`, copied from the vet scratch folders except the CNBC page, which was downloaded on 25 December. Each text copy was made by `store_text.py`.
- `sources/scen-bloombergtechnoz/btz-130723-p1.html`: `https://www.bloombergtechnoz.com/detail-news/130723/ri-dikabarkan-kaji-kenaikan-bbm-subsidi-rp2-000-per-januari-2027` retrieved `2026-12-25T13:58:56Z`, sha256 `644e7da06c165165db67c17f825ef0d22eeb7cafe12413b3b3892dbba3647049`
- `sources/scen-bloombergtechnoz/btz-130723-p2.html`: `https://www.bloombergtechnoz.com/detail-news/130723/ri-dikabarkan-kaji-kenaikan-bbm-subsidi-rp2-000-per-januari-2027/2` retrieved `2026-12-25T13:58:59Z`, sha256 `2ffcba5104ed04c35455aeaac28c06b7db05b51cf573b0ccfab5bd2a79bc63c4`
- `sources/scen-bloombergtechnoz/btz-130731-p1.html`: `https://www.bloombergtechnoz.com/detail-news/130731/pertamina-akui-belum-ditugasi-kerek-harga-bbm-subsidi-per-januari` retrieved `2026-12-25T13:59:02Z`, sha256 `e3068d00a9c2641e18ea765b45529ea8193b83582e0be8999411bbba1a4a58f8`
- `sources/scen-bloombergtechnoz/btz-130817-p1.html`: `https://www.bloombergtechnoz.com/detail-news/130817/menghitung-kenaikan-wajar-harga-bbm-bersubsidi-pada-2027` retrieved `2026-12-25T13:22:20Z`, sha256 `4851e70d6ba4f99c1b9e35f5dc952f5eb5923958c29edbe13d92a82ed832c3d0`
- `sources/scen-bloombergtechnoz/btz-130817-p2.html`: `https://www.bloombergtechnoz.com/detail-news/130817/menghitung-kenaikan-wajar-harga-bbm-bersubsidi-pada-2027/2` retrieved `2026-12-25T13:22:25Z`, sha256 `bc1e7b92ac3caf6711ae98c106cec4858a7bcc0f4996dd77001d0dc647e8dfd9`
- `sources/scen-bloombergtechnoz/btz-131160-p1.html`: `https://www.bloombergtechnoz.com/detail-news/131160/pakar-usul-kenaikan-bbm-subsidi-dua-tahap-januari-april-2027` retrieved `2026-12-25T13:20:09Z`, sha256 `e7681f2a9df7e129768245127715b028019172ffa6db226d9ce151d271b6ac03`
- `sources/scen-bloombergtechnoz/btz-131160-p2.html`: `https://www.bloombergtechnoz.com/detail-news/131160/pakar-usul-kenaikan-bbm-subsidi-dua-tahap-januari-april-2027/2` retrieved `2026-12-25T13:20:32Z`, sha256 `0deaa33523e80b516e89bb1664d3db49bbcbb1c16cd1726c13191529b0ef43e4`
- `sources/scen-bloombergtechnoz/btz-131390-p1.html`: `https://www.bloombergtechnoz.com/detail-news/131390/airlangga-beber-kabar-soal-bbm-subsidi-2027` retrieved `2026-12-25T13:59:06Z`, sha256 `b4def553a2706e8163f90ba08841c09d3029645eb47ca67539979c27c1f8d5bc`
- `sources/scen-bloombergtechnoz/btz-disclaimer.html`: `https://www.bloombergtechnoz.com/disclaimer` retrieved `2026-12-25T13:29:59Z`, sha256 `8c71e0df712e96bad535fcb22e268fb60fe958ca79483b9df349971a4fad9b82`
- `sources/scen-bloombergtechnoz/btz-pedoman.html`: `https://www.bloombergtechnoz.com/pedoman-media-siber` retrieved `2026-12-25T13:58:12Z`, sha256 `0293f5d0d904e8a0c9bfaf158270d112c7c3b55572f975c4ae7cf9bd216ea092`
- `sources/scen-cnbc/cnbc-20261223.html`: `https://www.cnbcindonesia.com/news/20261223184156-4-796930/harga-bbm-subsidi-naik-di-2027-ini-kata-airlangga` retrieved `2026-12-25T22:44:26Z`, sha256 `ebc856eb84d24d0ad5e1958944fc12d05401561a2c76909493e41d25eca2166b`
- `sources/scen-esdm/esdm-20261218-nataru.html`: `https://www.esdm.go.id/id/media-center/arsip-berita/menteri-bahlil-buka-posko-nataru-pemerintah-jamin-pasokan-energi-dan-stabilitas-harga` retrieved `2026-12-25T14:03:26Z`, sha256 `702cd2ca154a762cf6d8a6e9d024e2bb96626fa1b9cf348a48b14cc0f5333993` (retired duplicate, not quoted; the `pet-esdm` copy is used)
- `sources/scen-esdm/esdm-migas-20220903.html`: `https://migas.esdm.go.id/post/siaran-pers-pengalihan-subsidi-bbm-demi-subsidi-tepat-sasaran-dan-antisipasi-gejolak-minyak-dunia` retrieved `2026-12-25T13:28:51Z`, sha256 `8aed830642a6141a499dd06404ce0bc0948992dc002da5e92e788994f0db0674` (retired duplicate, not quoted; the `pet-esdm` copy is used)
- `sources/scen-indefgti/indefgti-id-our-work.html`: `https://indefgti.or.id/id/our-work` retrieved `2026-12-25T13:21:51Z`, sha256 `fefad2f9f9653bc462ffff885ea305ac0318c1320387e7dece0f739e7efe3ab9`
- `sources/scen-indefgti/indefgti-our-work.html`: `https://indefgti.or.id/our-work` retrieved `2026-12-25T13:21:36Z`, sha256 `5741dd8272bf45f94cf694350cad3c0a3df36bfc1470f2de108b6c36174c9dee`
- `sources/scen-jawapos/jawapos-2612180105.html`: `https://www.jawapos.com/energi/2612180105/bbm-subsidi-berpotensi-naik-30-persen-pada-2027-indef-usul-dilakukan-bertahap` retrieved `2026-12-25T13:20:48Z`, sha256 `efaced643ffa35941d0ece0c2c4cbb810997a231ebaef4272835ea2e4c1b6341`
- `sources/scen-jawapos/jawapos-pedoman.html`: `https://www.jawapos.com/page/pedoman-pemberitaan` retrieved `2026-12-25T13:30:38Z`, sha256 `73b02d8b2ec84edccc3699fd514674c54032f084c3ebb6ed8f513f3ea70263ca`
- `sources/scen-owrite/owrite-20261217.html`: `https://www.owrite.id/ekbis/2026/12/17/demi-menahan-inflasi-harga-pertalite-diusulkan-naik-bertahap-pada-2027` retrieved `2026-12-25T13:22:11Z`, sha256 `a5328f7aaebdc3275465061a9d3842b7bdc991758a82b9617508a285503a84fe`
- `sources/scen-owrite/owrite-pedoman.html`: `https://www.owrite.id/pedoman-media-siber/` retrieved `2026-12-25T13:58:18Z`, sha256 `1a65b599aea434db10e0e80e029fd8e745e79ee5fa11bd0bb391c8e9cbc22c35`
- `sources/scen-worldbank/cc-by-nc-3-igo-deed.html`: `https://creativecommons.org/licenses/by-nc/3.0/igo/` retrieved `2026-12-25T14:02:14Z`, sha256 `0e96cd27f76784eb40a20674c5859fc2b8b729d8f19dc18f43df0151a94e18cc`
- `sources/scen-worldbank/wb-iep-dec2026.pdf`: `https://documents1.worldbank.org/curated/en/099120726162538641/pdf/P518903-1d03942a-19e5-43ac-a8e8-764bb0afeb09.pdf` retrieved `2026-12-25T13:19:13Z`, sha256 `432839965835fea98618c120c177df9ed7f2dc50359ca39f82f5be626a934640`
- `sources/scen-worldbank/wb-okr-item.json`: `https://openknowledge.worldbank.org/server/api/core/items/35d035d5-c10d-4a86-946b-afe1241d6660` retrieved `2026-12-25T13:19:48Z`, sha256 `6bdd548ee28c873addd1a495608d5e3bf067902804fabbce275588fe8e03c79d`

## Appendix. Documents stored more than once

Checked 2026-12-25 over every file under `sources/` and `data/`: identical bytes (sha256), the same canonical or og:url in stored HTML, one URL recorded for two folders in the provenance fragments, and near-identical text copies. No file was deleted. Cite and pin only the canonical copy. Paths are under `sources/`.

| Document | Canonical copy | Retired copies | How they match |
|---|---|---|---|
| Kemenkeu APBN KiTa deck, November 2026 (.pdf, .txt) | `pet-kemenkeu/kemenkeu-apbnkita-202611` | `ctx-kemenkeu/kemenkeu-apbnkita-202611` | same bytes |
| BIS terms of permitted use (.html, .txt) | `cpi-bis-docs/data_bis_help_legal` | `ctx-bis/bis-terms` | same bytes |
| Bank Indonesia home page (.html, .txt) | `ctx-bi/bi-home-20261225` | `cpi-bi-docs/bi_home_id` | same bytes |
| World Bank Indonesia Economic Prospects, December 2026 (.pdf, .txt) | `scen-worldbank/wb-iep-dec2026` | `ctx-worldbank/wb-iep-dec2026` | same bytes |
| OWRITE, 17 December 2026 (.html, .txt) | `scen-owrite/owrite-20261217` | `pet-news/owrite-20261217` | same bytes |
| ESDM release, 18 December 2026 (.html, .txt) | `pet-esdm/esdm-20261218-nataru` | `scen-esdm/esdm-20261218-nataru`, `en-esdm-tariff/esdm_20261218` | same URL, different bytes |
| ESDM release, fuel prices from 1 April 2016 (.html, .txt) | `pet-esdm/esdm-20160401-bbm` | `en-esdm-other/esdm-fuel-20160401` | same URL, different bytes |
| ESDM release, 3 September 2022 price rise (.html, .txt) | `pet-esdm/esdm-20220903-price-rise` | `en-esdm-other/esdm-fuel-20220903` | same URL, different bytes |
| IMF WEO October 2026 chapter 1 digest | `ctx-imf/imf-weo-202610-ch1-markdown.txt` | `ctx-imf/imf-weo-202610-ch1-markdown.md` | original and its text copy, same bytes; the digest is not quoted |
| IPB article extract | `ctx-ipb/ipb-20260924-id.parallel-extract.txt` | `ctx-ipb/ipb-20260924-id.parallel-extract.md` | original and its text copy |

### Retired paths still named on purpose

`scenarios.md` sections 9 and 11, `petrol.md` section on stored originals and `context.md` (retired files) name some retired copies to say they are not to be pinned or are kept on disk. They are records, not citations.

### Looked alike, not treated as duplicates

- `scen-esdm/esdm-migas-20220903` is the Ditjen Migas page carrying the 3 September 2022 statement: a different URL from the ESDM release. It is not quoted.
- `en-pln/pln-ta-2016-03.txt` and `pln-ta-2026-q4.txt` are identical near-empty text copies of two different scanned documents.
- The two files in `ilo-no-2025/` are identical empty responses to two different queries.
- The Bloomberg Technoz `-p1` and `-p2` files are two pages of one article.
- The dated `bbk-*` files in `pet-pertamina` and `pet-pertamina-checks` share a site URL but are different snapshots.
- The HEESI 2025 PDF is stored once, in `en-heesi-2025/`.
