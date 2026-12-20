# Post 34 design (revision 1): they say AI will make new jobs; can the people who lose theirs reach them?

Revision 1 follows one refute-check of draft 1 (`doc-check-1.md`: 1 high, 45 moderate, 22 low) and the owner's three
answers to the points only the owner could settle (decisions 10 to 12). Every source fact in this document is
expected until its defining document is stored and quoted in `docs/provenance-audit.md` (/data-story step 3).

Working title (direction: a question the data answers; rule: AI appears only as the claim the post examines):
"They Say AI Will Make New Jobs. Can the People Who Lose Theirs Reach Them?" The final wording is set at drafting,
must hold whatever the tests show, and no part of the H1 may say AI replaced anyone. Post folder: named at folder
setup (proposed `ai-jobs-ladder/`); this design moves into its `docs/` then. Slug: from the final title.

## Intent and the why

In July 2019, before ChatGPT and Claude existed, the owner wrote a student article for the BINUS statistics
students' association (HIMSTAT), "Apakah Teknologi Sudah Kelewatan?" ("Has technology gone too far?"). It said a
quarter of US jobs had a high chance of being taken by AI, citing Brookings through a Gizmodo article; named
repetitive jobs AI would take, after Kai-Fu Lee (toll-gate attendants, cashiers, telemarketers); and ended
optimistic, with a line it attributes to Kasparov: worry about what machines cannot do, not what they can.

The owner's view now: each technology wave does create new jobs (the owner's image: the farm went from eight workers,
to four with tools, to one running a machine, and perhaps now to none), and the owner agrees with the optimists on
that. But the new jobs ask for more education than the jobs that disappear, so the people replaced "won't easily
catch up". The post tests that claim on US data and shows what happens to displaced workers. The twist (expected,
pending step 5): AI exposure is highest in the occupations that need a bachelor's degree or more, so the schooled
rungs a displaced worker would aim for are the ones AI can most help with or stand in for. Indonesia appears as a
contrast. The close rewrites the 2019 ending. The owner also sees entry-level hiring falling as AI improves; no chart
tests that, so it appears only as an attributed study figure (decision 11) or not at all.

## Decisions the owner made

The chosen option labels, verbatim; the descriptions the owner saw are in `brainstorm.md`.
1. Main claim: "New jobs need more school (Recommended)"
2. The twist: "Make it the twist (Recommended)"
3. Reader: "Anyone told 'AI makes new jobs' (Recommended)"
4. 2019 article: "Open with it, honestly (Recommended)"
5. US/Indonesia: "US test, Indonesia contrast (Recommended)"
6. 4th chart: "What happens to displaced workers (Recommended)"
7. Closing: "Rewrite my 2019 ending (Recommended)"
8. Title: "A question the data answers (Recommended)"
9. Main data: "Observed since 2019 (Recommended)"
10. Twist: "Scope it to exposure (Recommended)"
11. Entry level: "Attributed study only (Recommended)"
12. Title rule: "AI as the claim in question (Recommended)"

## Goals, non-goals, anti-goals

Goals:
- Open with the 2019 article, quoted briefly in the owner's voice; correct its year in passing (it dates Deep Blue's
  win to 1987; the match was in May 1997). Every factual line the opening quotes is checked.
- Grant the optimists their point: total wage and salary employment, May 2019 against the latest year (emitted); at
  most one sentence on the long fall of farm work with a cited figure; at most one sentence on the jobs the 2019
  article named, from the same occupation data. Each is cut if it cannot be bound; the jobs sentence says the data
  show the change, not its cause, and toll-gate attendants are cut if they have no occupation of their own.
- The main test: between May 2019 and the latest year, did the occupations that grew need more schooling for entry
  than the occupations that shrank?
- Displaced workers: how their outcomes differ by schooling and age, against workers who were not displaced.
- The twist: AI exposure by the schooling an occupation needs for entry.
- Indonesia: how its employed people divide by the education they hold, beside the US.
- Close by rewriting the 2019 ending, conditional on the results (step 8).

Non-goals:
- Why any occupation grew or shrank. The window includes the pandemic and other shocks; nothing is attributed to AI.
- Whether exposure means replacement or help: exposure scores estimate tasks AI could speed up, not jobs lost.
- New kinds of work, self-employment, and hiring or job loss inside an occupation: the test sees net change in
  existing wage and salary occupations, so the post says "occupations that grew", never "the new jobs".
