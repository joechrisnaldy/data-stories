# Post 35 design (revision 1, approved 2026-12-25): the math isn't mathing; has Indonesian pay kept up with prices?

Revision 1 follows one refute-check of draft 1 (`doc-check-1.json`: 9 high, 36 moderate, 16 low; the changes are
listed at the end). Two points only the owner could settle, OPEN A and B, were settled on 2026-12-25 (decisions 10
to 12); the design is approved. Every source fact in this document is provisional until its defining
document is stored and quoted in `docs/provenance-audit.md` (/data-story step 3). The figures below come from the
2026-12-25 recon (`recon-summary.md` in this folder) and are leads, not post figures: the post states only what the
build script computes from downloaded files or what a stored, quoted source says.

Working title (direction: the owner's own words, then the question the data answers): "The Math Isn't Mathing.
Has Indonesian Pay Kept Up With Prices?" The final wording is set at drafting and must hold whatever the tests show.
Post folder: named at folder setup (proposed `idn-pay-prices/`, chart prefix `ip`); this design moves into its
`docs/` then. Slug: from the final title. The title Google shows (`seoTitle`) is chosen from search suggestions at
drafting (/data-story step 6).

## Intent and the why

A TikTok carousel (ten slides titled "10 Prediksi Ekonomi 2027 yang Akan Terasa di Dompet Kelas
Menengah", data stated as of 24 December 2026) makes eight predictions for the middle-class wallet in 2027: Pertalite
to Rp12,000, an electricity tariff adjustment, rice under El Nino, the rupiah, inflation, the BI-Rate, MSCI and the
job market, and a global shock. The owner plans to go home to Indonesia and build a family there; their family and
friends live there now. The owner's words: "Heading to 2027, it's worrying more for me instead of hoping. I tried to be
realistic, but the math is not mathing." The post tests that worry with data: has the pay of Indonesian employees
kept up with the prices they pay, above all rice, fuel and electricity, and what would 2027's credited scenarios do
to a month's pay? The owner's line goes in the opening paragraph, right after their stake: "My heart always wants to
go home, but my brain keeps saying no." The rest of the post is the brain doing the math.

Provisional thesis (set by the tests, not before them): the math is partly not mathing; pay has beaten prices over
two decades on average, but by little, unevenly across survey segments, and perhaps not on rice; and the 2027
scenarios on the essentials are larger than a typical year's pay rise. Fallbacks: if pay kept up with all three
essentials, the thesis becomes "the trend is not the problem; the next shock is"; if it fell behind on all three,
"the math is not mathing, and the data agrees".

## Decisions the owner made (2026-12-25, AskUserQuestion; labels verbatim, records as STATUS.md has them)

1. Question: "Does pay keep up with prices? (Recommended)". STATUS: "wages vs rice, fuel, electricity prices over
   10 to 20 years, then 2027's predicted shocks on a middle-class budget."
2. Opening: "Open with the carousel (Recommended)". STATUS: "carousel first, [the owner's] stake (going home to build a
   family) in the second sentence."
3. 2027: "History tests it, 2027 as scenarios (Recommended)". STATUS: "10 to 20 years of pay vs prices is the
   evidence; carousel 2027 numbers that survive the check go on a household budget as labelled scenarios credited
   to their makers; no forecast of our own."
4. Personal: "Going home, family, friends (Recommended)". No city, no salary, no household numbers of the owner's.
5. Close: "A verdict, then what I'll watch (Recommended)". A plain verdict on whether pay kept up and for which
   costs, then the two or three numbers the owner will watch in 2027. No financial advice.
6. Title: "Your words: the math (Recommended)".
7. Whose pay: "Average and median pay (Recommended)". Both ILOSTAT lines; employees only (ILOSTAT's employee category, not the
   self-employed; how the ILO maps Sakernas status codes, casual workers included, is undocumented), and the post
   says so.
8. Approach: "A. Pay-versus-prices ladder (Recommended)", whose option text read: "Real pay 2004 to 2024, rice a
   month's pay buys, past fuel hikes and inflation, then 2027 scenarios against typical real pay growth."
9. Added by the owner after question 6: a line like "The hearts want always to go home, but the brain keep saying
   No" (the owner's words); placed in the opening paragraph right after their stake, worded as above (my call; they see it
   at the Word review).

