"""Refresh the bounded README snapshot from public default-branch heads."""

import json
import os
import re
import tempfile
from datetime import datetime, timezone
from pathlib import Path
from urllib.error import HTTPError
from urllib.parse import quote
from urllib.request import Request, urlopen

ROOT = Path(__file__).resolve().parents[1]
OWNER = "varadshajith"
PROJECTS = {
    "mockmate-gemma": "MockMate Gemma",
    "PromptPilot": "PromptPilot",
    "recall_telegram_bot": "Recall Telegram Bot",
    "movie-recommendation": "Movie Recommendation",
}
START = "<!-- public-activity:start -->"
END = "<!-- public-activity:end -->"


def fetch(path):
    headers = {"Accept": "application/vnd.github+json", "User-Agent": "profile-activity"}
    if token := os.environ.get("GITHUB_TOKEN"):
        headers["Authorization"] = f"Bearer {token}"
    req = Request(f"https://api.github.com/repos/{OWNER}/{path}", headers=headers)
    with urlopen(req, timeout=20) as response:
        return json.load(response)


def utc_date(value):
    return datetime.fromisoformat(value).astimezone(timezone.utc).date()


def latest_release(slug):
    try:
        return fetch(f"{slug}/releases/latest")
    except HTTPError as error:
        if error.code == 404:
            return None
        raise


def snapshot():
    rows = []
    changes = []
    for slug, title in PROJECTS.items():
        project = fetch(slug)
        if project["visibility"] != "public" or project["full_name"].lower() != f"{OWNER}/{slug}".lower():
            raise ValueError(f"Could not verify the public source for {slug}")
        branch = quote(project["default_branch"], safe="")
        commit = fetch(f"{slug}/commits/{branch}")
        sha = commit["sha"]
        if not re.fullmatch("[a-f0-9]{40}", sha):
            raise ValueError("Invalid commit ID")
        date = utc_date(commit["commit"]["committer"]["date"])
        url = f"https://github.com/{OWNER}/{slug}"
        row = f"- **{title}** · [Commit {date}]({url}/commit/{sha})"
        changes.append((date, title))
        release = latest_release(slug)
        if release:
            published = utc_date(release["published_at"])
            tag = quote(release["tag_name"], safe="")
            row += f" · [Release {published}]({url}/releases/tag/{tag})"
            changes.append((published, title))
        rows.append(row)
    newest, project = max(changes)
    return "\n".join([
        "<details>",
        f"<summary>Public activity · {project} · {newest}</summary>",
        "",
        "Latest default-branch commits and published releases. Checked every six hours. Dates are UTC.",
        "",
        *rows,
        "",
        "</details>",
    ])


def refresh():
    readme = ROOT / "README.md"
    original = readme.read_text()
    if original.count(START) != 1 or original.count(END) != 1:
        raise ValueError("Expected one pair of activity markers")
    before, _, remainder = original.partition(START)
    _, end, after = remainder.partition(END)
    if not end:
        raise ValueError("Activity markers are out of order")
    updated = f"{before}{START}\n\n{snapshot()}\n\n{END}{after}"
    if updated != original:
        with tempfile.NamedTemporaryFile(mode="w", dir=ROOT, delete=False) as tmp:
            tmp.write(updated)
        replacement = Path(tmp.name)
        replacement.chmod(readme.stat().st_mode)
        replacement.replace(readme)


if __name__ == "__main__":
    refresh()
