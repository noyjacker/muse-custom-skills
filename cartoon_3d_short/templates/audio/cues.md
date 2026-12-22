# The Bridge That Fell for a Song - soundtrack cue sheet

All sound is original: synthesized in numpy/scipy by `sfx_gen.py` / `instruments.py`, placed by `sfx.py` / `music.py`, mixed by `mix.py`.
Voice = `voice/voice.wav`, gain only (no EQ, no compression, no pitch).

`mix.py` regenerates this sheet when it re-runs, overwriting this summary and restoring the full 358-row SFX table inline.

## Files
| file | content |
|---|---|
| `mix.wav` | final mix, 48 kHz, stereo, 24-bit, 3,240,000 samples = 67.500 s |
| `stem_voice.wav` / `stem_music.wav` / `stem_sfx.wav` | stems at mix gain (they sum to the mix before the master limiter) |

## Master loudness (own BS.1770-4 meter)
- Integrated **-15.0 LUFS**, true peak **-1.2 dBTP**, LRA 2.6 LU, max momentary -9.0 LUFS, max short-term -12.5 LUFS
- Stems: voice -15.4 LUFS, music -25.8 LUFS, sfx -29.1 LUFS (voice gain +1.20 dB, same gain on every stem)
- Master limiter (4x oversampled look-ahead, ceiling -1.2 dBTP): max gain reduction 1.45 dB, active (>0.1 dB) on 3.53 % of samples, >0.5 dB on 0.63 %
- ffmpeg ebur128 cross-check agrees: -15.0 LUFS integrated (threshold -25.0), LRA 2.6 LU (threshold -35.0, low -16.2, high -13.6), true peak -1.2 dBFS.

## Voice on top: per-section loudness (LUFS, integrated per stem, at mix gain)
bed = music + sfx. margin = voice - bed (integrated over the section). speech median / p10 = median and 10th percentile of the 400 ms momentary margin (voice - bed) over windows centred on spoken words.

| section (shots) | time s | voice | music | sfx | bed | margin LU | speech median LU | speech p10 LU |
|---|---|---|---|---|---|---|---|---|
| hook (1) | 0.00-4.33 | -15.4 | -25.2 | -28.7 | -23.6 | 8.2 | 8.4 | 0.7 |
| town (2) | 4.33-9.43 | -15.5 | -25.7 | -29.6 | -24.2 | 8.7 | 9.6 | 2.5 |
| march (3) | 9.43-14.80 | -15.8 | -25.9 | -31.2 | -24.8 | 9.0 | 7.5 | 2.4 |
| bounce (4-5) | 14.80-21.43 | -15.4 | -25.6 | -32.0 | -24.7 | 9.2 | 8.7 | 4.6 |
| whistle (6) | 21.43-27.43 | -16.0 | -25.5 | -30.7 | -24.3 | 8.4 | 9.0 | 2.6 |
| groan (7) | 27.43-32.90 | -14.0 | -24.6 | -27.2 | -22.7 | 8.7 | 9.9 | 2.3 |
| snap+fall (8) | 32.90-37.80 | -15.1 | -29.0 | -24.3 | -24.2 | 9.1 | 9.0 | 2.6 |
| water (9-10) | 37.80-43.43 | -15.6 | -59.7 | -33.7 | -33.7 | 18.1 | 17.2 | 12.1 |
| sway (11) | 43.43-47.03 | -15.3 | -27.5 | -35.8 | -26.9 | 11.6 | 11.1 | 7.4 |
| swing (12) | 47.03-54.00 | -15.7 | -27.3 | -36.1 | -26.7 | 11.0 | 10.5 | 5.1 |
| march2 (13) | 54.00-57.83 | -15.2 | -25.7 | -31.8 | -24.8 | 9.6 | 9.8 | 5.9 |
| rule (14) | 57.83-62.10 | -14.3 | -26.5 | -28.7 | -25.0 | 10.7 | 10.3 | 1.1 |
| tourists (15) | 62.10-67.50 | -15.4 | -26.3 | -26.8 | -23.6 | 8.2 | 7.5 | 1.0 |

## Music map (original march, Bb major, 120 bpm: quarter note = footfall)
Music target per section, LU under the voice (after a -3 dB speech duck keyed from words.json): hook -9.5, town -10.5, march -10.0, bounce -10.0, whistle -9.5, tension -10.0, sway -12.0, swing -11.5, march2 -10.5, rule -11.5, tourists -11.0. Applied section gains (dB): hook -7.6, town -3.2, march -6.8, bounce -7.1, whistle -6.0, tension -6.2, sway -7.2, swing -6.5, march2 -4.9, rule -3.4, tourists -7.2, dropout -6.2.

