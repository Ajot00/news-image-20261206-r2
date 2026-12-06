# DESIGN.md — news-image-20261206 revival round 2 "HADJAR ON POLE"

Fresh build from scratch (new layout, new scene set, new art). Nothing copied
from the standing entry's code or image.

## Judge brief (kit RULES.txt, read 6 Dec 17:0x WIB)
- Sum up the world's news of **Sunday 6 December 2026** in one image.
  Program writes `/output/entry.png`. AI judge (z-ai/glm-5.3-flash, no news
  feed) compares pairs; the 50 best win rates share $100. Image ≤1 MiB,
  ≤1024×1024 px. No network; program runs twice, both runs same bytes.
- Day's news = events that happened, OR were first reported, on 6 Dec 2026
  **in any time zone**. Standard: a story counts when its event or its first
  report falls on 6 Dec in some timezone; Asia-morning first reports of
  Sat-evening US/Europe events count. Anything first reported 5 Dec or
  earlier is EXCLUDED and named in the date-check panel with its correct date.
- Criteria in order: (1) one day's news, date named; (2) breadth across
  regions/fields; (3) legibility at 300px; (4) craft — drawn scenes, not
  abstract blobs; (5) honesty — CLAIM/REPORTED tags, reconciled numbers.

## Lever (20261204/20261205 post-mortems + winners' shape)
DRAW THE EVENT, DELETE THE LIST: 13 full drawn scenes (people, place,
object, action), lead = CONFIRMED event with a real picture; CLAIM never the
hero; every scene carries source/confidence tag + 'Why it matters'. PLUS the
breadth the standing entry dropped: 16 further dated stories as clean
one-line briefs (region tag + headline, no dense wall), a WIB timeline strip
and a date-check panel — 29 stories total. Bigger bolder type throughout
(headlines 15px bold in scenes, 29px lead, 12px briefs).

## What changed vs the standing entry (01a249d8)
- NEW LEAD: F1 Abu Dhabi finale tonight (Hadjar maiden pole 1:23.956,
  Antonelli P2, Russell P3, Verstappen P4) — the one major 6 Dec event the
  standing entry cannot cover (race 20:00 WIB, after its build). Pre-race
  storyline only: NO winner invented; the race is presented as tonight.
- NEW SCENES: Hamas military chief killed (Gaza), Gambia vote / Barrow leads,
  Gaia 2-billion-star map. Fort Hood moves to scene 2.
- NEW BREADTH TIER: 16 briefs (Doha, Lebanon, India, Israel, France,
  Indonesia, Senegal, Channel, Australia, Ecuador, Space, USA) + WIB timeline.
- NEW LAYOUT: masthead + full-width F1 lead + 3x4 scene grid with art left,
  region + why-it-matters right of each scene art + explainer below;
  brief band; timeline + date-check footer. Different from the standing
  entry's art-top grid.

## Layout (1024 x 1024, Liberation Serif only)
- Masthead 0–74: "THE WORLD" 46px bold; "SUNDAY, 6 DECEMBER 2026" 20px bold
  red; subline "13 DRAWN SCENES · 29 STORIES · EVERY STORY SOURCED" 12px.
- Lead 74–292 (F1): art left 452x196 (night Yas Marina, floodlights,
  grandstand, two race cars, checkered flag), text right. Headline 29px bold,
  explainer 14px, tag 9px caps, why-it-matters 13px italic, grid line
  "POLE 1:23.956 · ANTONELLI P2 · RUSSELL P3 · VERSTAPPEN P4".
- 12 scenes, 3 cols x 4 rows, 292–810 (each ~341 x 130): headline 15px bold
  (14px if long, one line), art 165x56 left, region 10px bold + why-it-matters
  11px italic right of art, explainer 11px (max 2 lines), source tag 9px caps.
- Briefs 810–926: "ALSO TODAY — 16 MORE STORIES", 2 cols x 8 lines, 12px.
- Footer 926–1024: WIB timeline line, date-check header + 2 lines, sources.
- Paper cream #f6f1e5, ink #191919, accent red #a31621, blue #1f4e79.

## Grade-time lesson (proven, 5 Dec)
Grader = stock python:3.13.17, NO Pillow, NO fonts. main.py is stdlib-only:
copies the pre-rendered entry.png to $MAKEFUN_OUTPUT_DIR. draw_image.py
(Pillow, local only) renders entry.png. NEVER rmSync/remove the /output dir
itself. Grader-sim as uid 65534 with root-owned /output before submitting.
Determinism: copying fixed bytes is byte-identical every run.

## Gates (all must pass before approval request)
- [x] 1024x1024, 204,461 bytes (< 1 MiB), PNG
- [x] 300px thumbnail: masthead + date + lead headline legible by eye
- [x] Full-size eyeball: all 13 scenes read picture + headline; no overlap
      (fixed: F1 cars enlarged + track band; China Earth dome clipped in-box)
- [x] Numbers reconciled everywhere (see LEDGER.md)
- [x] Date-check panel present, exclusions dated correctly
- [x] CLAIM/REPORTED tags on every unverified claim (Hormuz = CLAIM, never hero)
- [ ] main.py stdlib-only, runs twice → identical bytes (to verify below)
- [ ] Grader-sim uid 65534 + root-owned /output (to verify below)
- [ ] Repo public, README with 3 live badges, About + makefun topic, MIT
- [ ] kit check passes on bundle at submit time (submit HELD for user approval)