- Whether retraining works; forecasts; policy design; advice on what to study; financial advice.

Anti-goals:
- Exposure presented as job loss; the 2019 to latest change presented as AI's doing; any computed relation between
  chart 3's exposure and chart 1's change.
- No sentence in the post's own voice says entry-level hiring fell, or fell because of AI. A study's figure, if
  bound, is reported as its authors' pattern, in their scope, with no causal word.
- The title, close or captions naming AI as the agent of any measured change or displacement.
- Blaming displaced workers, or claiming retraining never works; "cannot" anywhere without a [claims] licence.
- Any figure typed by hand.

## Constraints

- The /data-story pipeline and the shared gate: placeholders for every figure, stored and quoted sources, the claims
  register, four charts, the pipeline's 1,200 to 2,000 words (this post's own target 1,500 to 2,000), the target
  search chosen with `suggest_searches.py` before drafting, `[published]` templates with the draft, the MDX before
  round 1, two fact-check rounds at most. The multi-source scope follows decisions 2, 5 and 6.
- Writing rules: no em or en dashes; APA 7 references; citations verified or omitted.
- Sources: the standing no-fetch list (bps.go.id among them, so Indonesian figures come through ILOSTAT); for BLS
  and Census data, published files only, never api.bls.gov or api.census.gov. Every source's terms of use checked
  and recorded in the rights notes.
- Downloaded files are untrusted: each in its own folder, read with `python3 -I`.
- Multi-agent runs only while usage is under 70 percent of the 5-hour and weekly limits.

## Approaches (the main test's data)

- A, chosen: observed occupation counts, BLS Occupational Employment and Wage Statistics (OEWS), May 2019 and the
  latest May release, joined to BLS's "typical education needed for entry"; checked against BLS's table of the
  schooling workers in each occupation hold. Trade-offs: the May 2019 release uses a mix of 2010 and 2018 codes, so
  matching needs a crosswalk; OEWS changed its estimation method in May 2021 (MB3), and BLS cautions about
  comparisons over time; each OEWS year pools three years of survey panels (all expected).
- B, BLS projections (the latest vintage): simplest, but a forecast resting on BLS's model.
- C, Census survey microdata on the schooling of people in each job: most robust, much heavier; A's second check
  covers most of what it adds.

## Analysis plan

