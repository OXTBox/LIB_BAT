@echo off
rem play_vectormap.bat: the VectorMap (LIB_VectorMap step 1) in the Game Player: one day of work as a neon city.
rem The table comes from LIB_VectorMap/tools/make_vectormap.py (maps/DAY.vmap); the card is LIB_DEV/VectorMap.
rem Started from a Windows folder with the full path, as the launch that worked on 29 Nov (cmd cannot work IN a \\wsl$ folder).
cd /d "%USERPROFILE%"
start "" "\\wsl$\Ubuntu\home\igame3d\projects\LIB_DEV\Game_Player\Game_Player.exe" VectorMap
