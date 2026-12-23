@echo off
rem play_python_examples.bat [SESSION]: play the 227 raylib examples in the Python window, about 20 a session (tg-08).
rem Without a number it goes on where you stopped. The list: LIB_DEV\PresentationTube\PYTHON_EXAMPLES_SESSIONS.md
rem It plays from V: by Windows' own Python (made by xtalk_py/tools/windows_copy.py); without that folder, in a Linux window.
if exist "V:\APPS\Raylib_Examples_Python_Windows\Play raylib examples.cmd" (
  call "V:\APPS\Raylib_Examples_Python_Windows\Play raylib examples.cmd" %*
  goto :eof
)
wsl.exe -d Ubuntu -e sh /home/igame3d/projects/xtalk_py/tools/example_session.sh %*
pause
