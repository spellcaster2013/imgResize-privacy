# Tactical Dash: Watch Face Format face for Galaxy Watch 8 Classic

Original design inspired by a dashboard-style digital face. Wear OS 6, Watch Face Format v2, 450x450 canvas.

Shows: 12h time + seconds + AM/PM, day/date, month bar (current month in red), battery gauge with needle,
step-goal gauge with needle, heart rate, battery %, step count. Three editable complication slots:
event banner (default: next event), weather/short text, sunset. The face goes dim in ambient mode.

## Build
Needs the Android SDK (platform 34) and `ANDROID_HOME`:

    gradle :app:assembleDebug
    adb -s <watch> install app/build/outputs/apk/debug/app-debug.apk   # then pick it in the watch's face picker

## Edit
`app/src/main/res/raw/watchface.xml` is generated: edit `tools/gen.py`, then `python3 tools/gen.py .`
(also writes `tools/preview.svg`). Copy the application id in `app/build.gradle.kts` to your own before publishing.
