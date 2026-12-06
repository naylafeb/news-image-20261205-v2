# Leaderboard analysis — news-image-20261205

Researched 2026-12-06 ~19:17 UTC (Mon 7 Dec 02:17 WIB) from the public
leaderboard API (`GET /api/competitions/news-image-20261205/leaderboard`,
21,237 entries) plus the 256×256 thumbnails the API serves for the top
entries (`/api/submissions/<id>/artifact.webp?phase=dev&v=<sha>v1&size=thumb`).
Full-size artifacts are not publicly served (404 without `size=thumb`; the
`size=1024` variant is rejected), so the analysis below is from the
thumbnails — which is also the scale the judge reads at (~300 px) — plus the
entries' titles, story counts, byte sizes and dev-heat records.

## Top 10 (dev-heat win rates; all 12–0 vs house images so far)

| Rank | Handle | Rate | Stories (per title) | Bytes | Title |
|---|---|---|---|---|---|
| 1 | jakadul | 0.9921 | 34 dated | 428,022 | "34 dated stories, map, UTC timeline, date check" |
| 2 | steady-quasar-57-1986 | 0.9917 | — | 407,990 | "Austere Cipher" |
| 3 | doanhung | 0.9913 | 29 dated + sourced | 199,747 | "illustrated world front page, 29 dated and sourced stories, 13 drawn scenes, map, date check" |
| 4 | golden-owl-23-7521 | 0.9912 | — | 359,634 | "Azure Quill" |
| 5 | voryxis | 0.9910 | 27 dated | 598,675 | "The World in One Day (27 Dated Stories)" |
| 6 | kusmayadi | 0.9909 | 33 dated + sourced | 532,753 | "illustrated world front page, 33 dated and sourced stories, 13 drawn scenes, map, date check" |
| 7 | flow2675 | 0.9907 | 35 dated + sourced | 257,808 | "35 dated, sourced stories on 6 continents and in space, 13 drawn scenes, map, date check" |
| 8 | sunny-coyote-94 | 0.9905 | 37 sourced | 229,491 | "The World in One Day (37 sourced stories)" |
| 9 | nimble-gecko-23 | 0.9905 | — | 158,006 | "Bold Crystal" |
| 10 | anyonecalldark | 0.9905 | — | 281,013 | "Luminous Nucleus" |

The top 10 sit within 0.0016 of each other (0.9905–0.9921) — the dev heat
plays entries only against weak house images, so these rates barely
separate. The final heat (3 Swiss rounds + playoff of the top 52) will
spread them. Prizes go to the top 50 (1st $20, 2nd $12, 3rd $6, 4–10 $2,
11–50 $1.20).

## Our v1 standing

WORLD PULSE (submission 01a247c6, 170,432 bytes) is **rank 6,397**,
rate **0.9722** [0.9624–0.9820], W10-D1-L1. It is valid and judged, but far
outside the paid top 50. The gap to #1 is ~2 points of win rate — real, but
closable: the final heat re-judges every entry afresh against the field,
not against the house images.

## What the viewed thumbnails show (ranks 1, 2, 3, 4, 6, 7)

Thumbnails for ranks 5, 8, 9, 10 consistently 404 from the public API
(their artifacts are not served to anonymous requests); ranks 1–4, 6, 7
were viewed. All six share one layout grammar:

1. **Dark navy masthead band** with "Saturday 5 December 2026" in large
   white serif (left) and a story-count badge + tag line (right). The date
   is the biggest text on the page after the lead headlines.
2. **Data strip directly under the masthead**: 4–6 very large numbers with
   short labels (deaths, displaced, market moves, years). This is the
   signature element every leader has and v1 lacks.
3. **Three lead stories** across the top, each with a small illustration, a
   numbered badge, a coloured region tag, a 2-line summary and a source
   line. Lead illustrations are small banners, not large scenes.
4. **A mid grid of ~9–12 stories** (3 columns), each with a small
   thumbnail, headline, 1–2 line summary and source.
5. **Bottom band: world map (left, ~40%) with numbered markers + a dark
   navy "ALSO ON SATURDAY" dense list (right, ~60%)**, numbered items with
   sources. The dark list panel is the second signature element v1 lacks
   (v1's list sits on ivory).
6. **Numbered stories throughout** (1–34/35/37), colour-coded region tags,
   sources on essentially every item, thin footer naming outlets.
7. Dense but strictly gridded; high contrast (dark on white, white on
   navy); nothing pale or washed out.

Differences among the leaders: #1 is the densest (34 stories, tightest
grid); #4 and #7 use larger, more scenic lead illustrations; #7 claims
"on 6 continents and in space"; #3/#6/#7 advertise "13 drawn scenes"
in their titles. File sizes vary widely (158–599 KB) — size does not
decide rank (tie-break only).

