@echo off
rem Drag your own Sonic Advance 2 (USA) .gba file onto this file.
setlocal
if "%~1"=="" (echo Drag your own Sonic Advance 2 USA .gba file onto build_vpk.cmd.& pause & exit /b 1)
if not exist "%~f1" (echo File not found: "%~f1"& pause & exit /b 1)
where wsl >nul 2>nul || (echo This needs WSL. See README.txt.& pause & exit /b 1)
echo Copying your ROM and icons...
wsl -- sh -c "mkdir -p ~/redux-vita-builder && rm -rf ~/redux-vita-builder/icons && cat > ~/redux-vita-builder/rom.gba" < "%~f1" || goto fail
tar -C "%~dp0." -cf - icons | wsl -- sh -c "tar -C ~/redux-vita-builder -xf -" || goto fail
wsl -- sh -c "tr -d '\r' > ~/redux-vita-builder/build.sh" < "%~dp0build.sh" || goto fail
echo Building. This takes a few minutes the first time...
wsl -- sh -c "bash ~/redux-vita-builder/build.sh" || goto fail
wsl -- sh -c "cat ~/redux-vita-builder/src/sa2.vpk" > "%~dp0sa2.vpk" || goto fail
echo.
echo Done: "%~dp0sa2.vpk"
echo It contains data from your ROM, so keep it to yourself.
pause
exit /b 0
:fail
echo.
echo The VPK was not built. The messages above say why.
pause
exit /b 1
