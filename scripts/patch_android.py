"""Run after `npx cap add android`: permissions, version number, app icon."""
import os, re, shutil, glob
res = "android/app/src/main/res"
# 1. extra permissions for exact alarms
p = "android/app/src/main/AndroidManifest.xml"
s = open(p, encoding="utf-8").read()
add = "".join(f'    <uses-permission android:name="android.permission.{x}" />\n'
              for x in ("SCHEDULE_EXACT_ALARM", "USE_EXACT_ALARM", "VIBRATE") if x not in s)
open(p, "w", encoding="utf-8").write(s.replace("</manifest>", add + "</manifest>"))
# 2. version code goes up every build, so a new APK installs over the old one
code = os.environ.get("VERSION_CODE", "1")
g = "android/app/build.gradle"
t = open(g, encoding="utf-8").read()
t = re.sub(r"versionCode\s+\d+", f"versionCode {code}", t)
t = re.sub(r'versionName\s+"[^"]*"', f'versionName "1.{code}"', t)
open(g, "w", encoding="utf-8").write(t)
# 3. app icon
for f in glob.glob("icons/mipmap-*/*.png"):
    dest = os.path.join(res, f.split("icons/")[1])
    os.makedirs(os.path.dirname(dest), exist_ok=True)
    shutil.copy(f, dest)
open(os.path.join(res, "values/ic_launcher_background.xml"), "w", encoding="utf-8").write(
    '<?xml version="1.0" encoding="utf-8"?>\n<resources>\n    <color name="ic_launcher_background">#0f172a</color>\n</resources>\n')
print("patched: permissions, versionCode", code, ", icon")
