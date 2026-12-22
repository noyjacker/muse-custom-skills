# The Bridge That Fell for a Song - SFX events

All 358 SFX events in the final mix, in time order (0.000-67.413 s, frames at 30 fps). This file is the summary and index; every event row verbatim — #, time, frame, cue, description, naive/applied LU, mix LUFS, pan — is in the four detail files below, split by story section. The loudness report, music map and per-section voice margins are in `cues.md` in this folder. `mix.py` regenerates the full 358-row table into `cues.md` on each run, overwriting that file's summary; it does not write this file or the detail parts, so re-extract them after a mix change.

Level convention: every event has a naive level (LU vs the voice stem, as the event's max momentary loudness); applied = naive - 6 dB (standard mix rule) + distance/intensity offsets. Beds are integrated loudness, not reduced. Mix LUFS is the event's max momentary loudness in the final mix (voice stem = -15.4 LUFS integrated). Column sounds also get the camera-distance low-pass and more valley reverb, so a stomp's applied level tracks its shot's camera distance, which each row's description names.

## Sections

Section boundaries and names follow `cues.md`. Counts sum to 358.

| section (shots) | time s | rows | events | what happens |
|---|---|---|---|---|
| hook (1) | 0.00-4.33 | 1-22 | 22 | bouncing column close-up: stomp/deck_flex pairs, chain groan, valley bed |
| town (2) | 4.33-9.43 | 23-35 | 13 | white flash, crowd murmur and cheer, distant stomps |
| march (3) | 9.43-14.80 | 36-47 | 12 | column marching, camera closing in |
| bounce (4-5) | 14.80-21.43 | 48-75 | 28 | first big flex at 16.000, bounce amplitude growing 0.02-0.12 |
| whistle (6) | 21.43-27.43 | 76-101 | 26 | whistler's face, crane over the column, amplitude 0.13-0.25 |
| groan (7) | 27.43-32.90 | 102-126 | 25 | chains groaning louder each footfall, amplitude 0.26-0.44 |
| snap+fall (8) | 32.90-37.80 | 127-155 | 29 | bolt strain/ticks/snap, timber tear, fall, splash, oofs, debris |
| water (9-10) | 37.80-43.43 | 156-159 | 4 | groans in the shallows; golden bed starts 43.300 |
| sway (11) | 43.43-47.03 | 160-165 | 6 | bridge swaying by itself, creak at each extreme |
| swing (12) | 47.03-54.00 | 166-179 | 14 | swing squeaks and four pushes, arc 6-50 deg |
| march2 (13) | 54.00-57.83 | 180-198 | 19 | golden march returns; bank bed starts 57.700 |
| rule (14) | 57.83-62.10 | 199-213 | 15 | sign hammered up (3 blows), town bed, first tourist steps |
| tourists (15) | 62.10-67.50 | 214-358 | 145 | 24 tourists strolling out of step to the end |

Three beds start just before their section boundary, so by time they fall in the previous section: `amb_golden` (#159, 43.300), `amb_bank` (#198, 57.700) and `amb_town` (#207, 61.950, with `town_murmur` at 62.000 and the first five `stroll_step` rows before 62.10).

## Recurring cues

14 of the 36 cues repeat; the other 22 occur once (landmarks below). Ranges are min-max across the cue's rows.

| cue | n | time s | naive LU | applied LU | mix LUFS | pan |
|---|---|---|---|---|---|---|
| `stroll_step` | 147 | 62.021-67.413 | -9 | -25.0 to -20.9 | -41.0 to -36.3 | -0.38 to +0.64 |
| `stomp` | 78 | 0.000-57.500 | -8 | -27.0 to -11.5 | -42.6 to -26.9 | 0 |
| `deck_flex` | 56 | 0.000-57.500 | -10 | -29.7 to -17.1 | -45.1 to -32.5 | 0 |
| `whoosh_cam` | 14 | 1.600-65.400 | -12, then -11 | -18.0 to -17.0 | -33.4 to -32.4 | 0 |
| `swing_squeak` | 9 | 47.628-53.828 | -12 | -25.4 to -18.0 | -40.7 to -33.4 | +0.15 |
| `whoosh_xfade` | 5 | 43.433-62.100 | -12 | -18.0 | -33.4 | 0 |
| `sway_creak` | 5 | 43.757-46.614 | -12 | -18.0 | -34.8 | -0.20/+0.20 alternating |
| `bolt_strain` | 4 | 33.000-34.500 | -12 to -9 | -18.0 to -15.0 | -33.4 to -30.4 | -0.15 |
| `swing_push` | 4 | 48.790-53.440 | -14 | -20.0 | -35.4 | +0.10 |
| `bolt_tick` | 3 | 34.310-34.570 | -14 | -20.0 | -35.4 | -0.15 |
| `groans` | 3 | 40.420-42.700 | -12, then -18 | -24.0 to -18.0 | -39.8 to -33.7 | 0 |
| `hammer_swish` | 3 | 59.700-61.600 | -20 | -26.0 | -41.4 | +0.30 |
| `hammer` | 3 | 59.790-61.690 | -5, -5, -4 | -11.0 to -10.0 | -26.4 to -25.4 | +0.30 |
| `bolt_land` | 2 | 35.550, 35.670 | -16 | -22.0 | -37.4 | -0.50, +0.10 |

The patterns behind the ranges: `stomp` is 74 boots in step, its applied level set by camera distance (4-80 m) and a stomp multiplier — x1.41-1.50 in the hook, x1.00 through the story march rising to x1.50 before the snap, x1.09-1.30 in the golden march; `deck_flex` (whump + plank creak + hangers) pairs with it, scaled by bounce amplitude (0.34-0.49 in the hook, 0.02 at the story's first flex rising to 0.54 before the snap, 0.16-0.24 in the golden march); `stroll_step` is one tourist footstep per row, 24 strollers each at their own pace, panned by position. Exact per-row values are in the detail files.

## Landmarks (the 22 single-occurrence cues)

| # | time s | cue | what | naive LU | applied LU | mix LUFS | pan |
|---|---|---|---|---|---|---|---|
| 1 | 0.000 | amb_day (bed) | daytime valley air: breeze, river below, sparrows, tower flags (shots 1-8) | -30 | -30.0 | -45.4 | 0 |
| 2 | 0.000 | chain_groan_hook | chains groaning under the bouncing column (hook) | -10 | -16.0 | -31.4 | -0.30 |
| 23 | 4.333 | crowd_murmur | townsfolk on both banks: murmur of ~22 voices, a few early hurrahs (shot 2) | -10 | -16.0 | -31.5 | 0 |
| 24 | 4.333 | flash_whoosh | reverse swell into the white flash (frame 130) + soft low whoomp | -5 | -11.0 | -26.4 | 0 |
| 32 | 7.600 | crowd_cheer | cheer on 'pride of the whole town': hurrahs, kids, applause swell | -6 | -12.0 | -27.5 | 0 |
| 52 | 16.000 | bounce_first | first big flex 'boing' + long plank groan; faces react 16.17 | -10 | -20.0 | -35.4 | 0 |
| 109 | 28.900 | chain_groan | suspension chains groaning, rising in pitch and strength with each footfall (28.9 to snap) | -6 | -12.0 | -27.4 | -0.35 |
| 114 | 29.950 | chain_groan_swell | chains groan out loud right after the word 'groaning,' (swells on footfalls 30.0 + 30.5) | -4 | -10.0 | -25.4 | -0.35 |
| 143 | 34.620 | bolt_snap | BOLT SNAPS, loudest event: crack + two halves ringing as they fly (Doppler drop) + release thunk + chain jolt | 0 | -6.0 | -21.4 | -0.20 |
| 144 | 34.620 | chain_whip | snapped backstay whips up: swish + rattle along the chain + clank as it flops | -4 | -10.0 | -25.4 | -0.40 |
| 145 | 34.870 | column_halt | column stops dead: boots scuff and shuffle | -16 | -22.0 | -37.5 | 0 |
| 149 | 35.800 | timber_tear | near half tears loose: huge timber creak + splintering peaking as it lets go (DROP0 36.35) | -6 | -12.0 | -27.4 | +0.10 |
| 150 | 36.950 | amb_water (bed) | river around the soldiers sitting in it: flow, babble, lapping, sloshes, drips (shots 9-10) | -19 | -19.0 | -34.4 | 0 |
| 151 | 36.950 | fall_air | air rush of the falling deck (accelerating DROP0 36.35 to DROP1 36.95) | -8 | -14.0 | -29.4 | 0 |
| 152 | 36.950 | splash_big | BIG SPLASH: thump, slap, water body, bubble cloud, spray raining back (6 sources along the deck) | -2 | -8.0 | -23.4 | 0 |
| 153 | 36.950 | wood_crack | deck slams the water: splintering crack + timber boom | -4 | -10.0 | -25.4 | 0 |
| 154 | 36.970 | oofs | 74 men landing in two feet of water: a dozen 'oof' / 'ugh' / 'oh' / 'ow' | -4 | -10.0 | -25.4 | 0 |
| 155 | 37.050 | debris | planks and kit clattering into the shallows | -12 | -18.0 | -33.4 | 0 |
| 159 | 43.300 | amb_golden (bed) | golden-hour calm: soft breeze, blackbird phrases, faint crickets, distant river (shots 11-13) | -29 | -29.0 | -44.4 | 0 |
| 198 | 57.700 | amb_bank (bed) | river bank: river close by, breeze, sparrows (shot 14) | -26 | -26.0 | -41.4 | 0 |
| 207 | 61.950 | amb_town (bed) | town day air on the rebuilt bridge: breeze, sparrows, flags, river (shot 15) | -29 | -29.0 | -44.4 | 0 |
| 208 | 62.000 | town_murmur | townsfolk chatting on the banks (shot 15) | -11 | -17.0 | -32.6 | 0 |

## Detail Files
- `~/workspace/custom-skills/cartoon_3d_short_fahniazz/templates/audio/cues-sfx-events-1-march-and-bounce.md` — rows 1-126 verbatim (0.000-32.500 s: hook, town, march, bounce, whistle, groan). Open with `muse.read` when checking or re-placing an event before the bolt close-up, e.g. a footfall's camera distance, bounce amplitude or applied level.
- `~/workspace/custom-skills/cartoon_3d_short_fahniazz/templates/audio/cues-sfx-events-2-snap-fall-and-rule.md` — rows 127-213 verbatim (32.900-62.098 s: bolt, snap, fall, splash, water, sway, swing, golden march, sign, first tourist steps). Open with `muse.read` for any event from the snap through the rule section.
- `~/workspace/custom-skills/cartoon_3d_short_fahniazz/templates/audio/cues-sfx-events-3-tourists-early.md` — rows 214-286 verbatim (62.100-64.778 s: crossfade to the rebuilt bridge, then tourist stroll steps). Open with `muse.read` for an individual early tourist footstep's time, level or pan.
- `~/workspace/custom-skills/cartoon_3d_short_fahniazz/templates/audio/cues-sfx-events-4-tourists-late.md` — rows 287-358 verbatim (64.856-67.413 s: the remaining tourist stroll steps, to the last event). Open with `muse.read` for an individual late tourist footstep's time, level or pan.
