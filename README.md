<div align="center">

<img src="vita/pic0.png" alt="Redux, PS Vita port" width="560">

# Sonic Advance 2 Redux for PS Vita

A PS Vita port of [KillerBunny12's Sonic Advance 2 Redux](https://github.com/KillerBunny12/Sonic-Advance-2-Redux),
the native PC port of *Sonic Advance 2*.

</div>

This is a fork. The `vita` branch, which you are looking at, adds the Vita version. The `main` branch is the original project.
For everything about the game itself, see the [original page](https://github.com/KillerBunny12/Sonic-Advance-2-Redux).

> [!IMPORTANT]
> **There is no ready-made VPK here.** A built VPK contains graphics, music and sound from the game, so you build your own
> from a ROM dumped from your own Sonic Advance 2 (USA) cartridge. This repository contains no ROM. Please don't share built VPKs.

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

## Building

You need Linux or Windows with WSL, plus:

- [VitaSDK](https://vitasdk.org) with its packages (they include SDL2)
- `make` and a C/C++ compiler
- on Linux without WSL, the libpng development package
- your own Sonic Advance 2 (USA) ROM, SHA1 `7bcd6a07af7c894746fa28073fe0c0e34408022d`

```sh
git clone -b vita https://github.com/Phantom-StrangerX/Sonic-Advance-2-Redux.git
cd Sonic-Advance-2-Redux
bash vita/build.sh path/to/your-rom.gba
```

This makes `sa2.vpk`. The build has been tested in WSL, not on a separate Linux machine.

To use your own icon, splash screen or LiveArea images, replace the PNGs in `vita/` before building. They must be 8-bit
(256 colour) PNGs of the same sizes, or the Vita won't install the VPK.

## Installing

You need a Vita that can run homebrew. Copy `sa2.vpk` to it and install it with VitaShell.
Saves and settings are kept in `ux0:data/sa2redux/`, so they survive installing a newer version.

## Credits

- [KillerBunny12](https://github.com/KillerBunny12): Sonic Advance 2 Redux, the PC port this is built on
- [SAT-R](https://github.com/SAT-R/sa2): the Sonic Advance 2 decompilation
- Exophase and David Guillen Fandos: the gameplaySP renderer
- [VitaSDK](https://vitasdk.org) and the SDL2 Vita port
- Vita port: [Phantom-StrangerX](https://github.com/Phantom-StrangerX), written with Claude Code

Licenses are listed in [`THIRD_PARTY_LICENSES.md`](THIRD_PARTY_LICENSES.md).

## Legal

A non-commercial fan project, not affiliated with or endorsed by SEGA or Sonic Team. *Sonic the Hedgehog*, *Sonic Advance 2*
and all related characters and assets are trademarks and © of SEGA.
