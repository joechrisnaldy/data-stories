# Post 34 dataset vet (step 2), 2026-12-17

Two runs: a scout (wf_c0f4179e-200, five groups, one resumed after a network error) and a refute-framed verification
(wf_d4ffdf2d-ea3, six agents, 0 errors). Every checked scout claim reproduced (oews 15, ep 6, dws 9, ai 15, misc 7
CONFIRMED). The join agent refuted two premises in the favourable direction (no aggregate mapping needed for the
education join; exposure coverage stated). Reports: scratchpad `post34-reports/*.md`; verdicts:
scratchpad `post34-verify-results.json`; scripts and outputs: scratchpad `post34-verify/verify-*/`. All bls.gov,
ilostat.ilo.org and usda.gov files are Wayback `id_` captures of the official URLs (the live hosts return 403 to
scripts); re-download into the post's `sources/` at folder setup and compare hashes where a live copy can be had.

## Per source

- OEWS (BLS), public domain. May 2019 (789 detailed, 146,875,480) and May 2025 (830, 155,495,730), the latest
  release. 758 codes identical in both (139.5M and 145.9M jobs); 31 only-2019 (7.35M) and 72 only-2025 (9.58M);
  Legislators absent in 2025. MB3 May 2019 research file exists with the identical code set (146,939,100). Quotes
  verified: scope (nonfarm wage and salary, no self-employed), "does not encourage the use of OEWS data for time-series
  analysis", six panels over three years, the May 2021 MB3 switch. Do not use the MB3 PDF's "directly comparable" line
  to wave away the break. PRSE means sampling error in 2019 and model error in 2025. Toll collectors sit inside
  Cashiers (41-2011) per the SOC direct match title file.
- EP education (BLS, 2025 matrix, released 2026-08-27), public domain. Table 5.4: 831 occupations, all assigned; joins
  all 758 shared OEWS codes by exact code (100 percent of employment). The definition quote contains an em dash:
  quote only the clause after it. Table 5.3 attainment (ACS 2023 to 2024): 454 rows share a distribution with
  another occupation.
- DWS January 2026 (Census microdata, BLS release USDL-26-1423), public domain / Census citation. Reproduces BLS
  within 0.3 percent; Table 7 earnings reproduce exactly only with the PRFTLF full-time rule and the ratio <= 0.8 band
  rule (hard-code and assert). Long-tenured n=752; ages 25 to 54 n=460 (120 / 117 / 223 by high school or less /
  some college or associate / bachelor's or more); unemployed records 15 / 12 / 50. Comparison group PRDISPWK=0 is
  "not displaced in 2023 to 2025", all tenures (n=27,897 at 25 to 54). Replicate weights present (repwgt1 to 160).
- Eloundou et al. exposure: repo MIT (occ_level.csv added 2025-10-03; core tasks weighted 2), Table 10 in arXiv v5
  (PDF p. 27) by typical entry education; H and M are not defined in the paper (human and GPT-4 is an inference).
  Do not present occ_level-derived group means as Table 10. Join: 708 of 758 codes scored (93.0 / 92.1 percent of
  2019 / 2025 employment); 9 left-out aggregates recoverable from the hybrid file's parts.
- ILO brief (2026, DOI 10.54394/00033279), CC BY 4.0; its title and the quote contain en dashes (paraphrase or trim).
- Canaries (Brynjolfsson, Chandar and Chen), working paper revised 2026-08-12: the 13 percent (Aug 2025,
  firm-controlled) and 19 percent (current, below the trend of less-exposed peers) are different measures; never
  "grew from 13 to 19". Current version calls it descriptive; firm-controlled estimate is about 7 to 11 log points.
- ILOSTAT (CC BY 4.0), 2024 both countries; Advanced includes ISCED 5; ISCED 6 and above gives the bachelor's line.
  Indonesia's "less than basic" is mostly ISCED 0 (labelled early childhood education), not "no schooling".
- USDA ERS EIB-3 (public domain): 41 percent of the workforce in 1900, 1.9 percent of the employed labour force in
  2000, different denominators; phrase loosely.
- Brookings 2019: about 25 percent of US employment at high exposure to automation (not AI); terms allow quoting with
  citation only.
- Deep Blue: IBM (May 1997) and the Computer History Museum (May 11); Kasparov lines verbatim from TED 2017 (the 2019
  article paraphrases them).

## Seen before analysis (disclosed to the owner)

The verifier's unweighted counts for the displaced-worker chart show the unemployed share among displaced
bachelor's-or-more workers (50 of 212 in the labour force) is not lower than among the less schooled (15 of 106; 12
of 107). These are unweighted counts, not the weighted result, and design step 4's measure and readings were fixed
before they were seen; they stay unchanged.
