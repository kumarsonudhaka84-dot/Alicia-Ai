
[app]

title = ALICIA AI
package.name = alicia
package.domain = org.alicia

source.dir = .
source.include_exts = py,kv,png,jpg,atlas

version = 1.0

requirements = python3,kivy,requests

orientation = portrait
fullscreen = 0

android.permissions = INTERNET

android.archs = arm64-v8a

[buildozer]

log_level = 2
warn_on_root = 1
