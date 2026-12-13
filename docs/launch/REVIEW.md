# Launch film review

This cut returns to the original film's pacing and structure. It keeps two things from the shorter remix: Jev's pinned picks with confidence on each click, and the Peek and Jev wording. Everything else was rebuilt.

## Changes from the original cut

| Area | Change |
| --- | --- |
| Type | Inter 4 replaces Outfit. Headlines are 84 px with tight tracking, close to the reference launch videos the user supplied. |
| Layout | One off-white world. Pages sit in floating browser windows, and the camera moves in for each click. When the camera is close, the line moves to a caption pill. |
| Flow | Scenes lift out as the next one rises in. The pointer carries across the hook, reveal and wake. The Nudge bar stays in place from the wake shot into the bank request. The mail panel crops onto its review card instead of cutting. |
| Pointer | 270 px in the reveal and outro, about the wordmark's cap height. |
| Wake | The pulsing "Hey Nudge" chip with voice bars is back. |
| Bank and mail | Redesigned demo pages, a retail bank and a webmail client, re-recorded with real Jev and Gemini calls. |
| Pace | 87.15 seconds, between the 108-second original and the 57-second remix. YouTube playback holds for about 3.5 seconds and every line holds long enough to read. |
| Music | "Be Happy" at 128 bpm, spliced in whole bars so every click lands on a beat. |

## Review passes

Snapshots at 42 times across the film and a one-per-second contact sheet of the delivery file were inspected. They caught three faults, all fixed:

- The 2x Playwright recordings mixed three frame types. scripts/normalize_recording.py rebuilds clean frames.
- Clips sharing one source file could show another clip's frame. Each bank and mail segment is now its own file. The YouTube clips still share one file and render correctly.
- Overlapping push transitions read as a muddy crossfade, so the incoming window now rises 0.2 seconds later.

The Send confirmation now leaves at the recorded approval, because the recording closes the card on that frame.

A second pass after review notes:

- Two mail recording frames came in narrower, with a grey strip on the right. They showed at about 1:04 and 1:13. The normalizer now repeats the previous frame for them.
- The confirmation card clip began four frames before the card appeared, so it flashed the previous panel. It now starts on the card.
- Captions moved from the bottom-left to a dark centred pill with an icon per actor, in place of the blue dot.
- The Jev shot zooms less and more slowly. The frame darkens around the candidates and the explanation sits at the top in white with the TypeSafe mark.
- Every spoken request has moving voice bars, like the wake chip.
- Done checks are centred on the capitals and blue instead of green. The winning Jev bar is blue too.
- Headlines animate letter by letter, and key words settle into blue. The wordmark tracking is a little looser.
- The approval and edit caption icons did not load in the delivery render and left an empty circle. They now come from the stylesheet.
- The Jev shot pushes in to 2.2× with the candidates and bars centred, and the bars sit on a dark card so they read.
- The Labels clip ran out before the scene ended, so the issues page flashed back. The last Labels frame now holds under it.

## Verification

| Check | Result |
| --- | --- |
| HyperFrames check | Passed, with no errors or warnings. |
| Delivery file | H.264 1920 × 1080 at 60 fps, 5,229 frames, AAC audio, 87.15 seconds. A full ffmpeg decode passed. |
| Loudness | -17.0 LUFS integrated, -5.8 dBFS peak. |
| Captures | The bank run downloaded October-2026-statement.pdf in 3 steps. The mail run reached the approved local Send with the edited subject. |

The mix was measured, not heard. Listen before sharing.

A cleanup pass after the review:

- The README banner and GIF now show the redesigned bank, and the banner's pointer targets the new Statements tab. The terminal screenshot renders the November README capture's log, the same run as the interface diagram, so their numbers match.
- build_preview.py reads scene starts from index.html, so the scene crossfades no longer stop it.
- Every README graphic uses Inter. Outfit, the "Inspired" tracks, the old film builder and about 25 clips cut for the earlier film were removed.
