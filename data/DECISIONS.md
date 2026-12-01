# FERSA legislative history site: decisions so far

- Site content: law text, timeline, redlines, per-law notes (name, dates, effective date, Code notes, changed provisions), short flags for unusual events only. No QA stats, no team-file comparisons on the site. Code-edition mismatches reported to the user in chat.
- "Why" notes: short verbatim quotes with pinpoint cites and links. Sources: zips + govinfo. Priority: conference joint statement > committee report > sponsor/manager floor statement > signing statement. Hearings linked, not excerpted. Label which bill version an explanation describes; flag differences from the enacted text.
- Research memos (Part 6): background only, never published.
- Correspondence logs (Part 6): excluded, never opened.
- Scope: skip the page-by-page search of the bound Congressional Record for 1986-1994. Keep the indexed Congressional Record from 1994 on. Record each unexplained change, with the Cong. Rec. dates from the law's legislative history, in a gap list kept in the site data and sent to the user.
- Hosting: final site will be static files for GitHub Pages.
- Supporting materials: link to the official govinfo copy where one exists. Host a Westlaw printout only where no official copy can be found, and list those files for the user to review before the site goes public.

## 1986 bill track (Dec. 1, 2026)
- Unit of comparison: the enacted section. Each in-scope section that existed in 1986 shows, before "As enacted", the corresponding provisions of S. 1527 (introduced), S. 1527 (reported, italic substitute), H.R. 3660 (introduced; the "House committee bill" in the joint statement), H.R. 2672 Senate amendment, and the conference agreement. Mapping in tools/build_bill_track.py (MAP).
- S. 1527 RS: struck text = introduced text (word-level check, 0.81 similarity given OCR noise in struck type; the only large mismatches were a table and a page-alignment artifact). Italic substitute starts at line 4541 of the pdftotext dump.
- Conference agreement text = enacted text less the one S. Con. Res. 142 enrollment correction in scope (§ 8432(b)(4)); the other correction (§ 702(b)(4) of the Act) is outside the sections tracked.
- Joint explanatory statement quotes attached to the conference version (verified against Part 3 text); star pages from the U.S.C.C.A.N. printout.
- Bill text is OCR, cleaned (line numbers, running heads, hyphenation, common OCR errors). Not proofread against page images line by line.
- H.R. 2672 (July 1985) and H.R. 2762/H.R. 593 vehicle-bill prehistory: side note only (not yet added).