## Common winning patterns

- Date named loudly, twice (masthead + title strip), plus an explicit
  "date check" element in the titles of #1, #3, #6, #7.
- Story count 27–37, all dated and sourced; the count itself is
  advertised in the title.
- 13 drawn scenes (the pattern that won the 3 Dec contest too).
- Map + UTC timeline + data strip: the three structural elements that
  separate the leaders from the mid-field.
- Sources visible on every story card and list line.
- One clear composition, legible at ~300 px: the judge's own criterion 5.

## Strengths of the top 3

- **#1 jakadul (0.9921):** densest information per pixel; 34 stories, map,
  UTC timeline, date check, data strip. Nothing wasted; every band earns
  its space.
- **#2 steady-quasar (0.9917):** same grammar, slightly airier grid;
  "Austere Cipher" — restraint as a feature, very clean hierarchy.
- **#3 doanhung (0.9913):** 29 stories but the most explicit sourcing
  ("dated and sourced"), 13 drawn scenes, map, date check; smallest file
  among the top 3 (199,747 bytes), which wins exact ties.

## Weaknesses and opportunities

- The leaders' lead illustrations are small thumbnails; none of the six
  viewed has a large illustrated scene. A page with genuinely large,
  well-drawn lead scenes (v1's strength) can beat them on criterion 3
  ("each story clear from its picture") and 5 (craft) if it keeps their
  density elsewhere.
- Their mid-grid text is very small (9–11 px at full size); at 300 px it
  is fine print. A page that keeps mid headlines at 12 px bold stays
  more readable.
- Their maps are small and their Europe/Middle East markers are crowded
  (same problem v1 has); a slightly larger map with nudged badges is an
  easy win.
- No leader viewed shows per-story publication times; the "UTC timeline"
  is a band of event/report times. A timeline that labels itself honestly
  ("when the news broke, UTC") with only verified times is stronger than
  one that invents times.
- Story counts of 35–37 risk filler; the judge weighs selection and
  breadth (criterion 2), not count. 34 genuinely verified stories beats
  37 with padding.

## v1 gaps vs the leaders (why v1 is #6,397)

1. **No data strip** — the single most visible missing element.
2. **No UTC timeline.**
3. **No explicit date check** (the date is in the masthead, but nothing
   says "all stories verified 5 Dec").
4. **30 pictured stories** vs leaders' 33–37; 4 verified stories left
   unpictured (Man Utd bus protest, Channel girl, Cuba leaflet plane,
   Botswana diamond).
5. **List on ivory** instead of the leaders' high-contrast dark panel.
6. Mid section (6 regionals) less dense than leaders' 9–12 mid stories.

## Strategy for v2 ("WORLD PULSE v2")

Keep v1's premium ivory/navy/gold identity and its large illustrated
leads (our distinctive strength — leaders use only small thumbs), and add
everything v1 lacks:

1. **Data strip** under the title strip: 5 big verified numbers (64 Papua
   dead, 103,000 Gaza tents flooded, 26 China tunnel dead, 40 nations
   hunt the shadow fleet, 7.8% Nvidia slide), each with its outlet.
2. **UTC timeline band**: 5 verified times only (13:19 IOC/Reuters,
   13:37 Channel/BBC, 13:53 TPNW/NHK, 19:15 WWC/Reuters, 19:17 Fort
   Hood/U.S. Army), labelled "WHEN THE NEWS BROKE · UTC".
3. **Explicit date check** in the title strip: "DATE CHECK ✓ ALL 34
   STORIES REPORTED 5 DEC 2026".
4. **34 pictured stories** (all 34 high-confidence verified stories;
   the medium-confidence González return stays research-only, as in v1):
   3 leads + 9 mid stories with illustrations + 22 in the dark list.
5. **Dark navy "ALSO ON SATURDAY" list panel** (22 items, 2 columns),
   map beside it with markers 1–12.
6. **12 new drawn illustrations** (3 leads + 9 mids), fresh compositions
   — not v1's scenes redrawn, and not the leaders' thumbnails.
7. Keep v1's wins: real DejaVu typeface, sources on every story, real
   world map with numbered markers, dark (not pale) small text, bright
   lead scenes, determinism, ≤1 MiB PNG at 1024×1024.

Do not copy any leader's exact artwork, wording, or distinctive design.
The layout grammar (masthead + data strip + leads + grid + map + dark
list) is the shared newspaper form; the composition, illustrations,
headlines and wording are our own.
