[app]

title = Pramanit Satya AI
package.name = pramanitsatyaai
package.domain = org.rambhawan
icon.filename = %(source.dir)s/icon.png
source.dir = .
source.include_exts = py,png,jpg,kv,atlas

version = 0.1

requirements = python3,kivy

orientation = portrait

fullscreen = 0

android.permissions = INTERNET

android.api = 33
android.sdk = 33
​android.build_tools_version = 34.0.0
android.minapi = 21
android.ndk = 25b
android.ndk_api = 21
android.archs = arm64-v8a
android.accept_sdk_license = True

p4a.branch = master

[buildozer]

log_level = 2
warn_on_root = 1
