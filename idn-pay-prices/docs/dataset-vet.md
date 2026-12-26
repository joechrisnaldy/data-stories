# Post 35 dataset vet (step 2), 2026-12-25

Workflow wf_ec141cfc-4cb: five vetters (pay, cpi, rice, energy, scenarios), each followed by a refuting skeptic;
10 of 10 agents returned. The full reports are not in this repository.
Skeptics upheld 85 of 106 rechecks; the rest are folded in below. Figures here are leads for the build, not post
figures.

## Verdicts

| Source | Verdict | Use |
|---|---|---|
| ILOSTAT EAR_EMTA_SEX_NB_A (mean monthly earnings of employees), 1996 to 2024 | GO with caveats | T1, T2 to T4 pay line |
| ILOSTAT EAR_EMTM_SEX_NB_A (median) | GO with caveats, secondary line only | T1 second line; results.json check |
| ILOSTAT EAR_EMTA_SEX_NB_Q (by round, Feb and Aug) | GO, diagnostic only | locating breaks and the 2016 step |
| Bank Indonesia SEKI VIII.1 consumer prices (credited to Badan Pusat Statistik), 1996-01 to 2026-11 | GO with caveats | deflator (chain A), rice-vs-CPI |
| BIS long CPI, Indonesia | GO with caveats, sensitivity check only | printed beside SEKI |
| Bank Indonesia PIHPS rice category, national, traditional markets | GO with caveats, 2018 to 2026 only | T2 |
| WFP national rice average on HDX, 2007-01 to 2020-03 | NO-GO as a post source | no defining document (see below) |
| ESDM HEESI 2025 table 4.4 gasoline | GO with caveats | context; petrol series built from ESDM price releases |
| ESDM HEESI 2025 table 4.4 household electricity | GO with caveats | check line, or main line (owner's choice) |
| ESDM press releases (Pertalite Rp7,650 to Rp10,000 on 3 Sep 2022; Premium prices; 1,300 VA tariff Rp1,444.70) | GO | T3, T4 |
| World Bank, Indonesia Economic Prospects, Dec 2026 | GO with caveats | T4 rice scenario |
| Bloomberg Technoz (16, 19 Dec 2026), JawaPos (18 Dec), OWRITE (17 Dec) | GO with caveats, secondary | T4 fuel scenario credit |
| Primary Indef release on 2027 fuel | NO-GO, none found | |
| Kemenkeu APBN KiTa decks (Nov, Dec 2026); KEM-PPKF 2027 | GO with caveats | context; tariff direction (printed p. 109) |
| IPB (24 Sep 2026) rice peak timing | GO with caveats (third-party extract stored; origin 504) | carousel error note only |
| HEESI 2016 and 2010 editions; statsindo.com; Pertamina price pages | NO-GO | not used |

## What the vet found that changes the build

1. Pay is net (after compulsory contributions and income tax), main job only, employees only (47.0% of the employed
   in 2024). The ILOSTAT label says gross; the Sakernas question asks net. The post says net only as far as the stored
   survey records document it (rounds from 2004 to August 2016; none stored for 2017 to 2024).
2. An unflagged step in 2016 and 2017: mean pay rose 16.1% between the February and August 2016 rounds and 23.2%
   from February 2016 to February 2017; it never reverts. It coincides with the SAK16 questionnaire redesign
   (February 2016). Treat 2016 to 2017 as a de facto break. Lead (my computation, BIS deflator): real mean pay was
   +0.7% over 2004 to 2015, +12.9% in 2016, +10.3% in 2017, then -3.5% from 2017 to 2024; the 20-year +21.0% is
   +7.1% without the 2016 step alone. Almost all of the 20-year gain sits on the step.
3. Flagged breaks 2008, 2013, 2021: the 2013 and 2021 annual values pool a pre-break February round with a
   post-break August round. ILOSTAT gives no cause. The ILO-to-BPS mean ratio holds at 0.89 to 0.91 across the 2021
   flag, so 2021 shows no visible level shift. Segments for within-segment changes: 2004 to 2007 (single rounds,
   reference month undocumented), 2008 to 2012, 2013 to 2015, 2016 to 2020 (or 2017 to 2020), 2021 to 2024.
4. The median is heaped (multiples of Rp100,000 in 2004, 2005, 2007, 2019 to 2021); each 2008 to 2024 annual value is
   reconstructably a weighted average of two round medians. Secondary line only; never lead with a median change
   that starts or ends on a heaped year or crosses 2015 to 2016.
5. No 2025 pay in ILOSTAT (December 2026 release). Pay ends 2024.
6. CPI: SEKI chain A (month-on-month link across the rebasings of Jan 2004, Jun 2008, Jan 2014, Jan 2020, Jan 2024)
   reproduces BPS's published monthly changes in 297 of 298 months (May 2013 is a typo in SEKI: -0.3 for -0.03).
   BIS reproduces BPS's published year-on-year rates better in 2014 and 2024. Over 2004 to 2024 the choice moves
   cumulative CPI between +179.0% and +183.6%, about 2 points on the 20-year real pay change. Rule: the build uses
   chain A and prints chain B and BIS beside every real-pay lead; a lead whose sign or rounded value flips under
   either is not stated as a figure. 2026 annual comparisons use January to November against January to November.
7. Rice: PIHPS start-up coverage in 2017 (3 to 19 provinces from March to June) makes 2017 unusable; use 2018 on.
   The hidden monthly report (type 3) has month values the daily data cannot explain (Nov 2021, Apr 2020) and
   includes holiday days reported by few provinces. Rule: annual averages from the daily national series on days
   with 30 or more provinces reporting, cross-checked against type 3. Lead: a month's mean pay bought 209.6 kg of
   rice in 2018 and 186.3 kg in 2024 (-11.1%); within 2021 to 2024, -12.9%.
8. WFP national rice (2007 to March 2020) has no defining document: unknown source, qualities and aggregation; it
   sits above every PIHPS quality, Super included, in 35 of 36 overlap months; all eleven WFP national series stop in
   March 2020. The data-story rule (no characterising a variable without its definition quoted) rules it out. A
   splice would rest on an untestable ratio, and a direct join flips the 2007 to 2024 sign. Without it, ip-2 covers
   2018 to 2024, short of decision 1's 10 to 20 years (owner's call below).
