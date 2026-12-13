"""Rebuild assets/music/film-bed.wav from the source track.

"Be Happy" runs at 128 bpm with downbeats at 1.4125 + 1.875 k seconds.
The film splices whole bars so every cut lands on the grid:

  film 0.00-3.75    bars 3-4    groove under the missed clicks
  film 3.75-7.50    bars 16-17  the track's own dropout, then its rebuild
  film 7.50-80.625  bars 27-65  first drop through the mail scene
  film 80.625-86.25 bars 69-71  a fresh phrase for the outro
  film 86.25-87.15  bar 72      its first beat, faded out
"""

import subprocess
import tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SOURCE = ROOT / "assets" / "music" / "be-happy-source.mp3"
OUTPUT = ROOT / "assets" / "music" / "film-bed.wav"
FIRST_DOWNBEAT = 1.4125
BAR = 1.875
EDGE = 0.006  # click-free fade at each splice


def bar(k: int) -> float:
    return FIRST_DOWNBEAT + BAR * k


SEGMENTS = [(bar(3), 2 * BAR), (bar(16), 2 * BAR), (bar(27), 39 * BAR), (bar(69), 3 * BAR)]
TAIL = (bar(72), 0.9, 0.12, 0.78)  # start, length, fade start, fade length


def cut(path: Path, start: float, length: float, fade: str) -> None:
    subprocess.run(
        ["ffmpeg", "-loglevel", "error", "-y", "-ss", f"{start}", "-t", f"{length}",
         "-i", str(SOURCE), "-ar", "48000", "-ac", "2", "-af", fade, "-c:a", "pcm_s16le", str(path)],
        check=True,
    )


def main() -> None:
    with tempfile.TemporaryDirectory() as tmp:
        parts = []
        for i, (start, length) in enumerate(SEGMENTS):
            path = Path(tmp) / f"s{i}.wav"
            cut(path, start, length, f"afade=t=in:d={EDGE},afade=t=out:st={length - EDGE}:d={EDGE}")
            parts.append(path)
        start, length, fade_at, fade_len = TAIL
        tail = Path(tmp) / "tail.wav"
        cut(tail, start, length, f"afade=t=in:d={EDGE},afade=t=out:st={fade_at}:d={fade_len}:curve=exp")
        parts.append(tail)
        listing = Path(tmp) / "list.txt"
        listing.write_text("".join(f"file '{p}'\n" for p in parts))
        subprocess.run(
            ["ffmpeg", "-loglevel", "error", "-y", "-f", "concat", "-safe", "0", "-i", str(listing),
             "-c:a", "pcm_s16le", str(OUTPUT)],
            check=True,
        )
    print(f"wrote {OUTPUT.relative_to(ROOT)}")


if __name__ == "__main__":
    main()