10. OPEN A: "A month's pay as the budget (Recommended)". T4 as written below.
11. OPEN B: "Petrol and electricity per pay (Recommended)". T3 as written below; the fuel-hike test is dropped
    and the post links to Post 27 for that history.
12. Checkpoint: "Approve, go to the dataset (Recommended)". Angle and provisional thesis approved.

OPEN A (decision 3 against decision 8 and the data). Decision 3 puts the 2027 scenarios on a household budget;
decision 8's text set them against typical real pay growth. No allowed source gives household spending weights
(Statistics Indonesia's site is on the no-fetch list; the one weight the recon found, Pertalite at 4.4% of the CPI,
is a news report of Bank Indonesia), and only the fuel scenario has a published inflation figure. My
recommendation: the household budget is a month's employee pay, and each credited scenario is shown as what it does
to what that month's pay buys (T4 below). No weights and no forecast of our own are needed.

OPEN B (decision 8 against Post 27 and decision 1). Decision 8's ladder includes "past fuel hikes and inflation".
Post 27 (`msci-fear-chain/`) already charted inflation around past fuel price rises (`mf-3-prices.png`, with the
2005, 2013 and 2014 regulations stored), and draft 1 had no test of pay against fuel or electricity, which decision
1 names. My recommendation: replace the fuel-hike test with petrol and household electricity a month's pay buys
(T3 below), and link to Post 27 for the fuel-hike history.

## Goals, non-goals, anti-goals

- Goal: one question answered with four charts, from the long view (20 years of real pay) through the three
  essentials (rice, fuel, electricity) to the next shock (2027 scenarios), honest whichever way it comes out.