1. Data:
   - OEWS national estimates, May 2019 and the latest May release. Quote BLS on scope (expected: wage and salary
     workers in nonfarm establishments, so farm jobs and the self-employed are outside the test), on comparisons over
     time, on panel pooling and on the MB3 change. Use BLS's MB3 research estimates for May 2019 (expected for 2015 to
     2020) as the start point if they carry the needed occupations; otherwise emit official against MB3 for 2019 as a
     robustness row. Match to 2018 codes with BLS's crosswalk; the build lists every occupation that does not match
     one to one, and the employment in new or merged codes it drops.
   - Typical education needed for entry: BLS Employment Projections assignments (one category per occupation), the
     vintage on 2018 codes, named in the build; BLS's definition quoted.
   - Second check: BLS's table of the educational attainment of workers 25 and older by detailed occupation; share
     with a bachelor's degree or higher.
   - Displaced workers: the Current Population Survey's Displaced Worker Supplement, January 2026 (expected: losses
     in 2023 to 2025; BLS release of August 2026), microdata from the Census Bureau's published files. BLS's
     definitions quoted: displaced (expected: plant closings, insufficient work, abolished positions, not AI
     specifically, said in the text and chart 2's caption), long-tenured, the supplement weight and replicate weights
     from the codebook. BLS's published total, reemployment rate and earnings share reproduced before any breakdown.
   - AI exposure: the occupation-level scores released with Eloundou, Manning, Mishkin and Rock ("GPTs are GPTs"),
     licence checked; human-rated beta as the main measure, alpha and gamma (the paper's zeta) as checks. The paper's
     own table of exposure by entry education is stored and reproduced as a check on the join.
   - The ILO research brief (2026) on what AI exposure indicators show.
   - Indonesia and the US: ILOSTAT employment by education, the latest year both report; ILOSTAT's level definitions
     quoted. Use detailed ISCED levels to draw a bachelor's-or-more line for both if both report them; otherwise the
     caption says the top aggregate level includes short-cycle tertiary and is not BLS's bachelor's line.
   - Entry level: one sentence, only if a published study's figure is verified and stored (candidate: Brynjolfsson,
     Chandar and Chen, 2025, "early-career employment in AI-exposed occupations" per its own definition, publication
     status confirmed); otherwise cut.
   - Farm work: one cited figure from a primary or official historical source; otherwise cut.
   - The opening: the 2019 article (stored copy, APA reference); the Deep Blue date (IBM or the Computer History
     Museum page); the Kasparov line's original source, or the line attributed to the 2019 article only; what
     Brookings estimated (expected: exposure to automation broadly, not to AI alone).
2. Shared sample (one function): occupations in both OEWS years after the crosswalk with an entry assignment. The
   exposure sample is the shared sample with an exposure score; occupations without one are emitted with their
   employment. The build emits totals, every exclusion and its reason.
3. The main test. An occupation grew or shrank by any net change. Deciding measure: the share needing a bachelor's
   degree or more for entry, among jobs added in growing occupations against among jobs lost in shrinking ones
   (weighted by net change). Readings fixed now: higher for jobs added supports the claim; equal or lower does not,
   and the post says so and narrows the claim; a mixed picture across categories is reported as mixed. If any step 7
   variant reverses the comparison, the post reports the claim as depending on that choice and names it. Chart 1
   plots exactly this measure's parts: jobs added and jobs lost, side by side, by entry category.
4. Displaced workers (long-tenured, BLS's headline group). Report employed, unemployed and not in the labour force
   separately. Schooling: the unemployed share among those in the labour force by education, against the same share
   for workers not displaced in the same January file. Age: the same comparison by age group, with ages 25 to 54 for
   any schooling comparison so retirement does not count as failing to catch up. Earnings: BLS's universe (lost a
   full-time wage and salary job, reemployed full time in one, earnings reported), the share earning at least as
   much as before, nominal, said so in the post. Unweighted n per cell with a stated minimum. Readings: less-schooled
   or older displaced workers doing worse than their non-displaced peers is consistent with "won't easily catch up";
   no difference or the reverse is stated; a mixed picture is reported as mixed. The data cannot show who retrained.
5. The twist: employment-weighted and unweighted mean exposure by entry category (weights from the latest OEWS year;
   the O*NET to SOC aggregation rule stated and emitted). Readings: rising to a peak at a bachelor's degree or more
   licenses "highest in jobs that need a bachelor's degree or more"; any other shape is stated as it is.
6. Indonesia: shares of employed people by education level, Indonesia beside the US. It shows the education workers
   hold, not what Indonesian jobs require or Indonesia's exposure to AI.
7. Robustness the build emits: an earlier end year next to the latest, to show how the result depends on the end
   year; the test without the occupations whose employment fell most between May 2019 and May 2020 (rule stated);
   workers' actual schooling in place of the entry assignment; employment level as the weight; alpha and gamma
   exposure in place of beta; official against MB3 2019 if both exist.
8. The close: "the count of jobs works out" is bound to step 1's total employment change and scoped to that window
   and that data; "pays" is bound to step 4's outcomes; "the climb" is the owner's metaphor. If step 3 or step 4 goes
   against the claim, the close says what the data showed instead.

What the post cannot answer: why any change happened; whether exposed jobs will shrink; whether retraining works;
new kinds of work and self-employment; what schooling Indonesian jobs require.

## Charts (four)

1. Jobs added in growing occupations and jobs lost in shrinking ones, May 2019 to the latest year, by the typical
   education needed for entry.
2. Displaced workers against workers not displaced: unemployed share by education (ages 25 to 54), with the earnings
   share; age shown if the cells hold (decided by the build's minimum, stated).
3. AI exposure (tasks AI could speed up) by the typical education needed for entry.
4. Employed people by education held, Indonesia beside the US.

## Structure

The 2019 article, quoted briefly, year corrected; the optimists' point (total employment, the farm and 2019-jobs
sentences if bound); the main test (chart 1); displaced workers (chart 2); the twist (chart 3, the ILO point, the
entry-level sentence if bound); Indonesia (chart 4); the close. References in APA 7.

## Left to the builder

Each stated and emitted by the build: the latest OEWS year and whether MB3 2019 is used; crosswalk handling and how
an OEWS aggregate gets an entry category; the Employment Projections vintage; the earlier end year; the minimum cell
size and age groups; the O*NET to SOC aggregation; the farm figure's source; Indonesia's year and level split. Every
other choice is fixed in this design or comes from a quoted source.
