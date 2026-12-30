[app]
title = My Webbrowser
package.name = mywebbrowser
package.domain = org.example

source.dir = .
source.include_exts = py,png,jpg,kv,atlas

version = 0.1

requirements = python3,kivy==2.3.1,kivymd==1.2.0,pillow,pyjnius,android

android.permissions = INTERNET

presplash.filename = %(source.dir)s/web.png

icon.filename = %(source.dir)s/icon.png

orientation = portrait
fullscreen = 0

android.api = 34
android.minapi = 21
android.ndk = 25b
android.archs = arm64-v8a
android.accept_sdk_license = True

p4a.branch = v2024.01.21

[buildozer]
log_level = 2
warn_on_root = 1
