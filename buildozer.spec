[app]
android.accept_sdk_license = True
title = Pocket Analytics
package.name = pocketanalytics
package.domain = org.pocketanalytics
source.dir = .
source.include_exts = py,png,jpg,kv
source.exclude_dirs = .buildozer,bin,.venv,samples
version = 0.1.0
requirements = python3,kivy,pyjnius,android
orientation = portrait
fullscreen = 0
android.archs = arm64-v8a, armeabi-v7a

[buildozer]
log_level = 2
warn_on_root = 1
