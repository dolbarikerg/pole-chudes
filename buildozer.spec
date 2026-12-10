[app]
title = Поле Чудес
package.name = polechudes
package.domain = org.dinar
source.dir = .
source.include_exts = py,png,jpg,json,ttf
version = 1.0
requirements = python3,pygame,sdl2,sdl2_image,sdl2_mixer,sdl2_ttf
orientation = landscape
fullscreen = 1
android.api = 33
android.minapi = 21
android.archs = arm64-v8a
android.allow_backup = True
p4a.branch = release-2024.01.21

[buildozer]
log_level = 2
warn_on_root = 1
