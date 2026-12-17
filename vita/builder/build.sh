#!/bin/bash
# Run by build_vpk.cmd inside WSL. Expects rom.gba and icons/ in ~/redux-vita-builder.
set -eo pipefail
W=$HOME/redux-vita-builder; cd "$W"
trap 'rm -f "$W/rom.gba"' EXIT
export VITASDK=${VITASDK:-/usr/local/vitasdk}; export PATH=$VITASDK/bin:$PATH
missing=
for c in git make gcc g++ python3; do command -v $c >/dev/null || missing="$missing $c"; done
[ -z "$missing" ] || { echo "Missing in WSL:$missing"; echo "Run in WSL: sudo apt install git make gcc g++ python3 python3-pil"; exit 1; }
[ -x "$VITASDK/bin/arm-vita-eabi-gcc" ] || { echo "VitaSDK is not installed in WSL. Follow https://vitasdk.org, including its packages step."; exit 1; }
echo "7bcd6a07af7c894746fa28073fe0c0e34408022d  rom.gba" | sha1sum -c --status || { echo "That is not the Sonic Advance 2 (USA) ROM this needs (SHA1 7bcd6a07...)."; exit 1; }
[ -d src/.git ] || git clone -q --depth 1 -b vita https://github.com/Phantom-StrangerX/Sonic-Advance-2-Redux.git src
cd src
git fetch -q --depth 1 origin vita && git reset -q --hard FETCH_HEAD || { echo "Could not download the latest source."; exit 1; }
python3 vita/icons.py "$W/icons" vita
rm -f sa2.vpk
bash vita/build.sh "$W/rom.gba" > "$W/build.log" 2>&1 || { tail -20 "$W/build.log"; echo "Full log in WSL: $W/build.log"; exit 1; }
