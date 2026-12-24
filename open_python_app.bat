@echo off
rem open_python_app.bat [NUMBER]: our own apps in the Python window (tg-09). Without a number it asks.
rem They are the real apps: the Priority Tube and the Project Map write the same files as in LiveCode.
set n=%1
:ask
if not "%n%"=="" goto go
echo.
echo   1  Vibecode3D Library
echo   2  Menu Screen Maker
echo   3  Project Map
echo   4  Priority Tube
echo   5  Comfy Games
echo   6  BitEditor (about 5 seconds to open)
echo   7  Face Studio
echo   8  Energy Editor
echo.
set /p n=Which one (Enter: stop)? 
if "%n%"=="" goto :eof
:go
set k=
if "%n%"=="1" set k=library
if "%n%"=="2" set k=menu_maker
if "%n%"=="3" set k=project_map
if "%n%"=="4" set k=priority_tube
if "%n%"=="5" set k=comfy_games
if "%n%"=="6" set k=bit_editor
if "%n%"=="7" set k=face_studio
if "%n%"=="8" set k=energy_editor
if "%k%"=="" goto again
wsl.exe -d Ubuntu -e sh -c "exec ~/projects/xtalk_py/tools/open_app.sh %k%"
:again
set n=
goto ask
