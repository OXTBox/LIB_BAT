#!/usr/bin/env python3
"""forum_post.py: a push is also a post. Copies posts from LIB_PUBLIC/posts to our GitHub forums.

    python3 -I forum_post.py changes               every change not on GitHub yet, in all projects (what the post must cover)
    python3 -I forum_post.py list                  every post file, and where it was posted
    python3 -I forum_post.py preview FILE [FORUM]  the title and text as the forum will get them; sends nothing
    python3 -I forum_post.py post FILE [FORUM]     posts it under "Show and tell" and writes it down in posts/POSTED.tsv

FORUM is the project whose forum it goes to: one project's news goes to that project's forum when it has one
(raylib-xtalk); news of several projects goes to LIB_PUBLIC (the default), which is the OXTBox page's forum.
Push the post file first. A file is never posted twice: POSTED.tsv and the forum's own titles are both checked.
Needs the gh program, logged in.
"""
import json, os, re, subprocess, sys
from datetime import datetime

ORG, CATEGORY = "OXTBox", "Show and tell"
PROJECTS = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
PUBLIC = os.path.join(PROJECTS, "LIB_PUBLIC")
POSTS = os.path.join(PUBLIC, "posts")
LOG = os.path.join(POSTS, "POSTED.tsv")


def run(*cmd, cwd=None, **kw):
    return subprocess.run(cmd, cwd=cwd, capture_output=True, text=True, **kw)


def gql(query, **variables):
    r = run("gh", "api", "graphql", "--input", "-", input=json.dumps({"query": query, "variables": variables}))
    try:
        d = json.loads(r.stdout)
    except ValueError:
        sys.exit("GitHub: " + (r.stderr.strip() or "no answer"))
    if r.returncode or d.get("errors"):
        sys.exit("GitHub: " + json.dumps(d.get("errors") or d))
    return d["data"]


def posted():
    if not os.path.exists(LOG):
        return {}
    with open(LOG, encoding="utf-8") as f:
        rows = [l.rstrip("\n").split("\t") for l in f if l.strip() and not l.startswith("#")]
    return {r[0]: r for r in rows}


def record(name, forum, url, when):
    new = not os.path.exists(LOG)
    with open(LOG, "a", encoding="utf-8") as f:
        if new:
            f.write("# post file\tforum\taddress\tposted\n")
        f.write(f"{name}\t{forum}\t{url}\t{when}\n")


def unwrap(text):
    """Forums show every line break, so join the lines of a wrapped paragraph or list item."""
    out, code = [], False
    for line in text.split("\n"):
        fence = line.lstrip().startswith("```")
        starts = re.match(r"\s*([-*+] |\d+[.)] |#|>|\||!\[|<|```)", line)
        prev = out[-1] if out else ""
        heading = re.fullmatch(r"\*\*[^*]+\*\*|#+ .*|\s*```.*|\s*\|.*|!\[.*\)", prev)
        if not code and not fence and line.strip() and prev.strip() and not starts and not heading:
            if re.match(r"\s*([-*+]|\d+[.)]) ", prev) and not line[0].isspace():
                out += ["", line]  # text back at the margin after a list: its own paragraph
                continue
            out[-1] = prev.rstrip() + " " + line.strip()
        else:
            out.append(line)
        if fence:
            code = not code
    return "\n".join(out)


def full_links(text):
    """../screens/x.png means nothing in a forum: use the file's full web address."""
    def fix(m):
        bang, label, target = m.groups()
        if re.match(r"[a-z]+:|#", target):
            return m.group(0)
        path = os.path.relpath(os.path.normpath(os.path.join(POSTS, target)), PUBLIC)
        if path.startswith("..") or not os.path.exists(os.path.join(PUBLIC, path)):
            sys.exit(f"link to a file that isn't in LIB_PUBLIC: {target}")
        base = (f"https://raw.githubusercontent.com/{ORG}/LIB_PUBLIC/main/" if bang
                else f"https://github.com/{ORG}/LIB_PUBLIC/blob/main/")
        return f"{bang}[{label}]({base}{path})"
    return re.sub(r"(!?)\[([^\]]*)\]\(([^)\s]+)\)", fix, text)


