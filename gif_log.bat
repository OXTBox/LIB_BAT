@echo off
rem gif_log.bat [SETTINGS] [--new]: records a GIF Log (LIB_GIF) hidden: every item the settings name, as GIFs,
rem with a page. SETTINGS = a file name in LIB_GIF\settings (default giant_gallery). The page:
rem \\wsl$\Ubuntu\home\igame3d\projects\LIB_GIF\GIF_LOGS\GIF_LOG_<date>-NNNN\index.html
wsl.exe -d Ubuntu -e bash /home/igame3d/projects/LIB_BAT/gif_log.sh %*
pause
