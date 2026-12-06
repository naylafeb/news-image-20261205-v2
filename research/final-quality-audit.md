# Final quality audit — WORLD PULSE v2

Final image: `entry.png` — 1024×1024 RGB, 177,972 bytes (≤1 MiB),
sha256 `f30766f23e2b33b55084e2d6066c3d45e841b10c2b2f03e6416eea58577beef6`.
Built by `src/build.py` from `research/world_news_2026-12-05.json`.
Four drafts were rendered and viewed; every defect found was fixed and
re-rendered. The five audits below were run on the final image.

## 1. Factual audit — PASS

- All 34 pictured stories have `publication_date` 2026-12-05 in the
  research file (see `research/date-verification.md`, one row per story).
- The five data-strip numbers are the verified figures (see
  `research/news-research.md`): 64 Papua dead, 103,000 Gaza tents flooded,
  26 China tunnel dead, 40 nations on the shadow fleet, 7.8% Nvidia slide.
  Each carries its outlet on the strip.
- The five UTC timeline times are verified (13:19 IOC/Reuters, 13:37
  Channel/BBC, 13:53 TPNW/NHK, 19:15 WWC/Reuters — report times; 19:17
  Fort Hood/U.S. Army — event time, pronounced dead 1:17 p.m. CST).
- Headline/summary consistency checked for all 12 illustrated stories:
  no headline number contradicts its summary or its data-strip number
  (Papua 64, Gaza 103,000, tunnel 26, shadow fleet 40, Nvidia 7.8% all
  agree across the page).
- The medium-confidence story (Gonzalez return) is not pictured anywhere.
- **Defect found and fixed during the audit:** the first draft's title
  strip said "34 STORIES · 25 COUNTRIES". The pictured stories cover 24
  places (23 countries plus the Strait of Hormuz); 25 is the count for
  all 35 stories including the unpictured Gonzalez return. Changed to
  "34 STORIES · 6 REGIONS" (true and checkable) and the README now says
  "24 places (23 countries plus the Strait of Hormuz)".
- **Defect found and fixed:** the first draft's footer named The Guardian
  (no v2 story is credited to it on the page) and omitted BBC Sport
  (credited on two list items). The footer now names exactly the outlets
  credited on the page: Reuters · BBC · BBC Sport · Associated Press ·
  Al Jazeera · Euronews · NHK · U.S. Army · European Commission · ANTARA.

## 2. Geographic audit — PASS with a noted limitation

- All 12 map markers sit on the right places (verified against the
  lon/lat in `src/mapdata.py`): Hormuz, Wamena, Fort Hood, Washington,
  Montevideo, Paris, Banjul, Reko Diq, Gaza, Fuding, Sarov, Kyiv.
- Continent outlines are geographically faithful in relative placement;
  labels (NORTH AMERICA, SOUTH AMERICA, EUROPE, AFRICA, ASIA, OCEANIA)
  sit on the right landmasses. Antarctica is left out (no stories; it
  would spill below the panel) — the map's lat range is 83° to −60°.
- **Defects found and fixed:** in draft 1, map badges 9 (Gaza) and 1
  (Hormuz) touched (19 px apart, badges 18 px wide); in draft 2, moving
  Gaza north made it touch Kyiv (12). The final nudges separate every
  pair by ≥29 px centre-to-centre (verified on the enlarged map crop,
  `qa/crop-map3.png`): 6/12/11 read as three distinct badges, 9 and 1
  are separate, 8 is clear.
- **Known limitation:** the Europe/Middle East cluster is still dense —
  unavoidable on a 424 px-wide world map (the leaders' maps have the same
  density). The "EUROPE" label's bottom edge is touched by the Kyiv
  badge's top edge; the label's halo keeps it readable.

## 3. Editorial audit — PASS

- 34 stories pictured: 3 leads + 9 mids + 22 in the dark list; every one
  carries its source on the page (leads: "Source: X · 5 Dec 2026"; mids:
  outlet under the headline; list: "— OUTLET" on each line; data strip:
  outlet under each label; timeline: outlet at each cell).
- Coverage: 6 regions (Europe 9, North America 8, Middle East & Oceania
  7, Asia 5, Africa 4, South America 2 stories in the file). News mix:
  conflict, politics, economy, sport, culture, science — no single
  topic dominates; the three leads are the three biggest stories of the
  day (Hormuz, Papua, Fort Hood).
- **Known limitation:** South America has one pictured story (Mercosur);
  the only other South American story in the file is the medium-confidence
  Gonzalez return, which was correctly excluded. Nothing was invented to
  fill the gap.