- Non-goals: forecasting 2027; rating the carousel's eight predictions (my scope call, no owner decision covers
  it); the overlap Post 27 already covers (stocks, the rupiah, foreign money, prices around rupiah slides and fuel
  hikes, savings, loans; the rupiah and the BI-Rate appear at most as one line each, linking to Post 27); savings and
  pensions (Post 28 `jht-401k/`). Post 27 left food untested ("no consistent food price series runs back far
  enough"); rice is new ground here.
- Anti-goals: a doom post that confirms the worry by picking scary windows (no peak-to-latest leads); a reassurance
  post that hides any fall the tests find; a take-down of the carousel's author (quoted fairly, never mocked);
  financial advice of any kind.

## The question and the tests

Has the monthly pay of Indonesian employees kept up with consumer prices, and with rice, fuel and electricity; and
what would the 2027 scenarios that survive the check do to what a month's pay buys? Pay data end in 2024; prices
for 2025 and 2026 are shown without matching pay, and the post says so.

- T1, real pay: mean and median monthly earnings of employees (ILOSTAT, from Sakernas), deflated by the annual
  average consumer price index. ILOSTAT flags methodology breaks in 2008, 2013 and 2021 ("Break in series:
  Methodology revised"); the CPI was rebased or widened in June 2008, January 2014, January 2020 and January 2024
  (SEKI footnotes). Step 2 found an unflagged step in 2016 and 2017 that coincides with the SAK16 questionnaire
  redesign; it is treated as a break (dataset-vet item 2). The build reports changes within the unbroken segments
  2004 to 2007, 2008 to 2012, 2013 to 2015, 2017 to 2020 and 2021 to 2024 (2016 is a transition year: its annual
  value pools a round before the step with one after it), and any change across a break names the break beside it. Recon leads: real mean +21.0% over
  2004 to 2024 (across the 2008, 2013 and 2021 breaks); 2019 to 2024 mean -3.6%, median +0.5% (both across the
  2021 break); within 2021 to 2024, real mean +3.0% and real median +4.1% (doc-check recomputation from the scout
  files). The median is heaped at round reported values (Rp2,000,000 in 2019, 2020 and 2021; Rp700,000 in 2004 and
  2005) and jumps 31.7% in nominal terms from 2015 to 2016 with no break flag; the build prints the flat runs and
  that jump, and no median change is led with when its base is a heaped value.
- T2, rice: kilograms of rice a month's pay buys, as two unspliced lines (owner's answer D): FAO GIEWS FPMA's
  national average retail rice price (source Badan Pusat Statistik, 90 districts), 2008 to 2022, and Bank
  Indonesia's PIHPS rice category ("Beras", national row "Semua Provinsi", traditional markets), 2018 to 2024 from
  daily data on days with 30 or more provinces reporting. Each line's change is reported only within itself; the
  WFP series is not used (no defining document), and FPMA is not used after 2022 (a basis break in January 2023). Recon leads (mean pay, PIHPS only): 214.5 kg (2017, ten
  months), 209.6, 220.4, 215.9, 214.0, 224.9 (2022, the series peak), 202.5, and 186.3 kg (2024). Rice against all
  prices: +38.1% for rice (January 2018 to November 2026) against +26.6% CPI.
- T3, petrol and electricity (decision 11): litres of petrol and kilowatt-hours of household electricity a
  month's pay buys, 2015 to 2024, from ESDM's Handbook of Energy and Economic Statistics of Indonesia 2025, table
  4.4 (opened in the recon: annual prices per barrel of oil equivalent; gasoline is RON 88 before 2022 and RON 90
  from 2022, a switch the chart marks; household electricity is an average over all tariff classes, subsidised
  ones included). Revised at steps 2 and 3 (owner's answers B and F, my call on petrol): the electricity line is the
  non-subsidised R-1/TR 1,300 VA tariff, quarter by quarter (ESDM releases and Permen ESDM 7 of 2024; the 2015 and
  2016 monthly values documented only by PLN feed the computation and are never printed); the petrol line is the
  best-selling petrol each year by HEESI's sales (never "most petrol": in 2017 Pertalite led with under half of the
  four grades HEESI lists; Premium RON 88 at the government price outside
  Jawa-Madura-Bali, which reproduces HEESI's 2016 figure, through 2016; Pertalite RON 90 at the DKI Jakarta price, the
  lowest tier, from 2017; one national price from 2022), time-weighted over each year's dated price changes. HEESI's
  table 4.4 lines go in results.json as checks.
- T4, 2027 on a month's pay (decision 10): for each credited scenario, the percentage fewer units a month's
  pay would buy if the scenario happened and pay did not change, set beside the typical year's nominal pay rise.
  "Typical" is the median of year-on-year changes in nominal mean pay within the unbroken segments of 2004 to 2024;
  the build prints it per segment and for the median line, so the reader sees the range. The scenarios that survive:
  - Pertalite from Rp10,000 to Rp12,000 (+20%): proposed in two Rp1,000 steps, January and April 2027, by Andry
    Satrio Nugroho of Indef GTI (Bloomberg Technoz, 19 December 2026; SECONDARY_ONLY, no Indef release found).
  - Rice +15% to +20%: the World Bank's simulated rice price rise (Indonesia Economic Prospects, December 2026),
    benchmarked on the 2023 El Nino; the Bank gives poverty effects, not inflation.
  - Inflation context only, not charted: Indef's estimate that a one-time Rp2,000 rise would lift inflation from
    3.01% to about 4% (JawaPos, 18 December 2026, SECONDARY_ONLY); the slide's 4.5% has no source found.
  - Prose only: the electricity tariff adjustment (policy direction in KEM-PPKF 2027, no amount decided), the
    rupiah and BI-Rate scenarios (no published pass-through to prices in the recon), and the IMF downside scenario
    (global, not Indonesian prices).

## Data (opened in the recon unless marked; terms confirmed at step 2)

1. ILOSTAT EAR_EMTA_SEX_NB_A (mean) and EAR_EMTM_SEX_NB_A (median), Indonesia, annual 1996 to 2024.
2. Bank Indonesia SEKI table VIII.1 (consumer prices; it credits Badan Pusat Statistik) as the primary CPI; the BIS
   long CPI series as the long annual deflator only where SEKI's sheets do not reach, checked against SEKI on their
   overlap. BIS monthly changes do not reproduce Statistics Indonesia's published ones (July 2013: BIS 3.02, SEKI
   3.29), so no monthly change is quoted from BIS.
