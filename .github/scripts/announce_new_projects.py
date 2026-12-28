"""Post a Discord message for each project added to projects/ in this push.

A project counts as new when its README.md is added. Renames and edits don't count.
Set FOLDER to announce one existing project by hand.
"""
import json
import os
import re
import subprocess
import sys
import urllib.error
import urllib.request
from pathlib import Path

REPO = os.environ.get("GITHUB_REPOSITORY", "heyotterlab/community-projects")
LAB_TEAL = 0x1FA7A8


def new_projects(before):
    """Folder names under projects/ whose README.md was added since `before`."""
    known = subprocess.run(
        ["git", "cat-file", "-e", f"{before}^{{commit}}"], capture_output=True
    ).returncode == 0
    base = before if known else "HEAD^"
    out = subprocess.run(
        ["git", "diff", "--name-only", "-z", "--find-renames", "--diff-filter=A", base, "HEAD", "--", "projects/"],
        check=True, capture_output=True, text=True,
    ).stdout
    found = (re.fullmatch(r"projects/([^/]+)/README\.md", path) for path in out.split("\0"))
    return [m[1] for m in found if m and not m[1].startswith("_")]


def plain(text):
    """Markdown links become their text."""
    return re.sub(r"\[([^\]]*)\]\([^)]*\)", r"\1", text).strip()


def message(folder):
    path = Path("projects") / folder
    card = re.sub(r"<!--.*?-->", "", (path / "README.md").read_text(encoding="utf-8"), flags=re.S)
    title = re.search(r"^# +(.+)$", card, re.M)
    summary = re.search(r"^> *(.+)$", card, re.M)
    embed = {
        "title": plain(title[1])[:250] if title else folder,
        "url": f"https://github.com/{REPO}/tree/main/projects/{urllib.request.quote(folder)}",
        "description": plain(summary[1])[:1000] if summary else "",
        "color": LAB_TEAL,
        "fields": [],
    }
    for name in ("Category", "Difficulty", "Author"):
        row = re.search(rf"^\| *\*\*{name}\*\* *\| *(.+?) *\|", card, re.M)
        if row:
            embed["fields"].append({"name": name, "value": plain(row[1])[:200] or "-", "inline": True})
    if (path / "screenshots" / "overview.png").is_file():
        embed["image"] = {
            "url": f"https://raw.githubusercontent.com/{REPO}/main/projects/{urllib.request.quote(folder)}/screenshots/overview.png"
        }
    # allowed_mentions: a project card can never ping @everyone or a role.
    return {"content": "🦦 **New community project**", "embeds": [embed], "allowed_mentions": {"parse": []}}


def post(url, body):
    request = urllib.request.Request(
        url,
        data=json.dumps(body).encode(),
        headers={"Content-Type": "application/json", "User-Agent": "OtterLab-announce/1.0"},
    )
    try:
        urllib.request.urlopen(request, timeout=30).close()
    except urllib.error.HTTPError as error:
        sys.exit(f"Discord refused the message: HTTP {error.code}")


def main():
    folder = os.environ.get("FOLDER", "").strip().strip("/")
    if folder:
        if not re.fullmatch(r"[A-Za-z0-9][\w.-]*", folder) or not (Path("projects") / folder / "README.md").is_file():
            sys.exit("There is no project folder with that name.")
        folders = [folder]
    else:
        folders = new_projects(os.environ.get("BEFORE", ""))
    if not folders:
        print("No new projects in this push. Nothing to post.")
        return
    url = os.environ.get("DISCORD_WEBHOOK_URL", "").strip()
    if not url:
        sys.exit("The DISCORD_WEBHOOK_URL secret is missing. Add it under Settings, Secrets and variables, Actions.")
    for name in folders:
        post(url, message(name))
        print(f"Posted: {name}")


if __name__ == "__main__":
    main()
