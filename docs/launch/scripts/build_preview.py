"""Build the README bank GIF from the delivered launch film."""

import re
import subprocess
from pathlib import Path

PROJECT = Path(__file__).resolve().parents[1]
OUT = PROJECT.parent / "assets"
LIMIT = 2.5 * 1024 * 1024


def run(*args):
    subprocess.run(["ffmpeg", "-y", "-v", "error", *map(str, args)], check=True)


def scene_times():
    """Return the start of every scene in index.html, keyed by id."""
    html = (PROJECT / "index.html").read_text()
    times = {}
    for tag in re.findall(r"<div [^>]*data-composition-src[^>]*>", html):
        scene = re.search(r'id="([^"]+)"', tag)[1]
        times[scene] = float(re.search(r'data-start="([^"]+)"', tag)[1])
    return times


def main():
    video = OUT / "nudge-launch.mp4"
    if not video.is_file():
        raise SystemExit("Render the launch MP4 first.")
    times = scene_times()
    # Scenes overlap by a short crossfade. Skip the bank's fade in and stop
    # where the YouTube scene starts, so the GIF shows only the bank.
    start = times["bank"] + 0.3
    duration = times["youtube"] - start
    gif = OUT / "nudge-demo.gif"
    for fps, width, colors in [
        (12, 960, 128),
        (10, 960, 128),
        (10, 880, 128),
        (10, 880, 96),
        (8, 800, 96),
    ]:
        filters = (
            f"fps={fps},trim=duration={duration - 0.4},"
            f"tpad=stop_mode=clone:stop_duration=0.4,scale={width}:-1:flags=lanczos,split[a][b];"
            f"[a]palettegen=max_colors={colors}:stats_mode=diff[p];"
            "[b][p]paletteuse=dither=bayer:bayer_scale=3:diff_mode=rectangle"
        )
        run(
            "-ss", start, "-t", duration, "-i", video,
            "-filter_complex", filters, "-an", "-loop", 0, gif,
        )
        if gif.stat().st_size < LIMIT:
            break
    size = gif.stat().st_size
    assert size < LIMIT, f"GIF is too large: {size} bytes"
    print(f"Created a {duration:.2f}-second bank GIF ({size / 1024:.0f} KiB).")


if __name__ == "__main__":
    main()