3. Bank Indonesia PIHPS rice category, national, monthly, March 2017 to December 2026 (December partial). A single
   rice quality would be a new download.
4. Replaced at step 2: FAO GIEWS FPMA national average retail rice (source Badan Pusat Statistik), 2008 to 2022
   (owner's answers A and D). The WFP series on HDX is not used: no document defines it.
5. ESDM HEESI 2025, table 4.4 (PDF text): gasoline and household electricity prices, 2015 to 2025.
6. Scenario sources, stored at step 3: the carousel screenshots; Kemenkeu's APBN KiTa deck (13 November 2026) and
   KEM-PPKF 2027; the World Bank's Indonesia Economic Prospects (December 2026); Bloomberg Technoz (19 December
   2026) and JawaPos (18 December 2026), labelled secondary. A primary Indef release is looked for at step 3; if
   none exists, the fuel scenario stays credited to the expert through the outlet that reported it.
7. Constraint: bps.go.id and the other no-fetch sites are never fetched; Statistics Indonesia figures come through
   Bank Indonesia, ILOSTAT, the BIS or the World Bank, credited to Badan Pusat Statistik where they say so.

## Charts (four)

1. `ip-1`: real mean and median pay, index, 2004 to 2024, the three breaks marked.
2. `ip-2`: kilograms of rice a month's pay buys, FAO 2008 to 2022 and PIHPS 2018 to 2024 as two lines, no splice;
   the caption credits FAO under CC BY-NC-SA 4.0 (owner's answer D).
3. `ip-3`: litres of petrol and kilowatt-hours of household electricity a month's pay buys, 2015 to 2024 (decision 11).
4. `ip-4`: each 2027 scenario's cut to what a month's pay buys, beside the typical year's pay rise (decision 10).

## Constraints

- /data-story rules: no typed numbers, primary sources stored and quoted, APA 7 references, no em or en dashes,
  exactly four charts, the gate before any draft is shown, at most two fact-check rounds.
- Not financial advice; a not-financial-advice line in the post.
- Personal sentences rest only on what the owner said: they plan to return and build a family; their family and
  friends live there; they worry; the heart and brain line; "the math is not mathing".
- Scenarios are credited to their makers as published; the post computes no effect of its own (no CPI weight
  times a price rise). The arithmetic in T4 (fewer units at a higher price) only restates a maker's price change.
- The carousel is quoted briefly with attribution. Its errors are stated only where the post uses that figure:
  slide 2 pairs Rp12,000 (a Rp2,000 rise) with an inflation figure for a Rp2,300 rise; slides 2 and 6 assume
  different fuel rises (20% and 25%); the 4.5% inflation figure has no source found; slide 4's +15 to 25% is a
  think-tank scenario for the peak global rice price, not Indonesian retail prices, and the post uses the World
  Bank's +15 to 20% instead; slide 4's peak "sepanjang 2027" is overstated (the domestic peak is forecast for late
  2026 to about March 2027); the Bank Permata rupiah range is misquoted.

## Left to the builder

- Which pay line the purchasing-power charts (ip-2 to ip-4) use: my call is the mean, because the median is heaped
  at round values; the median version goes in `results.json` and the prose names it where the two disagree.
- Converting HEESI's per-BOE prices to per-litre and per-kWh with a conversion factor from a stored ESDM source.
- The two or three numbers the close names for 2027, from: the Pertalite decision (ESDM or Pertamina), monthly
  inflation (SEKI, credited to Badan Pusat Statistik), the PIHPS rice price, the quarterly electricity tariff
  (ESDM), and the next ILOSTAT pay figure.

## Changes from draft 1 (doc-check-1)

Decision 3 restored to its record ("go on a household budget"); pay against fuel and electricity added (OPEN B);
T4 rebuilt without a rice inflation figure (OPEN A); the fuel proposal and the inflation estimate credited
separately, the secondary sources listed; "viral" dropped; eight predictions, not ten; the full Post 27 overlap;
the no-scorecard choice marked as mine; directionless anti-goal; breaks named on every cross-break lead; segments
and CPI rebasings listed; median heaping; PIHPS is the category series from March 2017; the WFP backup; the rice
lead given over the whole window with 2022 marked as the peak; SEKI over BIS for monthly changes; the builder's
direct-effect option removed; the full list of carousel errors; a provisional thesis, fallbacks and watch numbers.

## Decisions at steps 2 and 3 (owner's answers, 2026-12-25; full record in dataset-vet.md)

- A, rice window: "Search once more first (Recommended)". The search found FAO GIEWS FPMA (2008 onward).
- B, electricity line: "The 1,300 to 2,200 VA tariff (Recommended)".
- C, dataset: "Go (Recommended)".
- D, rice chart: "Two lines, no splice (Recommended)".
- E, carousel: "I'll save the screenshots (Recommended)": the owner saves the ten slides to sources/carousel/; the
  text is read off them by the Mac's text recognition, so carousel figures are quoted from a stored copy.
- F, PLN months: "Use them in the maths only (Recommended)".
- Replaces E and opening decision 2: the owner took the carousel out of the post, because its data are not used. The
  post opens with the owner's own words about scrolling TikTok, and no carousel figure, quote or reference remains.
- Corrections from the step 3 check: the World Bank's "less than 0.1" percentage point inflation effect belongs to
  its El Nino macro scenario, not to the rice what-if; the reported government option of a rise of up to 30
  percent is for subsidised fuel generally, so it is never attached to Pertalite; the quarterly ESDM releases state
  that the 1,300 VA tariff is unchanged (36 of 48 quarters rest on such statements), so the post quotes the
  regulation for its level.

## Corrections from the build review (2026-12-25)

- The 20-year totals are not printed on ip-1: almost all of the rise since 2004 sits in the steps across the survey
  breaks. Over the segments alone real average pay has no clear direction: from 3.4 percent down to 1.5 percent up,
  depending on the price index and on whether the segments open on 2013 and 2021, whose annual values mix rounds from
  before and after the break (results.json `real_pay.mean.within_segments_range`). The post says "roughly flat", never
  "rose" or "fell". The median's fall over the segments is all in 2004 to 2007, on round reported values: not led with.
- The typical raise leaves out every step that touches a break, those from 2013 and 2021 included: 5.0 percent (n = 13),
  3.0 percent since 2017 (n = 5). The version with them is kept as a check.
- Pay since 2017 is stated as a range over the survey rounds, never as one figure: February to February, annual
  averages and August to August differ in size and the August figure changes sign with the price index
  (results.json `real_pay.rounds`).
- Charts 1 to 3 use dotted connectors across every survey break. The petrol line names where its price applied.
- The electricity gain is stated for the 1,300 VA tariff, with the gain at the average price all households pay
  beside it (results.json `energy.heesi_check`).
- Rice outpaced consumer prices only after 2022 (results.json `rice.against_cpi_to_2022`, `against_cpi_since_2022`).
- The 2027 Pertalite average is this post's own arithmetic on the expert's two steps, and is credited so.