9. Petrol: HEESI's gasoline column is Premium RON 88 (the outside Jawa-Madura-Bali price) through 2021 and
   Pertalite's year-end Rp10,000 for 2022 (the time-weighted 2022 average is Rp8,418.7). RON 88's share of RON 88
   plus RON 90 sales fell from 98.7% (2015) to 46.3% (2017) and 12.9% (2021): from 2017 Pertalite outsold it, and most of those two grades' buyers paid the
   Pertalite price, about 18% above Premium. My call (a definition, not a change to what the post asks): ip-3's
   petrol line is the best-selling petrol each year by HEESI's sales, priced from ESDM or Pertamina
   releases stored at step 3; if Pertalite's 2017 to 2021 price cannot be sourced, the line is HEESI as published
   with the RON 88 to RON 90 switch marked and 2022 at the time-weighted average.
10. Electricity: HEESI's household figure equals PLN's average household revenue per kWh (10 of 10 years match a
    secondary PLN table); it averages all tariff classes and moves with subsidy policy (2017 +25.2% from removing the
    subsidy for about 19 million 900 VA households, ESDM release; 2020 to 2021 COVID relief; the January to February
    2025 50% discount). The non-subsidised 1,300 to 2,200 VA tariff has stood at Rp1,444.70 per kWh since Q4 2020 (Permen
    ESDM 7 of 2024 states the level; the quarterly ESDM releases mostly state only that it is unchanged); the full
    quarterly history was stored at the gap fill (below).
