# The Bridge That Fell for a Song - SFX events (index)

Detail file for `cues.md` in this directory: all 358 placed SFX events, exactly as generated, for rebuild and QA checks. Read `cues.md` first for the mix, loudness, music map, level convention, and the key story cues. This file is the index; the event rows themselves live in the three detail files listed at the end, split chronologically so each opens whole. Open the one covering the event whose time, frame, level, or pan matters.

Each row gives: event #, time (s), frame, cue, what it is (with shot, camera distance, bounce amplitude, stomp multiplier, or swing arc where they apply), naive LU, applied LU, mix LUFS, and pan. Ambience beds are marked `(bed, integrated)` in the cue name.

Note: `mix.py` regenerates `cues.md` when it re-runs, restoring the full 358-row table inline there. If it has re-run since, check this index and its detail files against that fresh table before trusting an individual row.

## What is in the table

Repeating layers dominate the count:

| cue | count | time s | notes |
|---|---|---|---|
| `stroll_step` | 147 | 62.021-67.413 | tourist footsteps out of step, 24 strollers at their own pace |
| `stomp` | 78 | 0.000-57.500 | 74 boots in step every 0.5 s to 34.5 s, again 54.0-57.5 s |
| `deck_flex` | 56 | 0.000-57.500 | deck flex whump + plank creak + hangers on the footfalls, 0.0-4.0, 15.5-34.5 and 54.0-57.5 s |
| `whoosh_cam` | 14 | 1.600-65.400 | camera moves |
| `swing_squeak` | 9 | 47.628-53.828 | swing hanger squeak, arc 6-50 deg |
| `whoosh_xfade` | 5 | 43.433-62.100 | crossfades |
| `sway_creak` | 5 | 43.757-46.614 | bridge swaying by itself (0.7 Hz), pan alternating -0.20/+0.20 |
| `bolt_strain` | 4 | 33.000-34.500 | bolt jerks with each footfall, pan -0.15 |
| `swing_push` | 4 | 48.790-53.440 | hands on the back + chain jingle, pan +0.10 |
| `bolt_tick` | 3 | 34.310-34.570 | metal fatigue ticks, pan -0.15 |
| `groans` | 3 | 40.420-42.700 | hurt soldiers in the shallows |
| `hammer_swish` / `hammer` | 3 / 3 | 59.700-61.690 | nailing the sign, pan +0.30 |
| `bolt_land` | 2 | 35.550-35.670 | bolt halves landing on the bank, tink, tink-tink |

The remaining 22 events are singletons: the five ambience beds (`amb_day` 0.000, `amb_water` 36.950, `amb_golden` 43.300, `amb_bank` 57.700, `amb_town` 61.950) and the story cues - `chain_groan_hook` (0.000), `crowd_murmur` and `flash_whoosh` (4.333), `crowd_cheer` (7.600), `bounce_first` (16.000), `chain_groan` (28.900), `chain_groan_swell` (29.950), `bolt_snap` and `chain_whip` (34.620), `column_halt` (34.870), `timber_tear` (35.800), the drop landing at 36.950 (`fall_air`, `splash_big`, `wood_crack`, then `oofs` 36.970 and `debris` 37.050), and `town_murmur` (62.000). `cues.md` gives their levels and descriptions; the detail files give their exact rows.

## Detail Files

- `~/workspace/custom-skills/cartoon_3d_short/templates/audio/cues-sfx-events-001-120.md` - events 1-120 (0.000-31.000 s): hook, town, march, bounce, whistle and the groan build. Open with `muse.read` when an individual event in that range matters, or to check a rebuild against the original placement.
- `~/workspace/custom-skills/cartoon_3d_short/templates/audio/cues-sfx-events-121-240.md` - events 121-240 (31.500-63.246 s): bolt strain and snap, the fall and splash, sway, swing, golden march, sign hammering and the first tourist steps. Open with `muse.read` when an individual event in that range matters, or to check a rebuild against the original placement.
- `~/workspace/custom-skills/cartoon_3d_short/templates/audio/cues-sfx-events-241-358.md` - events 241-358 (63.247-67.413 s): tourist stroll to the end, with camera moves at 63.500 s and the closing crane-out at 65.400 s. Open with `muse.read` when an individual event in that range matters, or to check a rebuild against the original placement.
