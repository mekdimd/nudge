# Nudge launch film

Explain computer control for people with limited dexterity. Show the missed-click problem, introduce Nudge, then demonstrate the wake word, a bank statement download, a YouTube tutorial, Peek and Jev, and an email the person reviews before Nudge sends it. Each frame has one place to look.

## Picture and sound

1920 × 1080, 60 fps, 87.15 seconds, 5,229 frames. One off-white world, #f4f4f1, with #0f1012 type and Nudge's blue, #4f8ef7. Every line is Inter 4. Headlines are 84 px at weight 640 with -0.04 em tracking, which selects Inter's Display cut. "Hard to click?" is 150 px. The wordmark is 260 px at weight 700 with -0.042 em tracking. Captions sit in a dark pill centred near the bottom of the frame, 38 px, with an icon for who acts: Nudge's pointer, the TypeSafe mark for Jev, a pencil for the person's edit and a shield for approval. Requests the person speaks sit in a soft blue chip with moving voice bars. Blue checks mark results. Jev's pinned picks carry the TypeSafe mark.

Browser pages sit in a floating window with a title bar, light everywhere except the dark Jev window. The bank and mail pages show 1280 × 800 page pixels from x 320, y 260. The YouTube and Jev pages show 1280 × 712. Nudge's recorded bar is 1372 px wide and anchored at y 900, so it grows upward as the feed fills. The camera moves the stage, not the frame. Close-ups reach 1.3× to 2.0×, and the Jev push reaches 2.2×.

The motion grammar is the same in every scene. Headline words rise into place letter by letter with a short blur, and key words then settle into blue. They lift away when they leave. A window rises from below and settles. When the camera pushes in, the headline leaves and the caption pill carries the line. A scene ends by lifting everything out as the next scene rises in. The Nudge pointer carries across the hook, reveal and wake cuts. In the reveal and outro it is 270 px, about the wordmark's cap height.

Music is "Be Happy" by Tioben Neenot at 128 bpm, spliced in whole bars by scripts/film_music.py. Every scene starts on a bar line and every recorded click lands on a beat. The track drops out under "Hard to click?" and the first drop lands on the wordmark. Freesound CC0 clicks and whooshes, Nudge's own tones, typing and the two recorded approval prompts accompany visible actions. The music ducks under the prompts. The mix targets -17 LUFS. See [asset credits](ASSETS.md).

## Shots

| Time | Scene | Focal point |
| --- | --- | --- |
| 0 to 7.5 | Three missed clicks on Statements, "Hard to click?", Nudge's pointer clicks it | Hand, then the question, then the pointer |
| 7.5 to 11.25 | "Meet Nudge" with the pointer and tagline | Wordmark and pointer as one lockup |
| 11.25 to 16.875 | "Say "Hey Nudge" to start." with the pulsing spoken chip, then "Then say what you need." | The chip, then the listening bar |
| 16.875 to 28.125 | Bank request, Jev at work in the bar, three clicks with their recorded picks, "Statement downloaded." | Bar, then each target and its pick |
| 28.125 to 43.125 | YouTube request, Gemini drafting, search, two clicks with picks, 3.5 seconds of playback | Bar, search field, results, the player |
| 43.125 to 60 | "Curious how Nudge chooses?", Peek click, debug boxes, Jev's example probabilities, the Labels click | Peek, the boxes, the bars, Labels |
| 60 to 80.625 | Email request, Compose, Gemini drafting in the panel, review card with the subject edit, typing, Send approval, Send, "Message sent." | Panel, card, compose window, toast |
| 80.625 to 87.15 | Wordmark, pointer, tagline and repository | Closing lockup |

Text holds: the Peek line holds 3.1 seconds, the Jev line 3.05 seconds, each review caption at least 1.8 seconds, the approval line 3.1 seconds and each done headline 1.45 to 2.0 seconds.

## Recorded behavior

Real Jev and Gemini clients operate Chrome through the recording adapter. The bank and mail runs were recorded on December 12, 2026 against the redesigned demos. The bank downloads a sample PDF. Mail stores a local result without sending email. YouTube and Jev use the November recordings.

The bank and mail recordings were captured at device scale 2. Playwright wrote a mix of frame types, so scripts/normalize_recording.py rebuilds clean 1280 × 800 frames. It fills the rows some frames lack from the latest complete frame. The bank and mail scenes cut each page segment into its own file because clips that share one source can show the wrong frame in HyperFrames 0.9.47. The four YouTube clips still share youtube-action.mp4, and their frames were checked in the render.

Picks pinned over the bank, YouTube and mail pages show the recorded Jev label and confidence. The Jev scene's bars are example probabilities and say so. Waiting is trimmed, segments are retimed so clicks land on beats, and the pointer reconstructs recorded target coordinates. The film is not a benchmark.

## Design constraints

No split screens, gradient washes, glass cards or feature grids. No real bank or Google logos. Headlines never sit over a zoomed page, except in the Jev shot, where the frame goes dark around the candidates and the lines sit in white above them. Hold every line long enough to read.
