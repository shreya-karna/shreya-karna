#!/usr/bin/env python3
"""Refresh the profile README with the latest public push commits."""

import os
import re
import urllib.error
import urllib.request
from datetime import datetime, timezone

USERNAME = "shreya-karna"
README_PATH = "README.md"
START = "<!-- RECENT-COMMITS:START -->"
END = "<!-- RECENT-COMMITS:END -->"


def github_get(url: str):
    request = urllib.request.Request(
        url,
        headers={
            "Accept": "application/vnd.github+json",
            "Authorization": f"Bearer {os.environ['GITHUB_TOKEN']}",
            "X-GitHub-Api-Version": "2022-11-28",
            "User-Agent": "profile-readme-updater",
        },
    )
    with urllib.request.urlopen(request, timeout=20) as response:
        import json
        return json.loads(response.read().decode("utf-8"))


def clean(value: str) -> str:
    return re.sub(r"\s+", " ", value).replace("|", "\\|").strip()


def recent_commits() -> str:
    events = github_get(
        f"https://api.github.com/users/{USERNAME}/events?per_page=100"
    )
    commits = []
    seen = set()

    for event in events:
        if event.get("type") != "PushEvent":
            continue

        repo = event.get("repo", {}).get("name", "")
        for commit in reversed(event.get("payload", {}).get("commits", [])):
            sha = commit.get("sha", "")
            message = clean(commit.get("message", ""))
            if not sha or not message or sha in seen:
                continue
            seen.add(sha)
            commits.append((event.get("created_at", ""), repo, sha, message))
            if len(commits) == 6:
                break
        if len(commits) == 6:
            break

    if not commits:
        return "_No recent public push commits found yet._"

    lines = [
        "| Repository | Commit | Updated |",
        "|---|---|---|",
    ]
    for created_at, repo, sha, message in commits:
        short_sha = sha[:7]
        repo_name = repo.split("/", 1)[-1]
        repo_url = f"https://github.com/{repo}"
        commit_url = f"{repo_url}/commit/{sha}"
        try:
            updated = datetime.fromisoformat(
                created_at.replace("Z", "+00:00")
            ).astimezone(timezone.utc).strftime("%b %d, %Y")
        except ValueError:
            updated = "Recent"
        lines.append(
            f"| [{clean(repo_name)}]({repo_url}) | "
            f"[{short_sha}]({commit_url}) — {message} | {updated} |"
        )
    return "\n".join(lines)


def main():
    with open(README_PATH, "r", encoding="utf-8") as file:
        readme = file.read()

    if START not in readme or END not in readme:
        raise SystemExit("Recent commits markers are missing from README.md")

    section = f"{START}\n{recent_commits()}\n{END}"
    updated = re.sub(
        re.escape(START) + r".*?" + re.escape(END),
        lambda _: section,
        readme,
        count=1,
        flags=re.DOTALL,
    )

    if updated == readme:
        print("Recent commits section is already up to date.")
        return

    with open(README_PATH, "w", encoding="utf-8") as file:
        file.write(updated)
    print("Updated recent commits section.")


if __name__ == "__main__":
    main()
