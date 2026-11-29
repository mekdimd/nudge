from __future__ import annotations

from pathlib import Path

import numpy as np
from PySide6.QtCore import QObject, Signal
from PySide6.QtMultimedia import QMediaDevices

from .pcm import open_mic

FRAME = 1280  # 80 ms at 16 kHz, what openWakeWord expects


def _ensure_feature_models() -> None:
    import openwakeword
    from openwakeword.utils import download_file

    models_dir = Path(openwakeword.__file__).resolve().parent / "resources" / "models"
    for info in openwakeword.FEATURE_MODELS.values():
        onnx_url = info["download_url"].replace(".tflite", ".onnx")
        target = models_dir / onnx_url.rsplit("/", 1)[-1]
        if not target.is_file():
            models_dir.mkdir(parents=True, exist_ok=True)
            download_file(onnx_url, str(models_dir))


class WakeWord(QObject):
    """Local wake-word detection with openWakeWord. Audio is analysed on this machine and never sent anywhere."""

    detected = Signal()
    failed = Signal(str)

    def __init__(self, model: str, threshold: float = 0.5, settings=None):
        super().__init__()
        self.settings = settings
        from openwakeword.model import Model
        from openwakeword.utils import download_models

        is_local = Path(model).suffix.lower() in {".onnx", ".tflite"} or "/" in model or "\\" in model
        if not is_local:  # a named openWakeWord model like "hey_jarvis" or "hey_jarvis_v0.1"
            download_models([model])
        else:
            if not Path(model).is_file():
                raise FileNotFoundError(f"Wake word model not found: {model}")
            _ensure_feature_models()
        self._model = Model(wakeword_models=[model], inference_framework="onnx")
        self.threshold = threshold
        self._pending = b""
        self._source = None
        self._io = None

    def start(self) -> None:
        if self._source is not None:
            return
        if self.settings is not None and self.settings.mic_muted:
            return
        device = self.settings.input_device() if self.settings is not None else QMediaDevices.defaultAudioInput()
        opened = open_mic(device, self)
        if opened is None:
            self.failed.emit("no usable microphone")
            return
        self._pending = b""
        self._model.reset()
        self._source, self._io, self._pcm = opened
        self._io.readyRead.connect(self._read)

    def pause(self) -> None:
        io = self._io
        self._io = None  # a queued readyRead can still fire after stop
        if io is not None:
            try:
                io.readyRead.disconnect(self._read)
            except RuntimeError:
                pass
        if self._source is not None:
            self._source.stop()
            self._source = None

    def close(self) -> None:
        self.pause()

    def _read(self) -> None:
        io = self._io
        if io is None:
            return
        self._pending += self._pcm.push(bytes(io.readAll()))
        size = FRAME * 2
        while len(self._pending) >= size:
            chunk, self._pending = self._pending[:size], self._pending[size:]
            scores = self._model.predict(np.frombuffer(chunk, dtype=np.int16))
            if max(scores.values(), default=0.0) >= self.threshold:
                self._pending = b""
                self.detected.emit()
                return
