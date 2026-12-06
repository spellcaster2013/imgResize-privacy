#!/usr/bin/env bash
# Builds Sparkfist.apk without Gradle, using Ubuntu's Android tool packages:
#   sudo apt-get install android-sdk-platform-23 aapt zipalign apksigner dalvik-exchange
# The keystore is created on first run (android/botfight.keystore, kept out of git).
# Keep it: an update installs over the old app only if it is signed with the same key.
set -euo pipefail
cd "$(dirname "$0")"
ROOT=$(pwd)
SDK=${ANDROID_SDK:-/usr/lib/android-sdk}
AJ=$SDK/platforms/android-23/android.jar
BT=$(ls -d "$SDK"/build-tools/* | head -1)
VERSION_CODE=${VERSION_CODE:-1}
VERSION_NAME=${VERSION_NAME:-1.0}
KS=$ROOT/botfight.keystore
KS_PASS=${KS_PASS:-botfight}

python3 ../build_html.py
rm -rf build && mkdir -p build/gen build/classes assets
cp ../index.html assets/index.html

aapt2 compile --dir res -o build/res.zip
aapt2 link -o build/base.apk -I "$AJ" --manifest AndroidManifest.xml -A assets \
  --java build/gen --min-sdk-version 21 --target-sdk-version 34 \
  --version-code "$VERSION_CODE" --version-name "$VERSION_NAME" build/res.zip

javac -nowarn -source 8 -target 8 -bootclasspath "$AJ" -classpath "$AJ" -d build/classes \
  $(find src build/gen -name '*.java') 2>&1 | grep -v 'warning: \[options\]' || true
"$BT/dx" --dex --output=build/classes.dex build/classes

cp build/base.apk build/unsigned.apk
(cd build && zip -q -j unsigned.apk classes.dex)
zipalign -p -f 4 build/unsigned.apk build/aligned.apk

if [ ! -f "$KS" ]; then
  keytool -genkeypair -keystore "$KS" -storepass "$KS_PASS" -keypass "$KS_PASS" -alias botfight \
    -keyalg RSA -keysize 2048 -validity 10000 -dname "CN=Sparkfist" >/dev/null 2>&1
fi
apksigner sign --ks "$KS" --ks-pass "pass:$KS_PASS" --ks-key-alias botfight \
  --min-sdk-version 21 --v4-signing-enabled false --out ../Sparkfist.apk build/aligned.apk
apksigner verify --min-sdk-version 21 ../Sparkfist.apk
echo "Built $(cd .. && pwd)/Sparkfist.apk ($(stat -c %s ../Sparkfist.apk) bytes)"