- No hype or speculation is presented as fact: headlines are the outlets'
  own wordings, shortened only where the page says so (list headlines are
  short forms of the verified headlines; the full headlines are in
  `research/source-ledger.csv`).
- The timeline band does not distinguish report times from the one event
  time (19:17 Fort Hood). No time is invented; the distinction is
  documented in `research/news-research.md` and `date-verification.md`.

## 4. Visual audit — PASS

- Viewed at full size (4 drafts) and at 300 px (`qa/final-300px.png`,
  the judge's scale): the masthead, title strip, data-strip numbers,
  lead headlines, mid headlines, timeline times and the dark list's
  structure are all legible at 300 px. The dark list lines are fine
  print at 300 px — the same as every leaderboard leader's list.
- **Defects found and fixed:**
  - Draft 1: lead headlines 1 and 3 truncated with "…" (22 px, max 2
    lines). Fixed: 21 px, max 3 lines, illustration 120→108 px. All
    three headlines now print in full.
  - Draft 1: 11 of 22 dark-list lines truncated with "…" (12 px in a
    232 px column). Fixed: list panel widened 500→544 px (map 484→440
    px), list type 11 px / 10 px bold source, bullet shortened. All 22
    lines now print in full with their source.
  - Draft 1: footer sources line overlapped "34 STORIES PICTURED · 35
    VERIFIED". Fixed: shortened the line; measured gap now 56 px.
  - Drafts 1–2: map badge overlaps (see geographic audit).
- No clipping, no overlap, no text running off a card in the final
  image (checked visually at full size and in the leads and map crops).
- Text contrast: all small text is dark on ivory/white (≥10 px bold) or
  near-white/gold on navy; no pale-grey microtext anywhere (the v1
  revision lesson).
- Illustrations: 12 original scenes, all drawn programmatically, no text
  inside scenes. The three lead scenes read clearly at full size
  (warship + searchlight + jet; mountain town + smoke + fire; flag +
  HQ block + dawn sun). The nine 54×54 mid thumbs are small by design;
  the darkest two (Sarov night scene, tunnel glow) read mainly as colour
  blocks with a bright focal point — the headline carries the story, as
  in the leaders' thumbnails.
- Fixed-height lead cards leave some white space under the two-line
  summaries (Papua, Hormuz) — the same as v1; not a defect.

## 5. Competition audit — PASS

- Format: program/v1. `main.py` at the repo root, Python stdlib only
  (os/shutil/sys), copies `entry.png` byte-identical to
  `$MAKEFUN_OUTPUT_DIR/entry.png`. Verified with a fresh output dir:
  the copy is byte-identical to the repo's `entry.png`.
- Image: 1024×1024, RGB, 177,972 bytes (≤1 MiB). No network at runtime
  (main.py does no I/O beyond the copy; build.py is a build-time tool
  and is not run by the grader).
- Determinism: `src/build.py` run twice produces byte-identical output
  (sha256 `f30766f2…`, verified on the final build and again after the
  footer fix). No randomness, no timestamps, no network in the build.
- Repo contents (what should be pushed): `main.py`, `entry.png`,
  `src/build.py`, `src/illustrations.py`, `src/mapdata.py`,
  `assets/*.ttf` (4 DejaVu files, copied from the system package),
  `research/` (5 files), `README.md`, `LICENSE`. Do NOT push `qa/`
  (draft renders and crops — QC evidence only) or `output/` (removed;
  build.py recreates it).
- README: 3 live make.fun badges (bounty, rank, reward — v2 repo name
  in the rank/reward badge URLs) + referral footer (ref nxwnbx2d) +
  "Run it" block. LICENSE: MIT.
- The v1 entry and repo were not touched: all work is in `scratch-v2/`;
  the v1 files were read-only references.
- Transcript gate (for the submitter): the builder's session is this
  agent's session; the code (build.py, illustrations.py, mapdata.py,
  main.py) was written fresh in this session. The continent coordinates
  in mapdata.py and the verified story data in the research JSON are
  data carried over from v1's own files (not copied from any leader).
  The DejaVu TTFs are system package files, not authored content.

## Unresolved limitations (for the parent / nay)

1. South America has one pictured story (see editorial audit).
2. The timeline band does not label report times vs the one event time
   (see editorial audit).
3. The map's Europe/Middle East cluster is dense by necessity (see
   geographic audit).
4. The two darkest mid thumbs (Sarov, tunnel) are mostly colour blocks
   at 54 px (see visual audit).
5. v1 remains the standing submitted entry (01a247c6, rank 6,397); v2 is
   a new entry for the same bounty and will replace v1 as the account's
   latest/final entry on submit.
