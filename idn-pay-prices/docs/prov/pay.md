# Provenance: pay (ILOSTAT and Sakernas)

Stored 2026-12-25. File hashes and URLs of the data files are in `pay-files.json`.

## 1. What the earnings series are: ILOSTAT indicator descriptions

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

## 2. Who counts as an employee, and their share of employment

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

## 3. Net pay, main job: the Sakernas earnings question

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

## 4. Break flags in 2008, 2013 and 2021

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

## 5. The annual value pools the February and August rounds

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

## 6. The unflagged step in 2016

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

## 7. No 2025 pay value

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

## 7b. Statistics Indonesia's own averages after 2024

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

## 8. What is not published or not found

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

## 9. Reuse terms and credit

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
