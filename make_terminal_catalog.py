#!/usr/bin/env python3
"""make_terminal_catalog.py: writes TERMINAL_SCRIPTS.md, the list of every terminal script in our projects.

    python3 -I make_terminal_catalog.py

Reads what git tracks in each project beside LIB_BAT. "What it does" is the script's own first comment, or the words in SAY below.
The notes are worked out from the text of the script; "Tested" stays empty until somebody has run it from a fresh download.
Test results go in terminal_tests.tsv (path TAB date TAB ok|broken TAB words), so making the list again keeps them.
"""
import os, re, subprocess
HERE = os.path.dirname(os.path.abspath(__file__)); P = os.path.dirname(HERE)
SAY = {
 'LIB_BAT/DELETE_SVN_FILES.bat': 'Deletes every .svn folder and file under the folder dropped on it',
 'LIB_BAT/black_to_transparent_magick.bat': 'Copies every .png under the dropped folder with black made transparent (ImageMagick)',
 'LIB_BAT/invert_color_drop_magick.bat': 'Inverts the colours of every picture under the dropped folder (ImageMagick)',
 'LIB_BAT/change_directory_and_run_igame3d.bat': 'Runs igame3d.exe in a 2023 folder',
 'LIB_BAT/explore_repo.bat': 'Opens that 2023 folder in Explorer',
 'LIB_BAT/Deep_folder_file_lists.bat': 'Lists every file under the dropped folder, one list a file type',
 'LIB_BAT/deep_folder_lists_new.bat': 'Older version of Deep_folder_file_lists.bat',
 'LIB_BAT/audit.sh': 'Lists every file under a folder, one list a file type (for WSL folders)',
 'LIB_DEV/bash/audit.sh': 'Another copy of LIB_BAT/audit.sh, no longer the same',
 'LIB_MCP/assets/headless_lmStudio.bat': 'Starts LM Studio without its window and asks which models it has',
 'LIB_EDITOR/iGame3D_XT/_manifest_2008/START_SPARK.bat': 'Starts or resumes Spark (local model) on the iGame3D 2008 Data folder',
 'LIB_SPARK/START_SPARK_GAME_DESIGNS.bat': 'Spark writes a concept and a 5-level table for each new game idea',
 'LIB_SPARK/START_SPARK_HOWTO.bat': 'Spark outlines the game programming tutorials',
 'LIB_SPARK/arcade/START_SPARK_ARCADE.bat': 'Starts or resumes Spark writing the twelve arcade games',
 'LIB_BAT/desk_shortcut.sh': 'Makes a Windows shortcut in a Desktop folder that points at a file inside WSL',
 'LIB_BAT/gif_log.bat': 'Records a GIF Log: the games and examples a settings file names, one GIF each, with a page',
 'LIB_BAT/gif_log.sh': 'The same as gif_log.bat, from WSL',
 'LIB_BAT/save_session_log.sh': 'Copies a Claude Code session into ~/projects/logs, whole and as plain text',
 'LIB_BAT/kill_explorer_exes.bat': 'Closes every explorer.exe and starts one fresh',
 'xt3D_Raylib_Livecode_Bridge/tools/start_claude_LITE.bat': 'Starts Claude Code with a fresh, lighter session',
}
EXTRA = {
 'LIB_BAT/DELETE_SVN_FILES.bat': 'DELETES without asking; never start it without a folder',
 'LIB_BAT/invert_color_drop_magick.bat': 'changes the original pictures',
 'LIB_BAT/kill_explorer_exes.bat': 'closes every Explorer window',
 'LIB_BAT/deep_folder_lists_new.bat': 'its folder list stays empty',
 'LIB_MCP/assets/headless_lmStudio.bat': 'typo inside: "sever-start"',
 'LIB_MCP/tools/lcmcp': 'seen broken from a Git for Windows download, 23 Dec (tg-10)',
 'LIB_SYSTEM/tools/remove_ig3d_assets.sh': 'REMOVES files: read it before running',
}
SKIP = ('.livecodescript', '.png', '.gif', '.md', '.txt', '.exe', '.json', '.wav', '.py')
tests = {}
T = os.path.join(HERE, 'terminal_tests.tsv')
if os.path.exists(T):
    for l in open(T, encoding='utf-8'):
        b = l.rstrip('\n').split('\t')
        if len(b) >= 3 and not l.startswith('#'): tests[b[0]] = ' '.join(b[1:])

