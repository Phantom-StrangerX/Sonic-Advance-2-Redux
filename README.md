<div align="center">

<img src="vita/pic0.png" alt="Redux, PS Vita port" width="560">

# Sonic Advance 2 Redux for PS Vita

A PS Vita port of [KillerBunny12's Sonic Advance 2 Redux](https://github.com/KillerBunny12/Sonic-Advance-2-Redux),
the native PC port of *Sonic Advance 2*.

</div>

**[Download the builder](https://github.com/Phantom-StrangerX/Sonic-Advance-2-Redux/releases/latest)** ·
[How to make your VPK](#make-your-vpk) · [Controls](#controls) · [Original project](https://github.com/KillerBunny12/Sonic-Advance-2-Redux)

## About the original

**Sonic Advance 2 Redux was made by [KillerBunny12](https://github.com/KillerBunny12).** It is a native Windows version of
*Sonic Advance 2* with widescreen, new playable characters, optional moves (Boost, Drop Dash, Peel Out), display options and
online play. All of that is their work, and this port would not exist without it. If you enjoy the game, please
[visit the original and give it a star](https://github.com/KillerBunny12/Sonic-Advance-2-Redux). If you have Windows, play it there too.

Redux is itself built on the [SAT-R Sonic Advance 2 decompilation](https://github.com/SAT-R/sa2), years of work by its contributors.

**What this fork changes:** it only adds PS Vita support. The `vita` branch, which you are looking at, is the original plus the
Vita code. The `main` branch is the original project. Please report Vita problems here, not to the original author.

> [!IMPORTANT]
> **The download is a builder, not a finished VPK.** A finished VPK contains SEGA's game, so you make your own on your PC, from a
> ROM dumped from your own Sonic Advance 2 (USA) cartridge. No ROM is provided here. Please don't share finished VPKs.

## What the port adds

- **Runs natively** on the Vita, in widescreen. Played on a real Vita, where it runs smoothly.
- **Faster drawing:** the picture is drawn on three CPU cores instead of one and sent to the screen in a format that needs no
  slow conversion. In the Vita3K emulator this cut the CPU time per frame from 5.9 ms to about 2 ms, with an identical picture
  in the menus and Leaf Forest scenes compared.
- **Vita controls**, read directly from the hardware.
- **Saves** are written out after each save, and only the parts that changed.

**Not available:** online multiplayer. The original's online code relies on Windows.

## Controls

| Vita | In the game |
| :---: | :---: |
| D-pad / left stick | Move |
| Cross | A |
| Circle, Square | B |
| L / R | L / R |
| Start / Select | Start / Select |
| Triangle | Options menu |

Buttons can be changed in the options menu. If you bind Triangle to something, it no longer opens the menu.

## Make your VPK

### Once only

1. Install WSL: open PowerShell as administrator, run `wsl --install`, and restart.
2. In WSL, run `sudo apt install git make gcc g++ python3 python3-pil`.
3. In WSL, install [VitaSDK](https://vitasdk.org) and its packages (they include SDL2).

### Add your ROM

1. [Download the builder](https://github.com/Phantom-StrangerX/Sonic-Advance-2-Redux/releases/latest) and unzip it.
2. Drag your `.gba` file onto `build_vpk.cmd`. After a few minutes, `sa2.vpk` appears next to it.

Only the USA release works (SHA1 `7bcd6a07af7c894746fa28073fe0c0e34408022d`). The ROM stays on your PC.

### Add your own icons (optional)

Before building, replace any of these in the builder's `icons` folder. PNG or JPG at any size: they are cropped to fit and
converted for you. Keep the names.

| File | Size | Where it shows |
| --- | :---: | --- |
| `icon0` | 128x128 | The bubble on the home screen, cut to a circle |
| `pic0` | 960x544 | Splash screen while the game starts |
| `bg` | 840x500 | LiveArea background |
| `startup` | 280x158 | Start button, in the middle of `bg`; can be see-through |

### Linux, or by hand

You need the same tools, plus the libpng development package on Linux without WSL.

```sh
git clone -b vita https://github.com/Phantom-StrangerX/Sonic-Advance-2-Redux.git
cd Sonic-Advance-2-Redux
python3 vita/icons.py path/to/your/icons vita   # optional
bash vita/build.sh path/to/your-rom.gba
```

The build has been tested in WSL, not on a separate Linux machine.

## Installing

You need a Vita that can run homebrew. Copy `sa2.vpk` to it and install it with VitaShell.
Saves and settings are kept in `ux0:data/sa2redux/`, so they survive installing a newer version.

## Credits

- **[KillerBunny12](https://github.com/KillerBunny12): [Sonic Advance 2 Redux](https://github.com/KillerBunny12/Sonic-Advance-2-Redux), the original project this is a fork of**
- [SAT-R](https://github.com/SAT-R/sa2): the Sonic Advance 2 decompilation
- Exophase and David Guillen Fandos: the gameplaySP renderer
- [VitaSDK](https://vitasdk.org) and the SDL2 Vita port
- Vita port: [Phantom-StrangerX](https://github.com/Phantom-StrangerX), written with Claude Code

Licenses are listed in [`THIRD_PARTY_LICENSES.md`](THIRD_PARTY_LICENSES.md).

## Legal

A non-commercial fan project, not affiliated with or endorsed by SEGA or Sonic Team. *Sonic the Hedgehog*, *Sonic Advance 2*
and all related characters and assets are trademarks and © of SEGA.
