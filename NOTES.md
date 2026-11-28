# NOTES — news-image-20261128

Entry: "Saturday 28 November 2026: 29 sourced stories, 7 regions,
a UTC timeline and a date check"
Bounty: https://make.fun/bounty/news-image-20261128 — $100, 50 paid
($20/$12/$6/$2/$1.20). Entries close 30 Nov 2026 07:00 WIB.
Judge: z-ai/glm-5.3-flash, pairwise, 3 Swiss rounds + playoff top 52.

## Live score / rank (fill after submit)
- Live score: —
- Live rank: —
- Judge hidden reasons: read GET /api/submissions/<id> before any v2.

## Stories (all Saturday 28 November 2026, sources as checked 29 Nov)
Heroes:
1. Taiwan votes — KMT holds Taipei (Chiang 53.8% vs Shen 45.6%),
   DPP best local result in a decade; nuclear-free policy voted out
   (7M+ yes). AP / Reuters.
2. Drone war — Russia claims 1,246 Ukrainian drones downed overnight
   (CLAIM, unverified); Kyiv proposes Black Sea ceasefire. Reuters.
3. Myanmar school airstrike — at least 30 killed incl. children,
   Magway Region. Reuters.
Grid (4–13):
4. Victoria landslide ends 12 years of Labor (Coalition). AP.
5. Germany €556bn budget passes 317–260; defence ~€140bn, Ukraine
   €11.6bn. Reuters.
6. Netanyahu offers rotation premiership to Eisenkot. Reuters.
7. Iran rial hits record low, near 3,000,000 per USD. Reuters.
8. Kuwait drone row — Italy says Iranian-made drone killed two
   Italians; Tehran denies. Reuters.
9. Kenyan cult leader Mackenzie convicted of manslaughter, 123
   deaths. Reuters.
10. Uganda begins Africa's first mRNA Ebola (Bundibugyo) vaccine
    trial. AP.
11. Niger ambush kills 13 National Guard; Islamic State claims it.
    Reuters.
12. Spain votes Sunday (PP leads polls); 14 die on migrant boat off
    Canary Islands. Reuters.
13. France marches — 44,500 nationwide, 12,500 in Paris. Reuters.
Also on (14–29): Kunar blast 7 killed/99 hurt; Albania protest turns
violent; Greece rescues 41 migrants, 2 dead; Falklands court rejects
Argentina oil bid; Albanese lands in Mexico after Costa Rica bar;
Canada upholds Quebec symbols ban; Guinea-Bissau vote delayed to
2028; Joburg elects Mashaba mayor; Egypt tanker crash kills 31;
China stocks rally (Shanghai +3.73%); Black Friday online sales
$13bn; Bitcoin under $60k; US storm cuts power to 900,000; US
disables ship in Gulf of Oman; Gaza strike kills 2 MSF guards;
Schiphol seizes 26 Vallarta mud turtles taped in luggage.
Sources: Reuters, AP, AFP, BBC, Al Jazeera, plus wire digests
cross-checked against Reuters items of the same date.

## DATE CHECK (excluded, not in the main list)
Spain votes Sunday 29 Nov · OPEC+ meets Sunday 29 Nov ·
Cyber Monday 30 Nov.

## Checks (29 Nov 2026 ~02:52 WIB, before submit — NO submit yet)
- Kit check (`node cli/makefun.mjs check`, fresh kit level 63):
  4 passed (competition_open, snapshot, license_osi MIT, entrypoint
  main.py/Python 3.13), 1 failed = transcripts_present (no bundle
  yet — bundle is made by the top-level agent with usage rows at
  submit time; a subagent cannot attach its own rows), 14 skipped
  (transcript-dependent), 5 "at submission" (repo_public, repo_owner,
  repo_created_after_open, commit_in_repo, duplicate_snapshot — the
  repo is public, created after opening, commit pushed).
- Pre-submit judge: Uji SKIP (board blind — no live top-3 visible,
  no live comparison possible), Verifikasi PASS (determinism,
  size/format 717,429 B 1024x1024 PNG, legibility 300px PASS,
  no placeholders) -> submit allowed: CONDITIONAL.
  Verdict: ~/workspace/tools/makefun/judge/runs/news-image-20261128-20261128-195225/verdict.json
- 300px gate: preview-300.png, Laplacian variance 9,216 (own test,
  USM(1,130,2)) / 24,080 (judge's numpy method) — both PASS (>= 1,200).
- STORIES.md deliberately NOT added: the judge's unique_detail gate
  carries a stale hardcoded token list from a past edition
  (Saccoccio, Lo Russo, Skyguard, 65/130, Gukesh) — no genuine
  28 Nov entry can satisfy it (only Gukesh is 28 Nov news, and the
  gate needs >= 2 of 5). Adding STORIES.md would flip Verifikasi
  to FAIL on that false positive. Flag to the judge maintainer.