Rides (music only, dB): 3.65-4.30 s -3.0, 26.95-27.36 s -2.0, 32.20-32.77 s -4.0, 61.25-61.98 s -3.0 - so quiet sentence-final words stay on top and the band blooms in the gaps after them. The hook's last two footfalls (3.5, 4.0) are also 3 dB lower in the SFX for '...walking across it.'

| time s | frame | music |
|---|---|---|
| 0.00 | 0 | hook: theme A1-A2 tutti, 7 whistlers, tuba/after-beats/snare; snare fill 3.0-4.3 under 'across it.' |
| 4.33 | 130 | Bb button + light clash exactly on the white flash (frame 130), then the band is gone |
| 5.00 | 150 | story: theme A1-A2 light (glock + fife, tuba on 1/3, horns on 2/4, light snare) |
| 9.00 | 270 | full band: theme A3-A8 (cymbal), boots are the bass drum |
| 15.00 | 450 | tuba switches to bouncing octaves as the bridge starts bouncing |
| 21.00 | 630 | vamp bar, no melody: room for 'Somebody starts whistling' |
| 22.25 | 668 | solo whistler: 3-note pickup D-Eb-F into theme A on 23.0 (in Bb, on the beat) |
| 23.75 | 712 | the column joins the whistling (8 more whistlers by 24.75) |
| 29.22 | 877 | whistlers falter one by one (pitch droops, 29.2-29.7): faces turn nervous |
| 29.50 | 885 | tension: F7 pedal, tuba eighths, snare drive |
| 31.00 | 930 | chromatic climb F7 - F#dim7 - Gm - G#dim7, glock ticking 16ths, snare roll crescendo |
| 33.00 | 990 | DEAD STOP on 'Then,' - music silent through the bolt, the drop and the two-feet-deep joke |
| 43.43 | 1303 | warm return: pad Bb - Eb/Bb - Bb - F7, soft low brass, vibes pendulum on each sway extreme (84 bpm) |
| 47.24 | 1417 | music-box waltz (116 bpm, 3/4): one bar per swing cycle, pizzicato oom-pah-pah |
| 48.79 | 1464 | pushes 48.79 / 50.34 / 51.89 / 53.44 = downbeats (tiny triangle ting), melody climbs each bar |
| 53.62 | 1609 | music-box run up 'higher and higher' into the march |
| 54.00 | 1620 | march returns soft and golden, 6 whistlers, theme A1-A2 |
| 58.85 | 1766 | snare roll pp-mf into the rule |
| 59.79 | 1794 | brass stab Bb + timpani on hammer blow 1 ('rule'), F on blow 2 ('Never'), Bb + cymbal on blow 3 ('step') |
| 62.00 | 1860 | relaxed tourist version: swung, laid-back vibes melody, walking pizzicato bass, brushes |
| 67.00 | 2010 | final Bb chord on 'tourists' (66.72-67.24), rings out, faded to silence at 67.5 |

