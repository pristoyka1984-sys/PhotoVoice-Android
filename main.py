"""Buildozer's packaging root entry point.

Buildozer expects ``main.py`` at the project root (``source.dir`` in
``buildozer.spec``). It simply re-exports the real Kivy App defined in
``mobile/main.py`` so the package layout stays clean (core/ + mobile/).
"""

from __future__ import annotations

from mobile.main import PhotoVoiceApp

if __name__ == "__main__":
    PhotoVoiceApp().run()
