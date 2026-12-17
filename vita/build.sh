#!/bin/bash
# Builds sa2.vpk from your own Sonic Advance 2 (USA) ROM. Run in Linux or WSL: vita/build.sh path/to/rom.gba
set -eo pipefail
[ -n "$1" ] || { echo "Usage: vita/build.sh path/to/rom.gba"; exit 1; }
ROM=$(realpath "$1")
export VITASDK=${VITASDK:-/usr/local/vitasdk}
export PATH=$VITASDK/bin:$PATH
command -v arm-vita-eabi-gcc >/dev/null || { echo "VitaSDK not found in $VITASDK (see https://vitasdk.org)"; exit 1; }
echo "7bcd6a07af7c894746fa28073fe0c0e34408022d  $ROM" | sha1sum -c - || { echo "This is not the Sonic Advance 2 (USA) ROM that Redux needs."; exit 1; }
cd "$(dirname "$0")/.."

if [ ! -x tools/gbagfx/gbagfx ]; then
  if grep -qi microsoft /proc/version; then
    # WSL can run the ready-made Windows copy, so libpng is not needed
    printf '#!/bin/sh\nexec "$(dirname "$0")/gbagfx.exe" "$@" </dev/null\n' > tools/gbagfx/gbagfx
    chmod +x tools/gbagfx/gbagfx tools/gbagfx/gbagfx.exe
  else
    make -C tools/gbagfx # needs the libpng development package
  fi
fi
for t in _shared preproc scaninc mid2agb aif2pcm gbafix redux_extract; do make -C tools/$t; done
tools/redux_extract/redux_extract "$ROM" tools/redux_extract/data .
make PLATFORM=sdl_vita REDUX_PREBUILT_TOOLS=1 -j"$(nproc)"
echo "Done: $PWD/sa2.vpk (it contains data from your ROM: keep it to yourself)"