11. Scenarios: the Rp2,000 Pertalite rise first appears as a government option (Reuters via Bloomberg Technoz, 15 Dec
    2026, up to 30%); the two-step Rp1,000 plus Rp1,000 plan is the Indef GTI expert's proposal (OWRITE 17 Dec,
    earliest). Indef's about-4% inflation estimate assumes Rp2,000 on both Pertalite and Solar. Under the two-step
    plan the 2027 average Pertalite price is Rp11,750 (+17.5%; a month's pay buys 14.9% fewer litres) against +20%
    at once (16.7% fewer); T4 states which basis. ESDM (18 Dec 2026) says no fuel, LPG or tariff rise until 31
    December 2026; no 2027 decision found. The World Bank's +15 to 20% rice rise is an indicative what-if (Box A.3),
    with the poverty line unstated. Corrected at step 3: the 'less than 0.1' point inflation effect belongs to the
    Bank's El Nino macro scenario, not to the rice what-if; and the 'up to 30%' option is for subsidised fuel
    generally, so it is never attached to Pertalite.

## Terms

- ILOSTAT: ILO datasets and metadata under CC BY 4.0 as of 3 May 2023 (ILO rights page); credit the ILO. The
  ILOSTAT terms page sits behind a bot challenge and was not read.
- Bank Indonesia (SEKI, PIHPS): no licence; PIHPS says "Semua Hak Dilindungi"; BI regulation requires citing BI.
  Precedent (Post 27): data files are not committed, each is frozen by its SHA-256 and checked before reading;
  derived figures are published with credit. Same here; no `restricted_inputs` needed on that precedent.
- BIS: data.bis.org terms (attribution).
- ESDM, Kemenkeu, news outlets, IPB: no reuse licence found; quote briefly with attribution, publish derived figures
  with credit, never commit their raw files. Databoks pages stay in scratch (its terms bar archival storage).
- World Bank IEP: CC BY-NC 3.0 IGO; the blog is non-commercial; quote, do not mirror the PDF.
- Dynamic HTML pages do not hash reproducibly; provenance hashes the extracted article text.

## Owner's calls at this checkpoint

A. Rice window (item 8): PIHPS 2018 to 2024 only, or one more search for a documented long national rice series
   (for example FAO's food price monitoring, which names its source) before falling back to PIHPS only.
B. Electricity line (item 10): the 1,300 to 2,200 VA tariff from ESDM's quarterly releases, or HEESI's all-household
   average.
C. Dataset go or no-go.

## Owner's answers (2026-12-25)

A. "Search once more first (Recommended)": one more search for a documented national rice series back to about
   2007; if none passes the vet, ip-2 covers 2018 to 2024 and the post says so.
B. "The 1,300 to 2,200 VA tariff (Recommended)": ip-3's electricity line is the non-subsidised 1,300 to 2,200 VA
   tariff from ESDM's quarterly releases; HEESI's all-household average goes in results.json as a check.
C. "Go (Recommended)": sources and rules approved.

## Gap fill (workflow wf_bb637927-198, 6 of 6 agents; reports in scratchpad/post35-gap/<gap>/report.md)

- Rice, long: FAO GIEWS FPMA "Indonesia, National Average, Rice, Retail, IDR/Kg", source Badan Pusat Statistik;
  FAO's note: "National average price through December 2022 is based on the average retail price in 90 districts."
  February 2008 to date; a basis break in January 2023 (rice -16.99%, wheat flour +18.82% the same month), so used
  2008 to 2022 only. Same series as WFP's (141 of 145 months identical). About 19.5% above PIHPS's category (ratio
  0.83677 over 2018 to 2022, spread 0.28%). Licence: FAO's catalog lists CC BY-NC-SA 4.0 (FAO DB terms default to
  CC BY 4.0 unless the metadata says otherwise). Leads: kg a month's mean pay buys, FPMA only, 2008 to 2022 +5.5%;
  PIHPS 2022 to 2024 -17.2% (224.9 to 186.3).
- Tariff 1,300 VA: 48 quarters 2015Q1 to 2026Q4 from ESDM releases, Permen ESDM regulations and PLN determinations
  (Wayback); Rp1,444.70 from 2020Q4 (the 2015 and 2016 levels are documented only by PLN
  and are not printed); corrected at step 3: of 48
  stored quarters, 12 state the tariff and 36 rest on 'unchanged' or 'tetap' statements (the gap report's 'six' was
  wrong), and the Q1 and Q2 2026 releases do not print Rp1,444.70 (Permen ESDM 7 of 2024 states the level); 2025Q1 50% discount (January and February usage); 2027Q1 not announced as of 25 Dec 2026
  (recheck after 31 Dec). PLN's 2015 terms require consent to publish its material: use ESDM releases and
  regulations as the quoted sources, PLN tables only as corroboration.
- Petrol: 32 dated price rows, Premium RON 88 (JMB and outside) and Pertalite RON 90 (DKI tier until 2021, national
  from 1 Jan 2022), 2015 to Dec 2026; HEESI 2025 sales shares by year. Gaps: Pertalite 2015 to early 2016 steps
  (2016 DKI average bounded 7,093.7 to 7,138.0) and the 2017 average (7,453.6 to 7,463.7). Kemenkeu's JDIH terms
  require permission for commercial use; the blog is non-commercial.

## Owner's answer (2026-12-25)

D. Rice chart: "Two lines, no splice (Recommended)". FAO 2008 to 2022 and PIHPS 2018 to 2024 on one chart, each
   changing only within itself; the caption carries the FAO credit and CC BY-NC-SA 4.0.

E. Carousel: "I'll save the screenshots (Recommended)".
F. PLN months: "Use them in the maths only (Recommended)": the 2015 and 2016 monthly 1,300 VA tariffs documented
   only by PLN feed the kWh-per-pay computation, credited to PLN in the data notes; no PLN-only tariff is printed and
   no PLN sheet or image is reproduced.
