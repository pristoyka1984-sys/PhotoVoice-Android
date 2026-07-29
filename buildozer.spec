[app]

title = PhotoVoice
package.name = photovoice
package.domain = org.photovoice

source.dir = .
source.include_exts = py,png,jpg,kv,atlas,xlsx
source.include_patterns = core/*,mobile/*,resources/*,models/*
version = 1.0.0

# openpyxl pulls in et_xmlfile; jnius is required by plyer's Android audio
# backend; vosk ships its own bundled shared library per ABI.
requirements = python3,kivy==2.3.0,plyer,pyjnius,openpyxl,et_xmlfile,vosk

orientation = portrait
fullscreen = 0

icon.filename = resources/icons/app_android.png
presplash.filename = resources/icons/presplash.png

android.permissions = RECORD_AUDIO,WRITE_EXTERNAL_STORAGE,READ_EXTERNAL_STORAGE,INTERNET
android.api = 34
android.minapi = 24
android.ndk = 25b
android.archs = arm64-v8a,armeabi-v7a
android.allow_backup = True
android.accept_sdk_license = True

# The Vosk Russian model is downloaded separately (see README_ANDROID.md)
# and placed under ./models/ before running buildozer, because the model
# binary is too large to keep in source control.
android.add_assets = models

[buildozer]
log_level = 2
warn_on_root = 1
