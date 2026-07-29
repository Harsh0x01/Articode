import subprocess
import json
from datetime import datetime


_COMMIT_FORMAT = json.dumps({
    "hash": "%H",
    "message": "%s",
    "author": "%an",
    "date": "%aI",
})


def generate(repo_path: str, from_tag: str | None = None, to_tag: str | None = None) -> dict:
    range_arg = f"{from_tag}..{to_tag or 'HEAD'}" if from_tag else f"--since='7 days ago'"

    result = subprocess.run(
        ["git", "log", range_arg, f"--pretty=format:{_COMMIT_FORMAT}"],
        capture_output=True,
        text=True,
        cwd=repo_path,
    )

    if result.returncode != 0:
        return {"changelog": f"Error: {result.stderr.strip()}", "entries": []}

    entries = []
    for line in result.stdout.strip().split("\n"):
        if not line.strip():
            continue
        try:
            entry = json.loads(line)
        except json.JSONDecodeError:
            continue

        msg = entry.get("message", "")
        commit_type = _classify_commit(msg)
        entries.append({
            "type": commit_type,
            "message": msg,
            "hash": entry.get("hash", "")[:7],
            "author": entry.get("author", ""),
            "date": entry.get("date", ""),
        })

    changelog = _format_changelog(entries)
    return {"changelog": changelog, "entries": entries}


def _classify_commit(message: str) -> str:
    prefixes = {
        "feat": "feature",
        "fix": "fix",
        "docs": "documentation",
        "chore": "chore",
        "refactor": "refactor",
        "test": "test",
        "style": "style",
        "perf": "performance",
    }
    for prefix, category in prefixes.items():
        if message.lower().startswith(prefix):
            return category
    return "other"


def _format_changelog(entries: list[dict]) -> str:
    if not entries:
        return "No changes in this period."

    lines = ["# Changelog\n"]
    grouped: dict[str, list[str]] = {}
    for e in entries:
        grouped.setdefault(e["type"], []).append(e["message"])

    for section in ["feature", "fix", "documentation", "refactor", "performance", "chore", "test", "other"]:
        items = grouped.get(section, [])
        if items:
            lines.append(f"### {section.capitalize()}")
            for item in items:
                lines.append(f"- {item}")
            lines.append("")

    return "\n".join(lines)
