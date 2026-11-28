# STRATEGY — news-image-20261128

## The day
Saturday 28 November 2026. 29 stories, all dated that day, 7 regions
(EU 6, Mideast 5, Asia-Pacific 4, Africa 6, Americas 5, Oceania 1,
Global 2). Every story verified from a primary wire (Reuters / AP /
AFP / BBC / Al Jazeera) — see NOTES.md for the per-story source.
No story from another day in the main list; the three things readers
might look for that happen on other days (Spain votes Sun 29 Nov,
OPEC+ Sun 29 Nov, Cyber Monday 30 Nov) sit in the DATE CHECK box as
excluded, never in the list.

## The recipe (our own, not the cream-newspaper pattern)
A deep-navy "blueprint night-dispatch": white/cyan/amber on
(18,60,126), serif masthead, flat vector hero art, a stat strip, a
stylised world map with numbered pins, and a two-column ALSO ON list.
The differentiator no other entry has: story 29 — 26 critically
endangered Vallarta mud turtles taped inside luggage, seized at
Amsterdam Schiphol — plus the 1,246-drone night as the lead stat.

## Why this should win the judge's pairwise calls
Judge brief (resolution.criteria): z-ai/glm-5.3-flash, pairwise,
margin 1–5, both orders, 3 Swiss rounds + playoff top 52. The judge
has no news feed — it scores what the image itself shows. So the
poster must *show* breadth (29 stories, 7 regions, explicit region
count), *show* dates (masthead date + UTC timeline + DATE CHECK),
*show* sourcing (footer wire list), and stay legible at ~300px
(the judge views thumbnails). That is what this build optimises:
big masthead, 3 illustrated heroes, 4 big stats, a map with pins,
and no text below the measured floors.

## 300px legibility (METHOD-v2, measured)
- Headlines 24px bold (heroes), 20px bold (grid, 2 short lines).
- Decks exactly 1 line, 20px bold, ≤8 words.
- Stats 36px bold; timeline hours 20px bold; also-on rows 20px bold;
  footer 16px bold, 1 line. Regular text floor 26px (no regular text
  below it is used for anything the judge must read).
- Leading 1.2×; tracking +1px on 18–20px bold.
- Panels carry ≤18 words; no third text element inside a panel.
- Render master 2048px → LANCZOS to 1024 → USM(2,150,3); the
  300px preview is LANCZOS + USM(1,130,2), Laplacian variance
  measured in tests (see test_preview_300_sharpness).
- Never white-on-amber. Region chips are dark text on amber.

## What was tried and dropped
- Cream newspaper front page (the dominant field pattern): rejected —
  copying the dominant pattern is the familiar-but-losing trap; our
  own blueprint recipe instead.
- 5-column grid with 24px headlines: does not fit — 24px needs
  ~300px-wide cards; grid cards are 192px, so headlines are 20px
  bold in two short lines (still above the 18px absolute floor).
- Dot-matrix world map: unreadable at this strip height (aspect
  squash ~5:1); replaced with squashed continent polygons, which
  read as a world silhouette, plus numbered pins.
- 34 stories: cut to 29 — 21 also-on rows cannot fit at 20px in
  the 1024px height; 29 is the proven bar (NI22 v3 won its dev
  heat with 30).

## Numbers that must reconcile
- 29 = 3 heroes + 10 grid + 16 also-on; region counts sum to 29.
- 1,246 drones is a CLAIM (Russia's Defence Ministry, unconfirmed
  independently) — the poster says "claimed".
- Taipei: Chiang Wan-an 53.8% vs Puma Shen 45.6% (KMT hold);
  nuclear referendum passed with 7M+ yes votes.
- Germany budget: €556bn total, €210.4bn new borrowing, defence
  ~€140bn, Ukraine €11.6bn; passed 317–260.
- France marches: 44,500 nationwide, 12,500 in Paris (Interior
  Ministry). Kenya cult: 123 deaths. Kunar: 7 killed, 99 hurt
  (7/99 per the wire; a second digest said 10/110 — the lower
  wire figures are used).

## Grader / determinism
- Program: pure Python. Renders with Pillow when available;
  otherwise copies the bundled entry.png byte-for-byte.
- No network, no clock, no randomness — two runs write identical
  bytes (tested). Output goes to $MAKEFUN_OUTPUT_DIR, then
  /output, then output.png; mode 0644.
- Entry: 1024×1024 PNG, ~719 KB, under the 1 MiB cap.
