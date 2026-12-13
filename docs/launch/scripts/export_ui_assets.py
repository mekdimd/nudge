"""Export Nudge's blue pointer and UI tones for the launch film."""

import os
import sys
from pathlib import Path

os.environ.setdefault("QT_QPA_PLATFORM", "offscreen")
sys.path.insert(0, str(Path(__file__).resolve().parents[3]))

from PySide6.QtCore import Qt
from PySide6.QtGui import QColor, QGuiApplication, QImage, QPainter

from nudge.ui.overlay import POINTER
from nudge.ui.sounds import TONES, synth

ASSETS = Path(__file__).resolve().parents[1] / "assets"


def main():
    _app = QGuiApplication.instance() or QGuiApplication([])
    for name in ("start", "attention", "success"):
        (ASSETS / "sounds" / f"{name}.wav").write_bytes(synth(TONES[name]))
    pointer = QImage(240, 240, QImage.Format.Format_RGBA8888)
    pointer.fill(Qt.GlobalColor.transparent)
    painter = QPainter(pointer)
    painter.setRenderHint(QPainter.RenderHint.Antialiasing)
    painter.scale(10, 10)
    painter.setPen(QColor("#ffffff"))
    painter.setBrush(QColor("#4f8ef7"))
    painter.drawPath(POINTER)
    painter.end()
    assert pointer.save(str(ASSETS / "pointer.png"))
    print("Exported pointer.png and the start, attention and success tones.")


if __name__ == "__main__":
    main()
