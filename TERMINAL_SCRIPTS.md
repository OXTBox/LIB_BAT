# Terminal scripts: what we have, what each does, what is wrong

83 scripts: 51 shell scripts (for WSL) and 32 batch files (for Windows). Made by `make_terminal_catalog.py`; do not edit by hand.
Our 240 Python tools are not listed one by one: started as `python3 tool.py` they do not have the line ending trouble.

## What tg-10 found (23 Dec 2026)
- **Line endings.** Git for Windows turns the line endings of text files into Windows ones while it downloads. A shell script then stops at once with
  `bash\r: No such file or directory`. All 41 shell scripts looked at in such a download had it. GitHub's copy is right, and a download made inside WSL is right.
- **The cure, not done yet:** a file `.gitattributes` in each project that has shell scripts, with `*.sh text eol=lf` (and a line for the ones without an ending: `lcmcp`, `bench`,
  `gamebench`, `xtpy`). Until then: download inside WSL.
- **"This PC's folders written in"** means it can not work on another PC as it is.
- Only `get_everything` (.bat and .sh) and `lcmcp` were run from a fresh download. The rest of the notes come from reading the scripts, not running them.


## LIB_ARRAY

| Script | What it does | Notes | Tested |
|---|---|---|---|
| `get_everything.sh` | Get the whole LIB_ARRAY: the OXTBox projects we ship, side by side in one folder | **line endings** | 23 Dec ok WSL, fresh folder and again as an update |

## LIB_AUDIO

| Script | What it does | Notes | Tested |
|---|---|---|---|
| `tests/run_t84.sh` | t84 (sound editor) in a real Windows LiveCode through LIB_MCP's standalone (port 8767): LIB_SFX's DLL only loads on Windows | **line endings**; needs LIB_MCP and its test program |  |

## LIB_BAT

| Script | What it does | Notes | Tested |
|---|---|---|---|
| `DELETE_SVN_FILES.bat` | Deletes every .svn folder and file under the folder dropped on it | DELETES without asking; never start it without a folder |  |
| `Deep_folder_file_lists.bat` | Lists every file under the dropped folder, one list a file type |  |  |
| `audit.sh` | Lists every file under a folder, one list a file type (for WSL folders) | **line endings** |  |
| `black_to_transparent_magick.bat` | Copies every .png under the dropped folder with black made transparent (ImageMagick) | needs ImageMagick |  |
| `change_directory_and_run_igame3d.bat` | Runs igame3d.exe in a 2023 folder | this PC's folders written in |  |
| `deep_folder_lists_new.bat` | Older version of Deep_folder_file_lists.bat | its folder list stays empty |  |
| `desk_shortcut.sh` | Makes a Windows shortcut in a Desktop folder that points at a file inside WSL | **line endings**; this PC's folders written in |  |
| `explore_repo.bat` | Opens that 2023 folder in Explorer | kept with Linux line endings: may fail if downloaded as a zip; this PC's folders written in |  |
| `get_everything.bat` | Get the whole LIB_ARRAY: the OXTBox projects we ship, side by side in one folder |  | 23 Dec ok Windows, fresh folder |
| `gif_log.bat` | Records a GIF Log: the games and examples a settings file names, one GIF each, with a page | kept with Linux line endings: may fail if downloaded as a zip; this PC's folders written in |  |
| `gif_log.sh` | The same as gif_log.bat, from WSL | **line endings**; wants ~/projects; needs xtalk_py's .venv |  |
| `invert_color_drop_magick.bat` | Inverts the colours of every picture under the dropped folder (ImageMagick) | changes the original pictures; needs ImageMagick |  |
| `kill_explorer_exes.bat` | Closes every explorer.exe and starts one fresh | closes every Explorer window |  |
| `open_python_app.bat` | our own apps in the Python window (tg-09) | this PC's folders written in; wants ~/projects |  |
| `play_python_examples.bat` | play the 227 raylib examples in the Python window, about 20 a session (tg-08) | this PC's folders written in; needs drive V: |  |
| `play_python_export.bat` | a Vibecode3D game exported as a Python program (xtalk_py/tools/export_py.py) plays in its own window; what it prints goes to xtalk_py\exports\GAME\play.log | this PC's folders written in |  |
| `save_session_log.sh` | Copies a Claude Code session into ~/projects/logs, whole and as plain text | **line endings**; wants ~/projects |  |
| `tester_pack.bat` | on a play tester's PC: gathers the play record and the in-game notes into one folder (and a .zip of it) on the Desktop, to bring back |  |  |

