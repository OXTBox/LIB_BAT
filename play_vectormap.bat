@echo off
rem play_vectormap.bat: the VectorMap (LIB_VectorMap step 1) in the Game Player: one day of work as a neon city.
rem The table comes from LIB_VectorMap/tools/make_vectormap.py (maps/DAY.vmap); the card is LIB_DEV/VectorMap.
rem pushd gives the WSL folder a drive letter, so cmd works from it (a plain \\wsl$ path: "UNC paths are not supported").
pushd "\\wsl$\Ubuntu\home\igame3d\projects\LIB_DEV\Game_Player"
start "" Game_Player.exe VectorMap
popd
