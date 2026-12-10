"""Refresh the README's public project activity table using only GitHub's API."""

from datetime import datetime
import json
from pathlib import Path
import re
from urllib.request import Request, urlopen


OWNER = "varadshajith"
PUBLIC_PROJECTS = (
    "mockmate-gemma",
    "PromptPilot",
    "recall_telegram_bot",
    "movie-recommendation",
)
START = "<!-- profile-activity:start -->"
END = "<!-- profile-activity:end -->"


def github_json(path):
    # Deliberately anonymous: this read path must be incapable of reading private repos.
    url = "https://api.github.com" + path
    request = Request(
        url,
        headers={
            "Accept": "application/vnd.github+json",
            "User-Agent": "public-profile-activity",
        },
    )
    with urlopen(request, timeout=10) as response:
        if response.geturl() != url:
            raise ValueError("A featured repository moved; update the allowlist.")
        return json.load(response)


def require_public_repo(repo, get_json):
    meta = get_json(f"/repos/{repo}")
    if (
        meta.get("private") is not False
        or meta.get("visibility") != "public"
        or meta.get("full_name") != repo
    ):
        raise ValueError(f"{repo} is no longer the expected public repository.")


def project_row(name, get_json=github_json):
    if name not in PUBLIC_PROJECTS:
        raise ValueError("Project is not allowlisted.")
    repo = f"{OWNER}/{name}"
    require_public_repo(repo, get_json)

    # The commits endpoint defaults to the repository's default branch.
    latest = get_json(f"/repos/{repo}/commits?per_page=1")[0]
    sha = latest["sha"]
    if not re.fullmatch(r"[0-9a-f]{40}", sha):
        raise ValueError(f"Unexpected commit ID for {repo}.")
    day = datetime.strptime(latest["commit"]["committer"]["date"], "%Y-%m-%dT%H:%M:%SZ").date().isoformat()
    url = f"https://github.com/{repo}"
    return f"| [{name}]({url}) | [`{sha[:7]}`]({url}/commit/{sha}) | {day} |"


def update(readme, get_json=github_json):
    if readme.count(START) != 1 or readme.count(END) != 1:
        raise ValueError("Expected exactly one pair of profile activity markers.")
    first = readme.index(START) + len(START)
    last = readme.index(END)
    if last < first or readme[first] != "\n" or readme[last - 1] != "\n":
        raise ValueError("Profile activity markers are not on separate lines.")
    rows = ["| Project | Latest commit | Date (UTC) |", "| :--- | :--- | :--- |"]
    rows.extend(project_row(name, get_json) for name in PUBLIC_PROJECTS)
    return readme[:first] + "\n" + "\n".join(rows) + "\n" + readme[last:]


def main():
    require_public_repo(f"{OWNER}/{OWNER}", github_json)
    readme = Path(__file__).resolve().parents[1] / "README.md"
    # Build everything before writing, so API failure keeps the last good table.
    old = readme.read_bytes().decode("utf-8")
    new = update(old)
    if old != new:
        readme.write_bytes(new.encode("utf-8"))


if __name__ == "__main__":
    main()
