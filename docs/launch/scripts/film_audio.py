"""Write the film's music, voice and sound cues into index.html.

Each cue names the picture time of the hit; the clip starts early by the
file's measured peak so the sound lands one frame after the picture.
"""

import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
FRAME = 1 / 60

# file, peak (s), length (s), default volume
SFX = {
    "click-b": ("assets/sounds/remix/click-b.mp3", 0.144, 0.38, 0.75),
    "click-c": ("assets/sounds/remix/click-c.mp3", 0.173, 0.42, 0.7),
    "whoosh-a": ("assets/sounds/remix/whoosh-a.mp3", 0.059, 0.45, 0.32),
    "whoosh-d": ("assets/sounds/remix/whoosh-d.mp3", 0.212, 0.8, 0.34),
    "whoosh-e": ("assets/sounds/remix/whoosh-e.mp3", 0.250, 0.93, 0.3),
    "pop-a": ("assets/sounds/remix/pop-a.mp3", 0.040, 0.14, 0.5),
    "start": ("assets/sounds/start.wav", 0.003, 0.15, 0.38),
    "listen": ("assets/sounds/listen.wav", 0.063, 0.155, 0.5),
    "success": ("assets/sounds/success.wav", 0.173, 0.305, 0.42),
    "attention": ("assets/sounds/attention.wav", 0.003, 0.19, 0.32),
}

# (pic# (picture time, sound, volume override or None)
CUES = [
    # Hook: three missed clicks by hand, then Nudge's click and the hand-off.
    (0.469, "click-c", 0.45), (1.172, "click-c", 0.45), (1.875, "click-c", 0.45),
    (5.62, "whoosh-a", None), (6.094, "click-b", None), (6.9, "whoosh-e", 0.3),
    # Reveal: the pointer nudges the wordmark.
    (7.92, "click-b", 0.4),
    # Wake: the spoken chip pulses.
    (12.19, "listen", None),
    # Bank.
    (18.75, "start", None), (20.275, "whoosh-d", 0.28),
    (21.5625, "click-b", None), (23.4375, "click-c", None), (25.3125, "click-b", None),
    (26.33, "success", None),
    # YouTube.
    (30.0, "start", None), (32.775, "whoosh-d", 0.28),
    (36.5625, "click-c", None), (38.4375, "click-b", None), (39.83, "success", None),
    # Jev.
    (45.0, "click-c", 0.5), (45.925, "whoosh-e", 0.26), (53.4375, "pop-a", None),
    (56.719, "click-b", None),
    # Mail.
    (62.8125, "click-b", None), (65.6, "attention", None), (70.3125, "click-c", 0.5),
    (73.1, "attention", None), (75.469, "click-c", 0.5), (77.344, "click-b", None),
    (78.25, "success", None),
    # Outro.
    (80.625, "whoosh-e", 0.3), (81.245, "click-b", 0.45),
]

# Typing accents: (start, length, volume)
TYPING = [(33.8, 1.4, 0.26), (68.09, 0.6, 0.34), (70.78, 2.3, 0.26)]

# Nudge's spoken prompts: (start, file, rate, length of source to use)
VOICE = [
    (65.75, "assets/sounds/voice-draft.mp3", 1.15, 3.6),
    (73.25, "assets/sounds/voice-send.mp3", 1.0, 0.98),
]

DURATION = 87.15
DUCK = [(65.69, 68.95), (73.19, 74.3)]


def music_automation() -> str:
    points = [(0.0, 1.0)]
    for a, b in DUCK:
        points += [(a - 0.12, 1.0), (a, 0.3), (b, 0.3), (b + 0.25, 1.0)]
    body = ",".join(f'{{"t":{t:.3f},"v":{v}}}' for t, v in points)
    return '{"version":1,"lanes":[{"target":"volume","points":[' + body + "]}]}"


def tags() -> list[str]:
    out = [
        f"<audio id=\"music\" class=\"clip\" src=\"assets/music/film-bed.wav\" data-start=\"0\" "
        f"data-duration=\"{DURATION}\" data-track-index=\"10\" data-volume=\"0.9\" "
        f"data-automation='{music_automation()}'></audio>"
    ]
    for i, (start, src, rate, length) in enumerate(VOICE):
        out.append(
            f'<audio id="voice-{i}" class="clip" src="{src}" data-start="{start:.3f}" '
            f'data-duration="{length / rate:.3f}" data-playback-rate="{rate}" '
            f'data-track-index="11" data-volume="1.0"></audio>'
        )
    for i, (start, length, vol) in enumerate(TYPING):
        out.append(
            f'<audio id="type-{i}" class="clip" src="assets/sounds/typing.mp3" data-start="{start:.3f}" '
            f'data-duration="{length:.3f}" data-media-start="0.2" data-track-index="12" '
            f'data-volume="{vol}" data-fade-out="0.12"></audio>'
        )
    lanes = [13, 14, 15]
    for i, (t, name, vol) in enumerate(CUES):
        src, peak, length, base = SFX[name]
        start = max(0.0, t - peak + FRAME)
        out.append(
            f'<audio id="sfx-{i}" class="clip" src="{src}" data-start="{start:.3f}" '
            f'data-duration="{length:.3f}" data-track-index="{lanes[i % 3]}" '
            f'data-volume="{vol if vol is not None else base}"></audio>'
        )
    return out


def main() -> None:
    index = ROOT / "index.html"
    html = index.read_text()
    block = "<!--AUDIO-->\n" + "\n".join(tags()) + "\n<!--/AUDIO-->"
    if "<!--/AUDIO-->" in html:
        html = re.sub(r"<!--AUDIO-->.*?<!--/AUDIO-->", block, html, flags=re.S)
    else:
        html = html.replace("<!--AUDIO-->", block)
    index.write_text(html)
    print(f"wrote {len(CUES)} cues, {len(TYPING)} typing, {len(VOICE)} voice")


if __name__ == "__main__":
    main()