## LIB_CITY

| Script | What it does | Notes | Tested |
|---|---|---|---|
| `tests/editor_headless.sh` | run the City Editor card with no window and no drawing (engine stand-ins) tests/editor_headless.sh Uses LIB_GAMES' stand-ins (tools/engine_stubs.livecodescript) plus the ... | **line endings**; needs LIB_MCP and its test program |  |

## LIB_COMFY

| Script | What it does | Notes | Tested |
|---|---|---|---|
| `tools/install.sh` | Copies the node pack into the custom_nodes of every Comfy Desktop install (or only the one named: tools/install.sh VectorPong3D_Game_Node) | **line endings**; this PC's folders written in |  |
| `tools/queue.sh` | Queue an API workflow N times with seeds S, S+1, ...: | **line endings** |  |

## LIB_DEV

| Script | What it does | Notes | Tested |
|---|---|---|---|
| `bash/audit.sh` | Another copy of LIB_BAT/audit.sh, no longer the same | **line endings** |  |
| `tools/wait_for_tell.sh` | the AI's side of the Status_Browser's "Tell Claude" button | **line endings**; this PC's folders written in |  |

## LIB_EDITOR

| Script | What it does | Notes | Tested |
|---|---|---|---|
| `iGame3D_XT/_manifest_2008/START_SPARK.bat` | Starts or resumes Spark (local model) on the iGame3D 2008 Data folder | this PC's folders written in; needs LM Studio |  |
| `iGame3D_XT/_manifest_2008/tools/run_spark.sh` | Start (or resume) Spark's manifest run of the iGame3D 2008 Data folder | **line endings**; needs LM Studio |  |
| `tests/e13_test.sh` | E13 Walk The Map with no window: places the hero around the sample map and walks | **line endings**; needs LIB_MCP and its test program |  |
| `tests/headless.sh` | run an example card with no window: tests/headless.sh <Example> <Prefix> "<keys>:<steps> ..." e.g | **line endings**; needs LIB_MCP and its test program |  |
| `tests/pick_games.sh` | picking objects in real games, no window, both engines (4 games at a time) | **line endings** |  |
| `tests/shape_games.sh` | other shapes in real games, no window, both engines (4 games at a time) | **line endings** |  |

## LIB_GAMES

| Script | What it does | Notes | Tested |
|---|---|---|---|
| `tests/hiding/hiding_survey.sh` | hl-01: what Hiding does to each game (no window, 4 games at a time) | **line endings** |  |
| `tests/hiding/same_picture.sh` | hl-01: with Hiding off, the game draws the same segments as its script at GIT_REF (main) same_picture.sh --tool GAME [GIT_REF] - the same, the game's script as it is, ... | **line endings** |  |
| `tools/engine_play.sh` | play a Vibecode3D game card on the REAL engine (the engine library the Game_Player app uses), in LIB_MCP's test standalone (port 8767), and screenshot it | **line endings**; this PC's folders written in; needs LIB_MCP and its test program |  |
| `tools/headless_play.sh` | run a Vibecode3D game card's rules with no window and no drawing | **line endings**; needs LIB_MCP and its test program |  |

## LIB_GIF

| Script | What it does | Notes | Tested |
|---|---|---|---|
| `tests/same_twice.sh` | Records the same settings twice (two new logs) and compares every GIF: the GIF Log maker should give the same pictures every run | **line endings**; wants ~/projects; needs xtalk_py's .venv |  |

## LIB_HOWTO

| Script | What it does | Notes | Tested |
|---|---|---|---|
| `tests/play_step.sh` | play one LIB_HOWTO step on the REAL engine and say what is in the scene | **line endings**; needs LIB_MCP and its test program |  |
| `tests/play_step_xt3d.sh` | play LIB_HOWTO steps in the xt3d games bench (xRay) and say how each went | **line endings** |  |

## LIB_LLMOUT

