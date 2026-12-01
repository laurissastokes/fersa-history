# Notes for Claude Code sessions in this repository

This repository builds a static site (GitHub Pages) showing the text of 5 U.S.C. §§ 8351, 8401–8402,
8431–8440f and 8471–8480 in every 1985–86 bill version, as enacted by Pub. L. 99-335, and after every
later amendment, with cited legislative-history quotations. The maintainer is an attorney; explain
changes in plain terms and keep edits to the data files reviewable.

## Build

- `python build.py` → `_site/` (needs PyYAML). CI does the same on push to `main`
  (`.github/workflows/pages.yml`) and deploys to Pages.
- `build.py` validates every `notes.yaml` and stops with a readable list of problems. Links to
  `files/...` that don't exist are dropped (shown as plain text) if the file is listed under
  `withheld_files` in `site.yaml`; otherwise they are an error.
- The template has two placeholders: `__DATA__` (JSON for all sections) and `__REPO__` (from `site.yaml`).
  Views are hash routes: `#home`, `#s<num>`, `#s<num>-<versionIndex>`, `#laws`, `#law-<law>`, `#search`.
  Home page uses the "statute book" skin; other views use the Capitol-blue skin (`body[data-view]`).

## Data model

- `data/sections/<num>/versions.json`: list of `{law, date, cite, lines[]}` in effective-date order.
  Each line is one paragraph of Code text beginning with its designation, e.g. `(b)(2)(A) ...`.
  Generated; do not hand-edit. `text/vNN_<law>.txt` are plain copies written by the rebuild scripts.
- `notes.yaml`: one key per law in `versions.json`; keys name, effective, changed, notes, flags, why,
  why_none, support. `why` items: quote, cite (required), link, in_zip, provision, caveat.
- `bill.json`: 1985–86 versions (S. 1527 IS/RS, H.R. 3660, H.R. 2672 Senate amendment, conference),
  made by `tools/build_bill_track.py` from `data/bills/*.json`.

## Rebuilding a section after a new amending law

- `tools/rebuild_<num>.py` starts from the enacted text and applies each law's Statutes at Large
  instructions with the engine in `tools/amend.py` (`Section.find / substitute / strike / add_after /
  add_end / replace_span / strike_span`) and `tools/rebuild_common.py` (`Rebuild.snap`, `write`).
  Add the new law as one more step, using the official text (govinfo PLAW HTML; `tools/gpo_block.py`
  extracts quoted matter). Never take amended text from the Code itself; the Code is the check.
- Some rebuilds read cached official text: run `python tools/fetch_sources.py` first (writes `.cache/`).
- Check: `python tools/fetch_sources.py --editions <num>` then `tools/compare_editions.py` against the
  annual editions, and compare the last version with the current Code (uslm XML via `tools/uslm_lines.py`).
  Report mismatches to the maintainer; only put a `flags:` note on the site for a real problem in the
  law (e.g. an instruction that cannot be executed as written), not for Code publishing lag.
- Then add the law's entry to `notes.yaml` and, if it has no explanation, to `data/gaps.yaml`.
- Re-running every `tools/rebuild_*.py` should leave `versions.json` unchanged (regression check).

## Content rules set by the maintainer

- "Why" entries are short verbatim quotations with pinpoint cites. Priority: conference joint statement >
  committee report > sponsor or manager floor statement > signing statement. Label which bill version a
  report describes and add a `caveat` when it differs from what was enacted.
- Hearings: link only, never excerpt. Link to the official govinfo/congress.gov copy where one exists;
  host a PDF only when no official copy exists, and never publish commercial-database printouts
  (Westlaw etc.) without the maintainer's decision (`optional-files/`).
- No QA statistics on the site. No plain-English summaries of provisions.
- See `data/DECISIONS.md` for scope decisions (e.g. the bound Congressional Record for 1986–1994 was
  deferred; unexplained changes are tracked in `data/gaps.yaml`).
