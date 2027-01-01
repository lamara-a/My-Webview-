[app]
title = Video Web
package.name = videoweb
package.domain = org.lamara

source.dir = .
source.include_exts = py,png,jpg,kv,ttf
version = 1.1

requirements = python3,kivy==2.3.0,kivymd==1.2.0,pillow,pyjnius,android,yt-dlp,certifi,openssl,sqlite3

presplash.filename = %(source.dir)s/downloader.png

icon.filename = %(source.dir)s/icon.png

orientation = portrait
fullscreen = 0

android.permissions = INTERNET,ACCESS_NETWORK_STATE,(name=android.permission.WRITE_EXTERNAL_STORAGE;maxSdkVersion=29),(name=android.permission.READ_EXTERNAL_STORAGE;maxSdkVersion=32)
android.api = 34
android.minapi = 24
android.ndk = 25b
android.archs = arm64-v8a, armeabi-v7a
android.accept_sdk_license = True

# version fixe de python-for-android (Python 3.11, compatible Kivy 2.3.0)
p4a.branch = v2024.01.21

[buildozer]
log_level = 2
warn_on_root = 1
