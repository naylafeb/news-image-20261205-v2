# News research — WORLD PULSE v2, Saturday 5 December 2026

Base research file: `world_news_2026-12-05.json` (35 verified stories, built
for v1 and re-used here unchanged as the verified story set; its `meta`
says `stories_in_image: 30` — that was v1. **v2 pictures 34.**). The full
source ledger is `source-ledger.csv` (one row per story, with the source
URL actually read, publication date, event date and confidence). The
v1 source dossier (`../../research/source-dossier.md`) still describes
how the stories were verified; this note records only what v2 does
differently.

## The story set

- 35 stories verified against reporting published on Saturday 5 December
  2026. 34 are high-confidence; 1 is medium-confidence (the Gonzalez
  return, see below).
- **34 pictured in v2** (v1 pictured 30): the 3 leads + 9 mid-grid stories
  with illustrations, and 22 in the dark "ALSO ON SATURDAY" list.
- **4 stories newly pictured in v2** (verified in v1, unpictured there):
  Man Utd fans block team bus (BBC Sport), Channel girl was 11 and
  Turkish (BBC), Cuba condemns leaflet plane (BBC), Botswana star diamond
  unveiled (BBC). All four sit in the dark list (items 29–34 of the
  numbering).
- **1 story research-only**: Edmundo Gonzalez returns to Venezuela
  (medium confidence — reported 5 Dec by My Take, corroborated only by a
  Skardu Times summary). Not pictured, as in v1. The page therefore covers
  24 places (23 countries plus the Strait of Hormuz) across 6 regions;
  South America has one pictured story (Mercosur) — the only other South
  American story in the file is the medium-confidence Gonzalez return.

## Numbers that moved during the day (carried over from v1, re-checked)

- **Papua:** early reports said 62 killed; the police toll announced Friday
  and carried Saturday is **64** (62 in Papua + 2 in Kendari), 69 injured,
  11,100+ displaced. The page uses 64 (data strip, lead headline, lead
  summary, mid list).
- **Reko Diq:** early reports said five killed; the BBC's updated headline
  is **eight killed, including three foreigners**. The page uses eight.
- **Gaza storm:** three successive waves since 7 Nov flooded **103,000+**
  tents in total; the third wave (Friday evening–Saturday 9 a.m.) flooded
  11,130 more. The page uses the cumulative 103,000 figure, as reported
  5 Dec (data strip, Gaza mid card, Gaza list item).

## Data strip — the five numbers and where they come from

| Number | Label | Source | Evidence |
|---|---|---|---|
| 64 | Killed in Papua unrest | Al Jazeera | police toll, see above |
| 103,000 | Tents flooded in Gaza | Al Jazeera | Gaza Government Media Office figures, reported 5 Dec |
| 26 | Killed in China tunnel fire | BBC | BBC report citing Chinese state media, 5 Dec |
| 40 | Nations hunt shadow fleet | Euronews | Euronews report updated 5 Dec (Paris talks) |
| 7.8% | Nvidia slide as AI stocks fell | BBC | Friday 4 Dec trading, reported 5 Dec by BBC and market roundups |

## UTC timeline — the five times and their evidence

The band is labelled "WHEN THE NEWS BROKE · UTC". Four of the five times
are **report times** (when the outlet published), one is an **event time**:

| Time (UTC) | Item | Source | Evidence |
|---|---|---|---|
| 13:19 | India's IOC backs $1.8B green ammonia | Reuters | Reuters report timestamp, 5 Dec 13:19 UTC |
| 13:37 | Channel victim: girl, 11, Turkish | BBC | BBC report, 5 Dec 13:37 |
| 13:53 | Nuclear-ban review ends with pledge | NHK | NHK report, 5 Dec 13:53 UTC |
| 19:15 | Ghana, S. Africa near World Cup | Reuters | Reuters report, 5 Dec 19:15 UTC |
| 19:17 | Fort Hood gunman executed | U.S. Army | official Army release: pronounced dead 1:17 p.m. CST = 19:17 UTC (event time) |

No other time on the page is invented: the masthead date, the title-strip
date check and the footer carry no times.

## Outlets

Reuters, BBC (incl. BBC Sport), Associated Press, Al Jazeera, Euronews,
The Guardian, NHK, U.S. Army (official release), European Commission,
ANTARA, My Take (research-only story). Wire copy was in several cases read
via syndication mirrors and digests that carry the outlet's text verbatim
(e.g. Sowetan carrying Reuters, europeaninterest.eu carrying AP); the
`source_url` in the JSON is the page actually read, and `source_name` is
the reporting outlet. No URL was invented.
