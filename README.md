# LIB_BAT

The small batch files and shell scripts we use for our own work; the one of most use to others gets all our projects side by side.

<!-- PICTURE SLOT: a command window running get_everything.bat -->

**You need:** Windows and [Git for Windows](https://git-scm.com) for `get_everything.bat`. Other scripts need WSL, ImageMagick, ffmpeg or our other repos, and several are tied to the author's PC.

**Start it:**
1. Download `get_everything.bat` into an empty folder.
2. Double-click it (if Windows warns about a downloaded file, choose "More info", then "Run anyway").
3. Your copies are in the new `projects` folder; run it again to update them.

**Ask or report:** [Issues](https://github.com/OXTBox/LIB_BAT/issues) for bugs, [Discussions](https://github.com/orgs/OXTBox/discussions) for questions.

---

## More about this project

The batch files and small utility scripts we use, each with what it is for (the owner, 18 Nov 2026).
Windows `.bat` files run by dragging a folder onto them in Explorer; the `.sh` scripts run inside WSL (Ubuntu).

## Folder and file audit

Lists everything in a folder, one text file per file extension, so you can see what a folder holds
(and what does not belong in git). Both skip `.git` folders and git's own files. Output: an `AUDIT/<folder>_Lists/`
folder in the current folder, with `Folder_Paths.txt`, `noExt_Files.txt` and `<ext>_Files.txt`.

| Script | Where | Use |
|---|---|---|
| `audit.sh` | WSL | `./audit.sh ~/projects` - **the one to use for anything in WSL** (Windows batch files can't see inside WSL properly). This made the 17 Nov audit of ~/projects (98 lists). |
| `Deep_folder_file_lists.bat` | Windows | drag a Windows folder onto it. Also skips WSL paths. |
| `deep_folder_lists_new.bat` | Windows | the older version (Aug 2026). Its folder list stays empty (`for /r` only walks files); keep for history, use the one above. |

## Images (need ImageMagick: `magick` on the Windows path)

| Script | Does | Watch out |
|---|---|---|
| `black_to_transparent_magick.bat` | every `.png` under the dropped folder: black (within 10%) becomes transparent; copies go to `<folder>\output\` | all copies land flat in `output\`, so two files with the same name in different subfolders overwrite each other |
| `invert_color_drop_magick.bat` | inverts the colours of every png/jpg/jpeg/webp under the dropped folder | **changes the originals in place**: copy the folder first |

## Clean-up

| Script | Does | Watch out |
|---|---|---|
| `DELETE_SVN_FILES.bat` | deletes every `.svn` folder (and `.svn` / `.svn_base` files) under the dropped folder: old Subversion leftovers | deletes without asking; its first message wrongly says ".DS_Store"; it pauses halfway (press a key to go on) |

## Old shortcuts (2023, the old machine's paths)

| Script | Does |
|---|---|
| `change_directory_and_run_igame3d.bat` | runs `igame3d.exe` in `C:\Users\Private\Documents\GitHub\igame3d` |
| `explore_repo.bat` | opens that folder in Explorer |

These point at a folder that may not exist any more; fix the path before using them.

## Desktop shortcuts and session logs (WSL, 19 Nov 2026)

| Script | Use |
|---|---|
| `desk_shortcut.sh` | `./desk_shortcut.sh "Tests 19 Nov night" "1 Vector Toss" <wsl path>` - a Windows shortcut in a Desktop folder pointing into WSL (how Claude leaves things to try while the owner is away). |
| `save_session_log.sh` | `./save_session_log.sh <session id> "title"` - copies a Claude session's transcript into `~/projects/logs` (raw `.jsonl` + plain `.txt` of the words only). |
| `get_everything.bat` | Windows (double-click): gets the 57 OXTBox projects we ship into a `projects` folder next to it; run again to update them all. Needs Git for Windows. LIB_GIF comes without its recorded gallery; LIB_CITY and LIB_SCRIPTBLOCKS are left out (owner, 23 Dec). The same list for WSL and Linux: `LIB_ARRAY/get_everything.sh`; change both. |
| `make_terminal_catalog.py` | `python3 -I make_terminal_catalog.py` writes `TERMINAL_SCRIPTS.md`: every shell and batch script in all projects, what it does, what is wrong with it; test results are kept in `terminal_tests.tsv`. |
| `kill_explorer_exes.bat` | Windows (double-click): closes every explorer.exe and starts one fresh (for when 20-odd stray Explorers pile up). The desktop and taskbar blink while it restarts. |

## Play tests (23 Nov 2026)

| Script | Use |
|---|---|
| `tester_pack.bat` | Windows (double-click), on a play tester's PC: copies the play record (`Documents\My Games\Vibecode3D`: `play_record.txt` + each game's `last.state`) and the in-game notes (`<Data folder>\Games\<Game>\LIB_LLM\tell_*.txt`) into `Desktop\Vibecode3D_PlayPack_<date>_<time>` and a `.zip` of it. Only copies. Back home: `python3 -I LIB_TEST/play_report.py <the pack folder>`. `tester_pack.bat "<folder>"` puts the pack there, no window, no pause. |
| `open_python_app.bat` | Our own seven apps in the Python window (Library, Menu Screen Maker, Project Map, Priority Tube, Comfy Games, BitEditor; 8 = Energy Editor, 7 is kept for the Face Studio): asks which one, or give its number. |
| `play_python_examples.bat` | Windows (double-click): the 227 raylib examples in Python (from V:, by Windows' own Python), about 20 a session. It says what each should show, opens it, and saves your word afterwards; it goes on where you stopped (`play_python_examples.bat 3` = session 3). |
| `play_python_export.bat` | Windows (double-click): plays a Vibecode3D game exported as a Python program (`xtalk_py/tools/export_py.py GAME` writes `xtalk_py/exports/GAME`); `play_python_export.bat Antack` plays another export (default uDead_CullTest). Its log: `exports/GAME/play.log`. |
| `gif_log.bat` / `gif_log.sh` | Records a GIF Log (LIB_GIF): the games and raylib examples a settings file in `LIB_GIF/settings` names, played hidden in the Python engine, one GIF each, with a page (`LIB_GIF/GIF_LOGS/GIF_LOG_<date>-NNNN/index.html`). `gif_log.bat check_small` = the 7-item check (logs GIF_CHECK_...); no name = `giant_gallery` (all 294: about half an hour at 2-3 at a time); `--new` = always a new log (otherwise an unfinished log with the same settings carries on). Needs ffmpeg.exe on the Windows PATH. |

## Posts (6 Dec 2026)

| Script | Use |
|---|---|
| `forum_post.py` | A push is also a post. `changes` lists every change not on GitHub yet, in all projects (what the post must cover); `list` shows which posts went where; `preview FILE [FORUM]` shows one without sending; `post FILE [FORUM]` copies it from `LIB_PUBLIC/posts` to the forum, once, and writes it down in `LIB_PUBLIC/posts/POSTED.tsv`. FORUM: the project's own when it has one (`raylib-xtalk`), else leave it out (the OXTBox forum). Push the post file first. Needs `gh`, logged in. |

## Licence

MIT (see `LICENSE`), Copyright (c) 2026 xAction.
