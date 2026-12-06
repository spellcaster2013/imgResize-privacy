# Sparkfist

(First called Bot Fight. The folder keeps that name.)

Top-down arena brawler. You and two AI crew bots (BOLT and ZIP) fight waves of enemy bots. Every 5th wave has a boss.

- `index.html`: the whole game in one file, fonts included, so it works offline. Open it in any browser.
- `Sparkfist.apk`: Android app (Android 5.0+), package `com.sparkfist.game`. It runs the same `index.html` in a full-screen WebView, in landscape.

## Controls
| | Keyboard / mouse | Touch |
|---|---|---|
| Move | WASD / arrows | left thumb, anywhere on the left half |
| Hit (3rd hit in a row is a heavy hit) | J / Space / left click (hold to keep hitting) | HIT (hold) |
| Dash (no damage while dashing) | K / Shift / right click | DASH |
| Zap (shockwave, charges as you land hits) | L / E | ZAP (glows when ready) |
| Pause | P / Esc | II button; Android back button |

After every odd wave you pick 1 of 3 upgrades (keys 1/2/3 or tap). From wave 6, bombers run at you and explode after a short fuse:
knock them out first, or get out of the circle. At half health the boss enters a second phase.
Settings (sound, screen shake, vibration, left-handed controls) are on the start and pause menus.

Enemies flash a red `!` before they attack. Shooters show their aim line, and brutes show their charge lane.
A brute that charges into a pillar or wall is stunned. Your punches knock enemy shots out of the air.
A crew bot at 0 hearts goes down: stand next to it for about 2 seconds to repair it. Clearing a wave heals everyone by 1 heart.
`index.html?wave=5` starts at wave 5.

## Editing
Edit `src/game.html`, then run `python3 build_html.py` to rebuild `index.html` with the fonts embedded.

## Rebuilding the APK
On Ubuntu/Debian:

    sudo apt-get install android-sdk-platform-23 aapt zipalign apksigner dalvik-exchange
    ./android/build_apk.sh

It writes `Sparkfist.apk`. The first build creates `android/botfight.keystore`. That file is not in git, so keep a copy:
Android installs an update over an existing install only if both were signed with the same key.
Raise the version with `VERSION_CODE=5 VERSION_NAME=1.4 ./android/build_apk.sh`.
The app id changed from `com.botfight.game` to `com.sparkfist.game` in version 1.3, so Android treats it as a new app:
uninstall the old Bot Fight app by hand.

Fonts: Titan One and Rubik (SIL Open Font License).