def about(t):
    out = []
    for x in t.split('\n')[:9]:
        if x.startswith('#!') or not x.strip() or x.strip().lower() in ('@echo off', 'setlocal'): continue
        m = re.match(r'^(?:#+|@?rem\b|::)\s*(.*)', x, re.I)
        if not m: break
        out.append(m.group(1).strip())
    s = re.sub(r'^[\w./-]+\.(?:sh|bat)(?: [^-:]*)?\s*(?:- |: )', '', ' '.join(out))
    s = re.split(r'(?<=[a-z)\d])\.\s|\s{3,}|  ', s)[0]
    return (s[:170].rsplit(' ', 1)[0] + ' ...') if len(s) > 170 else s

rows, py = [], {}
for d in sorted(os.listdir(P), key=str.lower):
    if not os.path.isdir(os.path.join(P, d, '.git')): continue
    r = subprocess.run(['git', '-C', os.path.join(P, d), 'ls-files', '-z'], capture_output=True, text=True).stdout.split('\0')
    for f in filter(None, r):
        full, e = os.path.join(P, d, f), os.path.splitext(f)[1].lower()
        if e == '.py': py[d] = py.get(d, 0) + 1
        if e in SKIP or not os.path.isfile(full): continue
        with open(full, 'rb') as h: b = h.read()
        shell = e == '.sh' or (e == '' and re.match(rb'#!.*sh\b', b))
        if not (shell or e == '.bat'): continue
        t, k = b.decode('utf-8', 'replace').replace('\r', ''), d + '/' + f
        n = []
        if k in EXTRA: n.append(EXTRA[k])
        if shell: n.append('**line endings**')
        elif b'\r\n' not in b: n.append('kept with Linux line endings: may fail if downloaded as a zip')
        if re.search(r'home[/\\]igame3d|Users[/\\]Private|-d Ubuntu', t): n.append("this PC's folders written in")
        if re.search(r'(?<![\w])[Vv]:[/\\]', t): n.append('needs drive V:')
        if re.search(r'~/projects|\$HOME/projects', '\n'.join(x for x in t.split('\n') if not x.lstrip().startswith('#'))): n.append('wants ~/projects')
        for w, s in ((r'\bmagick\b', 'ImageMagick'), (r'ffmpeg', 'ffmpeg'), (r'\blms\b|spark-x', 'LM Studio'), (r'876[5-9]|8770|lcmcp', 'LIB_MCP and its test program'), (r'\.venv', "xtalk_py's .venv")):
            if re.search(w, t): n.append('needs ' + s)
        rows.append((d, f, SAY.get(k) or about(t) or '(no description in the script)', '; '.join(n), tests.get(k, '')))
ns = sum('line endings**' in r[3] for r in rows)
o = [f'''# Terminal scripts: what we have, what each does, what is wrong

{len(rows)} scripts: {ns} shell scripts (for WSL) and {len(rows) - ns} batch files (for Windows). Made by `make_terminal_catalog.py`; do not edit by hand.
Our {sum(py.values())} Python tools are not listed one by one: started as `python3 tool.py` they do not have the line ending trouble.

## What tg-10 found (23 Dec 2026)
- **Line endings.** Git for Windows turns the line endings of text files into Windows ones while it downloads. A shell script then stops at once with
  `bash\\r: No such file or directory`. All 41 shell scripts looked at in such a download had it. GitHub's copy is right, and a download made inside WSL is right.
- **The cure, not done yet:** a file `.gitattributes` in each project that has shell scripts, with `*.sh text eol=lf` (and a line for the ones without an ending: `lcmcp`, `bench`,
  `gamebench`, `xtpy`). Until then: download inside WSL.
- **"This PC's folders written in"** means it can not work on another PC as it is.
- Only `get_everything` (.bat and .sh) and `lcmcp` were run from a fresh download. The rest of the notes come from reading the scripts, not running them.
''']
for d in sorted({r[0] for r in rows}, key=str.lower):
    o.append(f'\n## {d}\n\n| Script | What it does | Notes | Tested |\n|---|---|---|---|')
    for r in rows:
        if r[0] == d: o.append('| ' + ' | '.join(c.replace('|', '/') for c in (f'`{r[1]}`', r[2], r[3], r[4])) + ' |')
with open(os.path.join(HERE, 'TERMINAL_SCRIPTS.md'), 'w', encoding='utf-8', newline='\n') as h: h.write('\n'.join(o) + '\n')
print(len(rows), 'scripts;', sum(r[2].startswith('(no') for r in rows), 'without a description')