def build(name):
    with open(os.path.join(POSTS, name), encoding="utf-8") as f:
        first, _, rest = f.read().partition("\n")
    if not first.startswith("# "):
        sys.exit(f"{name}: the first line must be '# title'")
    body = full_links(unwrap(rest.strip()))
    body += (f"\n\n---\nAlso kept in the post library: "
             f"https://github.com/{ORG}/LIB_PUBLIC/blob/main/posts/{name}\n")
    at = re.search(r"(?<![\w`/.])@[A-Za-z][\w-]*", body)
    if at:
        sys.exit(f"{name}: {at.group(0)} would notify a stranger; put it in `backticks` or drop the @")
    return first[2:].strip(), body


def post(name, forum):
    if name in posted():
        sys.exit(f"already posted: {posted()[name][2]}")
    title, body = build(name)
    run("git", "fetch", "-q", "origin", cwd=PUBLIC)
    online = run("git", "show", f"origin/main:posts/{name}", cwd=PUBLIC)
    with open(os.path.join(POSTS, name), encoding="utf-8") as f:
        if online.returncode or online.stdout != f.read():
            sys.exit(f"{name}: not on GitHub yet (or changed since). Push LIB_PUBLIC first.")
    repo = gql("""query($o:String!,$n:String!){repository(owner:$o,name:$n){id hasDiscussionsEnabled
        discussionCategories(first:50){nodes{id name}}
        discussions(first:100,orderBy:{field:CREATED_AT,direction:DESC}){nodes{title url createdAt}}}}""",
               o=ORG, n=forum)["repository"]
    if not repo["hasDiscussionsEnabled"]:
        sys.exit(f"{forum} has no forum switched on")
    for d in repo["discussions"]["nodes"]:
        if d["title"].lstrip("# ").strip() == title:
            record(name, forum, d["url"], d["createdAt"][:10])
            print("was in the forum already, now written down:", d["url"])
            return
    cat = next((c["id"] for c in repo["discussionCategories"]["nodes"] if c["name"] == CATEGORY), None)
    if not cat:
        sys.exit(f"{forum} has no '{CATEGORY}' category")
    url = gql("""mutation($r:ID!,$c:ID!,$t:String!,$b:String!){createDiscussion(input:{repositoryId:$r,
        categoryId:$c,title:$t,body:$b}){discussion{url}}}""",
              r=repo["id"], c=cat, t=title, b=body)["createDiscussion"]["discussion"]["url"]
    record(name, forum, url, datetime.now().strftime("%Y-%m-%d"))
    print("posted:", url)


def changes():
    for d in sorted(os.listdir(PROJECTS)):
        p = os.path.join(PROJECTS, d)
        if not os.path.isdir(os.path.join(p, ".git")) or run("git", "remote", "get-url", "origin", cwd=p).returncode:
            continue
        if run("git", "fetch", "-q", "origin", cwd=p).returncode:
            print(f"\n{d}: could not reach GitHub, the list may be old")
        for b in ("main", "master"):
            if run("git", "rev-parse", "-q", "--verify", f"origin/{b}", cwd=p).returncode:
                continue
            log = run("git", "log", "--no-merges", "--reverse", "--format=- %s", f"origin/{b}..{b}", cwd=p).stdout
            if log:
                print(f"\n{d}\n{log}", end="")


def main(a):
    if a == ["changes"]:
        changes()
    elif a == ["list"]:
        done = posted()
        for n in sorted(f for f in os.listdir(POSTS) if f.endswith(".md")):
            print(n, "->", done[n][2] if n in done else "NOT POSTED")
    elif len(a) in (2, 3) and a[0] in ("preview", "post"):
        name, forum = os.path.basename(a[1]), a[2] if len(a) == 3 else "LIB_PUBLIC"
        if a[0] == "post":
            post(name, forum)
        else:
            print(f"FORUM {forum}\nTITLE %s\n\n%s" % build(name))
    else:
        sys.exit(__doc__)


main(sys.argv[1:])
