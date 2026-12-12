[app]
title = Apprendre Python
package.name = apprendrepython
package.domain = org.leuno
source.dir = .
source.include_exts = py
source.exclude_patterns = apprendre_python.py,apprendre_python_telephone.py
source.exclude_dirs = .github,bin
version = 1.0
requirements = python3,kivy==2.3.0
orientation = portrait
fullscreen = 0
android.api = 33
android.minapi = 21
android.archs = arm64-v8a
android.accept_sdk_license = True
android.allow_backup = True

[buildozer]
log_level = 2
warn_on_root = 1