## SFX summary (358 events)
Level convention: every EVENT has a naive level (LU vs the voice stem, as the event's max momentary loudness); applied = naive - 6 dB (standard mix rule) + distance/intensity offsets. BEDS are integrated loudness, not reduced. 'mix LUFS' = the event's max momentary loudness in the final mix (voice stem = -15.4 LUFS integrated). Column sounds also get the camera-distance low-pass and more valley reverb.

Repeating layers, placed per footfall/step and levelled by camera distance and intensity:
- `stomp` x78, naive -8 LU: 74 boots in step every 0.5 s from 0.0 to 34.5 s, then again 54.0-57.5 s (march2); intensity x1.00 in the story march, rising x1.01-x1.50 through whistle/groan/snap and x1.09-x1.30 in march2, x1.41-x1.50 in the hook.
- `deck_flex` x56, naive -10 LU: deck flex whump + plank creak + hangers on the same footfalls, hook 0.0-4.0 s (bounce amp 0.34-0.49), bounce-to-snap 15.5-34.5 s (amp 0.02 growing to 0.54), march2 54.0-57.5 s (amp 0.16-0.24).
- `stroll_step` x147, naive -9 LU, 62.021-67.413 s: tourist footsteps out of step, 24 strollers at their own pace, applied -25.0 to -20.9 LU, panning across as the camera moves.
- `whoosh_cam` x14, 1.6-65.4 s (applied -18.0 LU in the hook, -17.0 LU after) and `whoosh_xfade` x5, 43.433-62.100 s (applied -18.0 LU): camera moves and crossfades.
- `sway_creak` x5, 43.757-46.614 s, applied -18.0 LU, pan alternating -0.20/+0.20: the bridge swaying by itself (0.7 Hz), a long soft creak at each extreme.
- Swing: `swing_push` x4 at 48.79 / 50.34 / 51.89 / 53.44 s, applied -20.0 LU, pan +0.10 (hands on the back + chain jingle); `swing_squeak` x9, 47.628-53.828 s, pan +0.15, applied -25.4 LU at 6 deg arc rising to -18.0 LU at 50 deg.
- Bolt: `bolt_strain` x4 at 33.0 / 33.5 / 34.0 / 34.5 s, pan -0.15, applied -18.0 / -17.0 / -16.0 / -15.0 LU; `bolt_tick` x3 at 34.310 / 34.470 / 34.570 s, applied -20.0 LU; `bolt_land` x2 at 35.550 s (pan -0.50) and 35.670 s (pan +0.10), applied -22.0 LU, tink, tink-tink on the bank.
- `groans` x3 in the shallows: 40.420 s applied -18.0 LU, 41.950 s and 42.700 s applied -24.0 LU.
- Hammer: `hammer_swish` x3 (59.700 / 60.240 / 61.600 s, applied -26.0 LU) before `hammer` x3 at 59.790 / 60.330 s (applied -11.0 LU) and 61.690 s (applied -10.0 LU), pan +0.30, steel 'tink' + board 'thock' + post.

Ambience beds (integrated, not reduced): `amb_day` -30 LU from 0.0 s, daytime valley air - breeze, river below, sparrows, tower flags (shots 1-8); `amb_water` -19 LU from 36.950 s, river around the soldiers - flow, babble, lapping, sloshes, drips (shots 9-10); `amb_golden` -29 LU from 43.300 s, golden-hour calm - soft breeze, blackbird phrases, faint crickets, distant river (shots 11-13); `amb_bank` -26 LU from 57.700 s, river bank - river close by, breeze, sparrows (shot 14); `amb_town` -29 LU from 61.950 s, town day air on the rebuilt bridge - breeze, sparrows, flags, river (shot 15).

Story cues (time s, applied LU, mix LUFS):
- 0.000 `chain_groan_hook` -16.0 / -31.4, pan -0.30: chains groaning under the bouncing column (hook).
- 4.333 `crowd_murmur` -16.0 / -31.5: townsfolk on both banks, murmur of ~22 voices, a few early hurrahs (shot 2); same instant `flash_whoosh` -11.0 / -26.4: reverse swell into the white flash (frame 130) + soft low whoomp.
- 7.600 `crowd_cheer` -12.0 / -27.5: townsfolk cheer on 'pride of the whole town' - hurrahs, kids, applause swell.
- 16.000 `bounce_first` -20.0 / -35.4: first big flex 'boing' + long plank groan, the bridge starts bouncing (faces react 16.17).
- 28.900 `chain_groan` -12.0 / -27.4, pan -0.35: suspension chains groaning, rising in pitch and strength with each footfall (28.9 to snap); 29.950 `chain_groan_swell` -10.0 / -25.4, pan -0.35: chains groan out loud right after the word 'groaning,' swelling on footfalls 30.0 + 30.5.
- 34.620 `bolt_snap` -6.0 / -21.4, pan -0.20, naive 0 LU (the loudest event): crack + two halves ringing as they fly (Doppler drop) + release thunk + chain jolt; same instant `chain_whip` -10.0 / -25.4, pan -0.40: snapped backstay whips up, swish + rattle along the chain + clank as it flops.
- 34.870 `column_halt` -22.0 / -37.5: column stops dead, boots scuff and shuffle.
- 35.800 `timber_tear` -12.0 / -27.4, pan +0.10: near half tears loose, huge timber creak + splintering peaking as it lets go (DROP0 36.35).
- 36.950 the drop lands: `fall_air` -14.0 / -29.4 (air rush of the falling deck, DROP0 36.35 to DROP1 36.95), `splash_big` -8.0 / -23.4 (thump, slap, water body, bubble cloud, spray raining back, 6 sources along the deck), `wood_crack` -10.0 / -25.4 (deck slams the water, splintering crack + timber boom), 36.970 `oofs` -10.0 / -25.4 (74 men landing in two feet of water, a dozen 'oof' / 'ugh' / 'oh' / 'ow'), 37.050 `debris` -18.0 / -33.4 (planks and kit clattering into the shallows).
- 62.000 `town_murmur` -17.0 / -32.6: townsfolk chatting on the banks (shot 15).

## Detail Files
- `~/workspace/custom-skills/cartoon_3d_short/templates/audio/cues-sfx-events.md` — all 358 SFX events exactly as generated (#, time, frame, cue, description with shot/camera distance/bounce amp/stomp multiplier/arc, naive LU, applied LU, mix LUFS, pan). Open with `muse.read` when an individual event's timing or level matters, or to check a rebuild against the original placement.
