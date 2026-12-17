SONIC ADVANCE 2 REDUX FOR PS VITA - BUILDER

Makes a VPK on your PC from your own ROM and your own icons.
This download contains no game, no ROM and no game artwork.

ONCE ONLY
1. Install WSL: open PowerShell as administrator, run "wsl --install", restart.
2. In WSL, run: sudo apt install git make gcc g++ python3 python3-pil
3. In WSL, install VitaSDK and its packages: https://vitasdk.org

YOUR ROM
Use a ROM dumped from your own Sonic Advance 2 (USA) cartridge.
SHA1: 7bcd6a07af7c894746fa28073fe0c0e34408022d

YOUR ICONS (optional)
Replace any of these in the "icons" folder. PNG or JPG, any size: they are
cropped and converted for you. Keep the names.
  icon0    128x128   the bubble on the home screen (shown as a circle)
  pic0     960x544   the splash screen
  bg       840x500   the LiveArea background
  startup  280x158   the start button, in the middle of bg (may be see-through)

MAKE IT
1. Unzip this folder and drag your .gba file onto build_vpk.cmd.
2. Copy the new sa2.vpk to your Vita and install it with VitaShell.
Don't share the finished VPK: it contains data from your ROM.

CREDITS
Sonic Advance 2 Redux, the PC port this is built on, is by KillerBunny12:
https://github.com/KillerBunny12/Sonic-Advance-2-Redux
It is based on the SAT-R decompilation: https://github.com/SAT-R/sa2
Sonic Advance 2 is (c) SEGA. This is an unofficial, non-commercial fan project.
