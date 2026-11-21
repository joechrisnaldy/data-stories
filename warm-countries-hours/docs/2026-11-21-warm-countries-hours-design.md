# Post 33 design (revision 1): do people in warm countries really chill?

Working title: "Do People in Warm Countries Really Chill? I Counted the Hours" (the owner chose the direction, "Do they
really chill?"; the final wording is set at drafting and must hold whatever the hours test shows). Post folder:
`warm-countries-hours/`. Slug: built from the final title at drafting.

Revision 1 follows one adversarial read of the first version (the owner chose a single-reader check while weekly
usage was above the limit for multi-agent runs). It adds a fourth part to the split (the working-age share), a
population-weighted temperature check, a rule for pandemic years, the pre-stated meaning of each result of the hours
test, the check on annual leave in the hours measure, and the name GDP per hour worked.

## Intent and the why

A common answer to "why are warm countries poorer?" is that warmth makes life easy, so people work less. The owner
does not believe it, and points to a paradox: if heat made people take it easy, cold should make them work harder,
yet in the owner's view winter slows people down. The post tests the belief directly. If warmth made people chill,
people in warmer countries would work fewer hours. The post counts the hours, then shows where the income gap between
warm and cold countries actually sits.

The prompt was Tomas Pueyo's essay "Why Warm Countries Are Poorer" (Uncharted Territories, 29 September 2025). Its
own thesis is not the popular belief: in his follow-up (1 October 2025) he states it as mountains being the most
underrated factor (people in the tropics live in cooler highlands, which brings high trading costs and conflict),
with heat and moisture holding back the lowlands. The post states his thesis fairly in one paragraph and says why it
tests the popular belief instead. Neither the essay nor the follow-up is quoted beyond a short phrase.

## Decisions the owner made

The chosen option labels, verbatim; the descriptions the owner saw are in the private brainstorm record.
1. Thesis: "They don't chill: test hours (Recommended)"
2. Hook: "Your winter paradox (Recommended)"
3. Reader: "Anyone who's heard 'hot = lazy' (Recommended)"
4. Voice: "First-person view, no personal story (Recommended)"
5. Framing: "Pueyo fairly, Indonesia marked (Recommended)"
6. Scope: "Hours, then output per hour (Recommended)"
7. Title: "Do they really chill? (Recommended)"
8. Approach: "Survey hours + own split (Recommended)"
9. Design check: "I check it myself now (Recommended)"

## Goals, non-goals, anti-goals

Goals:
- Show the familiar pattern with the post's own data: GDP per person against average temperature.
- Test the belief: weekly hours actually worked per employed person against average temperature, using hours
  observed in national labour force surveys.
- Split the gap in GDP per person between warm and cold countries into four parts that add up exactly: the
  working-age share of the population, the share of working-age people who are employed, annual hours per employed
  person, and GDP per hour worked.
- State Pueyo's actual thesis fairly; mark Indonesia on the charts, with one line in the text.

Non-goals:
- Why GDP per hour worked differs (capital, technology, energy, health, institutions): the post may name candidates
  from cited research but tests none of them.
- Race and IQ claims (out entirely); colonial institutions (out; Post 25, "The Map Used to Run the Other Way", does not treat them, so it
  gets no link); future climate change; a test of Pueyo's mountains; seasonal or within-country effects; research on heat
  and work capacity.

Anti-goals:
- Presenting the popular belief as Pueyo's thesis.
- A causal claim from the cross-country pattern (for example "heat lowers output per hour"): the data show what goes
  together.
- Framing any group as lazy or industrious; hours worked are a measure of time at work, not of effort or worth.
- Modelled hours presented as observed, or any figure typed by hand.

## Constraints

- The blog pipeline (`/data-story`) and the shared gate: placeholders for every figure, stored and quoted sources,
  the claims register, four charts, roughly 1,500 to 2,000 words, MDX before round 1, two fact-check rounds at most.
- Writing rules: no em or en dashes; APA 7 references; citations verified or omitted.
- Downloaded files are untrusted: each in its own folder, read with `python3 -I`.
- Multi-agent runs wait until weekly usage is back under the owner's limit (the weekly window resets on 23 November).

## Approaches

- A, chosen: observed survey hours and employment from ILOSTAT, GDP per person and population by age from the World
  Bank, country temperatures from CRU; GDP per hour worked computed from them so the split is an identity on the
  post's own numbers. Trade-off: two agencies' figures are combined, and the post says so.
- B, Penn World Table only: one consistent table for hours, jobs and GDP, but its hours coverage leans to richer
  countries, which biases the test toward the answer.
- C, ILO modelled estimates: every country covered, but hours are imputed where no survey exists, so the test would
  partly check the model.

## Analysis plan

Every source fact below is expected, to be confirmed when the document is stored and quoted in
`docs/provenance-audit.md` (step 3), before any analysis.

1. Data:
   - Hours: ILOSTAT, mean weekly hours actually worked per employed person, both sexes, all economic activities,
     from labour force surveys (observed, not modelled). Confirm from the ILO definition whether people absent from
     work in the survey week (for example on leave) count with zero hours, which decides whether annual leave sits
     inside the weekly average; the post says which.
   - Employment: ILOSTAT employment-to-population ratio for the same country and year, from the same kind of source,
     with its age base named.
   - Working-age share: the population at that age base as a share of the total population, from the World Bank
     population data for the same year.
   - GDP per person: World Bank, GDP per capita at purchasing power parity in constant international dollars, same
     year.
   - Temperature: CRU CY (University of East Anglia, country averages from CRU TS), mean annual temperature over a
     stated base period. CRU CY averages over each country's land area, which runs cold for large countries whose
     people live in their warmer parts; the robustness check uses a population-weighted country temperature from an
     openly available published dataset, or, if none is open, reports the results without the largest countries by
     area.
   - Every variable's definition, unit and coverage quoted from its documentation; country identifiers matched by
     code, and every dropped country listed by the build with its reason.
2. One shared sample rule: countries with observed hours, employment, population by age, GDP per person and
   temperature for the same year; the latest year in a stated window, avoiding 2020 and 2021 where another year in
   the window exists. No country is dropped by hand; any exclusion is a stated rule with its list.
3. The pattern: GDP per person against temperature (log scale), with the correlation and n.
4. The hours test: weekly hours against temperature, with the slope, its interval and n. What each result can mean
   is fixed now: if warmer countries work as many hours or more, the data contradict the belief; if they work fewer,
   that alone would not show people chilling, because part-time work, underemployment and the mix of jobs also set
   average hours, and the post would say so. The post states the result whatever its sign.
5. The split: GDP per person = working-age share x employment-to-population ratio x annual hours per employed person
   x GDP per hour worked, where annual hours are weekly hours times a stated number of weeks. Warm and cold groups
   are defined by a stated temperature rule; the gap between their average log GDP per person is the sum of the gaps
   in the four log parts. The weeks factor is the same for every country, so it cancels in the gaps and sets only
   the printed level of GDP per hour worked.
6. Robustness the build emits: another year window; population-weighted against unweighted group averages; the ILO
   modelled hours as a cross-check of coverage; groups defined by another cut; the temperature check in step 1.

What the test cannot answer: why GDP per hour worked differs; work outside what surveys count, and unpaid work; how
hard people work within an hour; regional differences inside a country; humidity and extremes, which an annual
average hides.

## Charts (four)

1. GDP per person against average temperature (log scale), Indonesia marked.
2. Weekly hours worked against average temperature, Indonesia marked.
3. GDP per hour worked against average temperature (log scale), Indonesia marked.
4. The gap between warm and cold countries split into the working-age share, the share employed, hours per worker
   and GDP per hour worked.

## Structure (about 1,500 to 2,000 words)

An opening with the winter paradox, in the owner's voice as the owner's view; Pueyo's actual thesis in one fair
paragraph and why this post tests the popular belief; the familiar pattern; the hours test; where the gap sits; what
an hour yields, left as the open question (no candidates named, none tested); one line on Indonesia; a short close.
References in APA 7.

## Left to the builder

The year window, the warm and cold rule, the weeks-per-year factor, the robustness cuts and the source of the
population-weighted temperature, each stated and emitted by the build; every other choice comes from a quoted source.
