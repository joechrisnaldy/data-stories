# I Told the AI Never to Give Advice

An essay on AI guardrails for companies: why a rule written for an AI is a request, and what a second check, a lock in software and an undo add to it. No AI was tested for this post.

## Files

| File | What it is |
|---|---|
| `docs/sources.json` | each published figure the post uses, with its document, page, verbatim quote and the document's hash |
| `build_analysis.py` | copies figures into `results.json`, works out the shares from the counts and stops if a printed share does not match |
| `make_charts.py` | draws the charts in `charts/` from `results.json` |
| `store_text.py` | writes a plain-text copy of each stored web page and PDF |
| `test_build.py` | the tests: `python3 -m unittest` |

The stored documents stay out of the repository; `docs/sources.json` gives the address of each document it quotes. The rulebook quoted in the post belongs to a private team project and is not published; its counts are written at the top of `build_analysis.py`.

## Reproduce

From this folder: `python3 build_analysis.py`, then `python3 make_charts.py`.

## Licence

The UK survey tables are Crown copyright, used under the Open Government Licence. The other sources are quoted in short extracts.
