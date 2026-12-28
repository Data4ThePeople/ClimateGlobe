# Status

Project: ClimateGlobe
Process: ~/.claude/d4tp-process/PROCESS.md

## Current

Post: climate-globe (complete)
Step: complete
Since: 2026-09-17

## Steps

| Step | What | Confirmed | Notes |
|---|---|---|---|
| 1  | Exploration and analysis | 2026-09-12 | Globe live on GitHub Pages; tie-out done |
| 2a | Draft with brackets resolved | 2026-09-12 | Claude wrote the full visualization page per Eric |
| 2b | Eric's edit, Claude's look-over | 2026-09-12 | Jargon pass, worked examples added |
| 2c | Slice markup | 2026-09-12 | No dividers, no drop cap; 40px under globe, 20px around h2 |
| 2d | Hero 1680x1080 + alt text | 2026-09-12 | Rendered from the globe's #hero=1 mode |
| 2e | SEO | 2026-09-12 | Dataset graph, 9 FAQs, meta set |
| 2f | Pushed to Prismic (draft) | 2026-09-12 | Draft aqWeixIAACwALva_ in Migration Release, dated 2026-09-13 19:00 ET |
| 2g | Mailchimp teaser | 2026-09-12 | Approved; Eric edited EMAIL.md |

## Stale

None.

## Log

- 2026-09-12 Step 1 opened. Topic: spinning 3D globe of monthly temperature anomaly vs. the 1880-1900 preindustrial baseline (NASA GISTEMP v4), with share of land and of population above 1.5°C, month-of-year playback 1880-2026.
- 2026-09-12 Globe built (GISTEMP v4 through Aug 2026, GHS-POP 2025), pipeline in src/climateglobe, live on GitHub Pages.
- 2026-09-12 Step 1 confirmed by Eric. Next: 2a, waiting for the slug and draft.
- 2026-09-12 Step 2a opened, slug climate-globe. Waiting for Eric's draft.
- 2026-09-12 Step 2a confirmed by Eric. Next: 2b, Eric edits POST.md directly.
- 2026-09-12 Step 2b confirmed by Eric. Next: 2c slice markup.
- 2026-09-12 Step 2c confirmed by Eric. Next: 2d hero.
- 2026-09-12 Step 2d confirmed by Eric. Next: 2e SEO.
- 2026-09-12 Step 2e confirmed by Eric. Next: 2f push to Prismic.
- 2026-09-12 Step 2f confirmed by Eric. Next: 2g Mailchimp teaser.
- 2026-09-12 Step 2g confirmed by Eric. Post complete. Prismic draft aqWeixIAACwALva_ in the Migration Release, dated 2026-09-13 19:00 ET.
- 2026-09-17 Step back to 1: reopened Step 1 to add a NASA 1951-1980 baseline toggle after a LinkedIn comment on sparse 1880-1900 data. Also planned: a social follow-up post thanking the commenter. 2a-2g stale.
- 2026-09-17 NASA 1951-1980 baseline toggle live (view starts in 1951). Eric closed Step 1 and chose not to re-run 2a-2g: the post embeds the live globe, so the toggle shows without a re-push. Post complete. LinkedIn reply saved in SOCIAL.md.
- 2026-09-17 POST.md updated for the NASA baseline toggle (Step 9, limitation note, 4 new common questions); Eric accepted all 10 edits. Re-pushed to Prismic: draft aqWeixIAACwALva_ updated in the Migration Release.
- 2026-09-17 Coverage research after a second round of LinkedIn criticism: measured GHCN station counts, ICOADS ocean coverage and NASA's published uncertainty. Added Step 0 to POST.md (what NASA does before we get the file), fixed the bucket-correction answer to include land homogenization, added a measured-vs-filled question. Process gained a source coverage check before the Step 1 tie-out.
- 2026-09-18 Step 0 wording tightened: every cell is an estimate, not only gap filling. Re-pushed to Prismic. Eric published the Migration Release and is pushing this version live. No further changes for now. Open idea, not started: a coverage layer on the globe showing where a month had no nearby measurement.
- 2026-12-28 Redesign: climate-globe moved to the new site design (new cover, 2 approved text edits). POST.md now follows the live page's wording. Pushed to Prismic as a draft in the Migration Release; Eric publishes it. New pictures are in images/v2/.
- 2026-12-28 Data refresh: NASA GISTEMP through November 2026 (was August). Globe opens on the latest month in the file on its own. Eric approved 31 edits to POST.md; cover redrawn for November; draft pushed to the Migration Release. November 2026: +1.97C vs 1880-1900, 76% of land and 84% of people above 1.5C; 10-year average +1.34C. Numbers matched by a separate recomputation. EMAIL.md, SOCIAL.md and the August video were left as they were.