| Script | What it does | Notes | Tested |
|---|---|---|---|
| `OLD_Sonnet_keepsake/tests/engine_play.sh` | play one Sonnet card on the REAL engine (the Game_Player's engine library) in LIB_MCP's test standalone (port 8767), the way LIB_GAMES/tools/engine_play.sh does for ... | **line endings**; this PC's folders written in; needs LIB_MCP and its test program |  |

## LIB_MCP

| Script | What it does | Notes | Tested |
|---|---|---|---|
| `assets/headless_lmStudio.bat` | Starts LM Studio without its window and asks which models it has | typo inside: "sever-start"; needs LM Studio |  |
| `tools/lcmcp` | lcmcp - run the LIB_MCP command line without installing it (see python/lib_mcp/cli.py) | seen broken from a Git for Windows download, 23 Dec (tg-10); **line endings**; needs LIB_MCP and its test program | 23 Dec broken from a Git for Windows download; from WSL it starts |

## LIB_MENU

| Script | What it does | Notes | Tested |
|---|---|---|---|
| `Data/Default/Menus/File/Open/_folder/20 Terminal here.bat` | Open in > Terminal here: a command window in that folder (start makes it stay open; pushd gives a \\wsl$ folder a drive letter: cmd cannot stand in a \\server\ path, /d ... |  |  |
| `Data/Default/Menus/File/Open/_folder/30 WSL bash here.bat` | Open in > WSL bash here: Linux in that folder. |  |  |

## LIB_SFX

| Script | What it does | Notes | Tested |
|---|---|---|---|
| `build.bat` | LIB_SFX build | this PC's folders written in |  |
| `tests/run_test.sh` | LIB_SFX test: runs tests/sfx_test.txt in a real Windows LiveCode (LIB_MCP's standalone, port 8767) | **line endings**; needs LIB_MCP and its test program |  |

## LIB_SPARK

| Script | What it does | Notes | Tested |
|---|---|---|---|
| `START_SPARK_GAME_DESIGNS.bat` | Spark writes a concept and a 5-level table for each new game idea | this PC's folders written in |  |
| `START_SPARK_HOWTO.bat` | Spark outlines the game programming tutorials | this PC's folders written in |  |
| `arcade/START_SPARK_ARCADE.bat` | Starts or resumes Spark writing the twelve arcade games | this PC's folders written in |  |
| `arcade/run_arcade.sh` | Start (or resume) Spark's arcade run | **line endings** |  |
| `howto/run_howto.sh` | Start (or resume) Spark's LIB_HOWTO outline run | **line endings** |  |
| `run_designs.sh` | Spark game designs: every idea in LIB_LLMIN/LIB_SPARK/GAME_IDEAS.txt ("Title / what happens", optionally "/ columns: maze size, keys, par moves" for the level table's ... | **line endings**; this PC's folders written in |  |

## LIB_SYSTEM

| Script | What it does | Notes | Tested |
|---|---|---|---|
| `tools/night_shutdown.sh` | what can wake an AI session (and spend account usage) while the owner is away | **line endings**; needs LM Studio |  |
| `tools/remove_ig3d_assets.sh` | take the iGame3D 2008 assets out of ~/projects (owner, 16 Nov 2026: "remove all the ig3D Assets floating around; everything that goes missing will be generated ... | REMOVES files: read it before running; **line endings**; this PC's folders written in |  |
| `tools/run_all_tests.sh` | every test set at once, in parts (tg-02) | **line endings** |  |

## LIB_TEST

| Script | What it does | Notes | Tested |
|---|---|---|---|
| `INSTALL_ALL_GAMES_Vibecode3D.bat` | Double-click after starting Vibecode3D: installs every LIB_GAMES game card and rebuilds the game menu | this PC's folders written in |  |
| `PLAY_Amazing_Couple_Vibecode3D.bat` | Double-click: installs all games in the Vibecode3D standalone and plays Amazing_Couple | this PC's folders written in |  |
| `PLAY_Antack_Vibecode3D.bat` | Double-click: installs all games in the Vibecode3D standalone and plays Antack | this PC's folders written in |  |
| `PLAY_Face_Vibecode3D.bat` | Double-click: installs all games in the Vibecode3D standalone and plays Face | this PC's folders written in |  |
| `PLAY_Thrmnlra_Vibecode3D.bat` | Double-click: installs all games in the Vibecode3D standalone and plays Thrmnlra | this PC's folders written in |  |
| `PLAY_Thrmnlra_xt3d.bat` | Double-click: Thrmnlra in the xt3d games bench | this PC's folders written in |  |
| `PLAY_uDead_Vibecode3D.bat` | Double-click: installs all games in the Vibecode3D standalone and plays uDead | this PC's folders written in |  |
| `install_all_games_vibecode3d.sh` | Vibecode3D standalone: install every game card script from LIB_GAMES (the standalone can't save its stack, so run this after each start), rebuild the game menu, ... | **line endings**; this PC's folders written in |  |
| `play_thrmnlra_xt3d.sh` | start the xt3d games bench (if needed) and play Thrmnlra in it | **line endings**; this PC's folders written in |  |

## LIB_XTJSON

| Script | What it does | Notes | Tested |
|---|---|---|---|
| `tools/xtjson_batch_watch.sh` | run the XTJSON Batch app to the end without anyone watching | **line endings**; needs LIB_MCP and its test program |  |

## Vibecode3D

| Script | What it does | Notes | Tested |
|---|---|---|---|
| `LiveCode_Claude_Kit/kit/tools/lc.sh` | talk to the running LiveCode IDE through LIB_DEVSERVER. | **line endings**; needs LIB_MCP and its test program |  |
| `tools_vibe.sh` | talk to the VibeCode3D standalone (LIB_MCP on port 8769), starting it if needed | **line endings**; needs LIB_MCP and its test program |  |

## xt3D_Raylib_Livecode_Bridge

| Script | What it does | Notes | Tested |
|---|---|---|---|
| `build.bat` | xt3d build | kept with Linux line endings: may fail if downloaded as a zip; this PC's folders written in |  |
| `tests/lcrun/run.sh` | compile xt3d.lcb and default_font_and_wait.lcb, run them against DLL with no IDE and no window shown | **line endings** |  |
| `tools/Start_Claude.bat` | after a restart: open Windows Terminal on WSL Ubuntu in ~/projects (where you start Claude by hand) and start Claude Code, continuing the last conversation | this PC's folders written in; wants ~/projects |  |
| `tools/bench` | tools/bench - talk to the xt3d bench standalone (LIB_MCP on port 8768), starting it if needed | **line endings**; needs LIB_MCP and its test program |  |
| `tools/gamebench` | tools/gamebench - talk to the games bench standalone (LIB_MCP on port 8770), starting it if needed | **line endings**; needs LIB_MCP and its test program |  |
| `tools/start_claude_LITE.bat` | Starts Claude Code with a fresh, lighter session |  |  |

## xtalk_py

| Script | What it does | Notes | Tested |
|---|---|---|---|
| `tools/example_session.sh` | A play session of the raylib examples in the Python window (tg-08): tools/example_session.sh [session number] From Windows: LIB_BAT/play_python_examples.bat | **line endings**; needs xtalk_py's .venv |  |
| `tools/gpu.sh` | Sourced by open_stack.sh, open_library.sh and play_xt3d.sh (x1-03, 27 Nov) | **line endings** |  |
| `tools/harvest_xt3d_bench.sh` | Remake the harvest of the xt3d test bench's standalone starter (x1-04) with LiveCode 9.6.3 (lcmcp, one short call) | **line endings**; wants ~/projects; needs LIB_MCP and its test program |  |
| `tools/open_app.sh` | Open one of our own apps in the Python window (tg-09), from today's stack | **line endings**; needs drive V:; needs xtalk_py's .venv |  |
| `tools/open_library.sh` | The Vibecode3D Library in Python (x1-02), reading the install on V: (his "real user" copy), window at 200,32 | **line endings**; needs drive V:; needs xtalk_py's .venv |  |
| `tools/open_stack.sh` | Open a harvested stack in the Python runtime (Phase 2), window at 200,32 | **line endings**; wants ~/projects; needs xtalk_py's .venv |  |
| `tools/open_xt3d.sh` | The xt3d test bench in Python (x1-04), window at 200,32: the bridge's bench as his standalone starts it (testbench/xt3d_Bench_LibMCP.livecode, harvested), which opens ... | **line endings**; needs xtalk_py's .venv |  |
| `tools/play_example_xt.sh` | Play one of our xTalk raylib examples in the Python engine, in a shown window at 200,32 (x1-16) | **line endings**; this PC's folders written in; needs xtalk_py's .venv |  |
| `tools/play_xt.sh` | Play a game in the Python window with the real Game Player: its menus, pause screen and GAMES list (s1-19) | **line endings**; needs xtalk_py's .venv |  |
| `tools/play_xt3d.sh` | Play a Vibecode3D game in Python through the xt3d testbench host (Phase 3), window at 200,32 | **line endings**; needs xtalk_py's .venv |  |
| `tools/xtpy` | xtpy: the Python runtime's command line (tools/xtpy.py has the help) | **line endings**; needs xtalk_py's .venv |  |
