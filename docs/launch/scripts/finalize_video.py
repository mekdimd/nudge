"""Normalize the delivery mix and attach the required music credit."""

from pathlib import Path
import json
import subprocess
import tempfile

VIDEO = Path(__file__).resolve().parents[2] / "assets" / "nudge-launch.mp4"
CREDIT = (
    '"Be Happy" by Tioben Neenot (https://www.jamendo.com/track/1732250), '
    "edited and rearranged. Licensed under CC BY 3.0. "
    "https://creativecommons.org/licenses/by/3.0/. "
    '"Keyboard Typing Sounds" by crz1990, CC BY 3.0. '
    "https://freesound.org/people/crz1990/sounds/135872/. "
    "Click and whoosh effects from Freesound under CC0."
)


def main():
    measured = subprocess.run(
        [
            "ffmpeg",
            "-hide_banner",
            "-i",
            str(VIDEO),
            "-af",
            "loudnorm=I=-17:TP=-2.3:LRA=11:print_format=json",
            "-f",
            "null",
            "-",
        ],
        capture_output=True,
        text=True,
        check=True,
    ).stderr
    levels, _ = json.JSONDecoder().raw_decode(measured[measured.rindex("{") :])
    # Leave headroom for AAC peaks after encoding.
    filters = (
        "loudnorm=I=-17:TP=-2.3:LRA=11:linear=true:"
        f"measured_I={levels['input_i']}:measured_TP={levels['input_tp']}:"
        f"measured_LRA={levels['input_lra']}:measured_thresh={levels['input_thresh']}:"
        f"offset={levels['target_offset']}"
    )
    with tempfile.TemporaryDirectory(
        prefix="nudge-mix-", dir=VIDEO.parent
    ) as temporary:
        result = Path(temporary) / "delivery.mp4"
        subprocess.run(
            [
                "ffmpeg",
                "-y",
                "-v",
                "error",
                "-i",
                str(VIDEO),
                "-map",
                "0:v:0",
                "-map",
                "0:a:0",
                "-c:v",
                "copy",
                "-af",
                filters,
                "-c:a",
                "aac",
                "-b:a",
                "192k",
                "-ar",
                "48000",
                "-ac",
                "2",
                "-metadata",
                "title=Nudge launch",
                "-metadata",
                "comment=" + CREDIT,
                "-metadata",
                "copyright=" + CREDIT,
                "-movflags",
                "+faststart",
                str(result),
            ],
            check=True,
        )
        result.replace(VIDEO)
    print("Normalized the audio mix and added the music credit.")


if __name__ == "__main__":
    main()
