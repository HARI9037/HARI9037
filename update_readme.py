#!/usr/bin/env python3
"""Refresh the "Recent activity" block of the profile README.

Uses only the public GitHub REST API and the standard library.
If anything fails, it exits non-zero and leaves README.md untouched.
"""
import json
import os
import re
import sys
import urllib.error
import urllib.request

USER = os.environ.get("GH_USER", "HARI9037")
TOKEN = os.environ.get("GITHUB_TOKEN", "")
README = os.environ.get("README_PATH", "README.md")

SKIP_REPOS = {USER.lower(), "delta"}  # the profile repo itself, plus repos to keep off the profile
MAX_REPOS = 5
COMMIT_REPOS = 3             # look for commits in this many most recently pushed repos
MAX_COMMITS = 5

START = "<!--LIVE:START-->"
END = "<!--LIVE:END-->"


def api(path):
    headers = {
        "Accept": "application/vnd.github+json",
        "X-GitHub-Api-Version": "2022-11-28",
        "User-Agent": f"{USER}-profile-readme",
    }
    if TOKEN:
        headers["Authorization"] = f"Bearer {TOKEN}"
    req = urllib.request.Request(f"https://api.github.com{path}", headers=headers)
    with urllib.request.urlopen(req, timeout=20) as resp:
        return json.load(resp)


def clean(text, limit):
    text = " ".join((text or "").split())
    for old, new in (("&", "&amp;"), ("<", "&lt;"), (">", "&gt;"), ("[", "\\["),
                     ("]", "\\]"), ("`", "'"), ("#", "&#35;"), ("@", "&#64;")):
        text = text.replace(old, new)
    if len(text) > limit:
        text = text[: limit - 1].rstrip() + "…"
    return text


def build_block():
    repos = api(f"/users/{USER}/repos?type=owner&sort=pushed&direction=desc&per_page=30")
    repos = [
        r for r in repos
        if not r["fork"] and not r["archived"] and r["name"].lower() not in SKIP_REPOS
    ][:MAX_REPOS]

    lines = ["**Recently pushed repositories**", ""]
    for r in repos:
        meta = ", ".join(x for x in (r.get("language"), "pushed " + r["pushed_at"][:10]) if x)
        desc = clean(r.get("description"), 110)
        entry = f"- [{r['name']}]({r['html_url']})"
        if desc:
            entry += f": {desc}"
        lines.append(f"{entry} _({meta})_")

    commits = []
    for r in repos[:COMMIT_REPOS]:
        try:
            data = api(f"/repos/{USER}/{r['name']}/commits?author={USER}&per_page=3")
        except urllib.error.HTTPError:
            continue  # e.g. empty repository
        for c in data:
            commits.append({
                "date": c["commit"]["author"]["date"],
                "repo": r["name"],
                "sha": c["sha"][:7],
                "url": c["html_url"],
                "msg": clean(c["commit"]["message"].splitlines()[0], 72),
            })
    commits.sort(key=lambda c: c["date"], reverse=True)

    if commits:
        lines += ["", "<details>", "<summary><b>Latest commits</b></summary>", ""]
        for c in commits[:MAX_COMMITS]:
            lines.append(f"- {c['date'][:10]} `{c['repo']}`: [{c['msg']}]({c['url']}) (`{c['sha']}`)")
        lines += ["", "</details>"]

    return "\n".join(lines)


def main():
    with open(README, encoding="utf-8") as f:
        text = f.read()
    if START not in text or END not in text:
        sys.exit(f"Markers {START} / {END} not found in {README}")

    block = f"{START}\n{build_block()}\n{END}"
    new = re.sub(
        re.escape(START) + r".*?" + re.escape(END),
        lambda _m: block,
        text,
        flags=re.DOTALL,
    )
    if new == text:
        print("README already up to date")
        return
    with open(README, "w", encoding="utf-8") as f:
        f.write(new)
    print("README updated")


if __name__ == "__main__":
    main()
