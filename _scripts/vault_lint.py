#!/usr/bin/env python3
"""Check every note in the vault against the property schema in README.md.

The Bases in 80-Maps/ filter on frontmatter. A note with a missing or misspelled
`type` is invisible to every dashboard in the vault and will quietly rot, so this
script exists to catch that before it happens.

    python3 _scripts/vault_lint.py            # check the vault
    python3 _scripts/vault_lint.py --quiet    # errors only, no summary

Exits 0 when clean, 1 when any error is found. Warnings never fail the run.
"""

from __future__ import annotations

import argparse
import pathlib
import re
import sys

VAULT = pathlib.Path(__file__).resolve().parent.parent

SKIP_DIRS = {"_templates", "_attachments", "_scripts", "99-Private", ".obsidian", ".git"}

# Repo documentation, not vault notes — no frontmatter expected.
SKIP_FILES = {"README.md", "SETUP.md"}

DATE_RE = re.compile(r"^\d{4}-\d{2}-\d{2}$")

STATUSES = {
    "note": {"seed", "developing", "evergreen"},
    "source": {"unread", "read", "mined"},
    "angle": {"seed", "researching", "drafted", "shipped", "killed"},
    "person": {"watching", "active", "cold"},
    "project": {"active", "paused", "done"},
    "area": {"active", "dormant"},
    "daily": {"logged"},
    "moc": {"evergreen"},
}

REQUIRED = {
    "source": ["credibility", "verified"],
    "angle": ["heat"],
    "project": ["due"],
}

SCALE_1_5 = ("heat", "credibility")


def parse_frontmatter(text: str) -> dict | None:
    """Return the YAML frontmatter as a dict, or None if the note has none.

    Deliberately dependency-free: PyYAML is not guaranteed on a fresh machine and
    this only needs to handle the shapes the templates actually emit — scalars,
    inline empty lists, and block lists.
    """
    if not text.startswith("---"):
        return None
    end = text.find("\n---", 3)
    if end == -1:
        return None

    data: dict = {}
    key = None
    for raw in text[3:end].splitlines():
        line = raw.rstrip()
        if not line.strip() or line.lstrip().startswith("#"):
            continue

        if line.lstrip().startswith("- ") and key is not None:
            # `key:` on its own line parses to None; a following `- item` turns it
            # into the list it was always meant to be.
            if not isinstance(data.get(key), list):
                data[key] = []
            data[key].append(line.lstrip()[2:].strip().strip("\"'"))
            continue

        if ":" not in line:
            continue
        key, _, value = line.partition(":")
        key = key.strip()
        value = value.strip()

        if value in ("[]", "{}"):
            data[key] = []
        elif value == "":
            data[key] = None  # may be filled by a following block list
        else:
            data[key] = value.strip("\"'")
    return data


def as_int(value) -> int | None:
    try:
        return int(str(value).strip())
    except (TypeError, ValueError):
        return None


def check(path: pathlib.Path) -> tuple[list[str], list[str]]:
    errors: list[str] = []
    warnings: list[str] = []
    text = path.read_text(encoding="utf-8")

    fm = parse_frontmatter(text)
    if fm is None:
        return ["no frontmatter — invisible to every Base in 80-Maps/"], []

    note_type = fm.get("type")
    if not note_type:
        errors.append("missing `type`")
    elif note_type not in STATUSES:
        errors.append(f"unknown type {note_type!r} (expected one of {', '.join(sorted(STATUSES))})")

    created = fm.get("created")
    if not created:
        errors.append("missing `created`")
    elif not DATE_RE.match(str(created)):
        errors.append(f"`created` is {created!r}, expected YYYY-MM-DD")

    status = fm.get("status")
    if not status:
        errors.append("missing `status`")
    elif note_type in STATUSES and status not in STATUSES[note_type]:
        allowed = ", ".join(sorted(STATUSES[note_type]))
        errors.append(f"status {status!r} invalid for type {note_type!r} (expected: {allowed})")

    for prop in REQUIRED.get(str(note_type), []):
        if fm.get(prop) in (None, ""):
            warnings.append(f"`{prop}` is empty — {note_type} notes need it to sort correctly")

    for prop in SCALE_1_5:
        if fm.get(prop) not in (None, ""):
            number = as_int(fm[prop])
            if number is None or not 1 <= number <= 5:
                errors.append(f"`{prop}` is {fm[prop]!r}, expected an integer 1-5")

    if fm.get("verified") not in (None, "", "true", "false"):
        errors.append(f"`verified` is {fm['verified']!r}, expected true or false")

    for prop in ("updated", "due", "published", "last_contact"):
        value = fm.get(prop)
        if value not in (None, "", []) and not DATE_RE.match(str(value)):
            warnings.append(f"`{prop}` is {value!r}, expected YYYY-MM-DD")

    if note_type == "note" and not fm.get("up") and not fm.get("related"):
        warnings.append("no `up` or `related` link — this note will orphan")

    return errors, warnings


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--quiet", action="store_true", help="suppress the summary line")
    args = parser.parse_args()

    notes = sorted(
        p for p in VAULT.rglob("*.md")
        if not (SKIP_DIRS & set(p.relative_to(VAULT).parts))
        and p.relative_to(VAULT).as_posix() not in SKIP_FILES
    )

    total_errors = 0
    total_warnings = 0

    for path in notes:
        errors, warnings = check(path)
        total_errors += len(errors)
        total_warnings += len(warnings)
        if errors or warnings:
            print(f"\n{path.relative_to(VAULT)}")
            for message in errors:
                print(f"  ERROR   {message}")
            for message in warnings:
                print(f"  warning {message}")

    if not args.quiet:
        print(
            f"\n{len(notes)} notes checked · "
            f"{total_errors} error{'s' * (total_errors != 1)} · "
            f"{total_warnings} warning{'s' * (total_warnings != 1)}"
        )

    return 1 if total_errors else 0


if __name__ == "__main__":
    sys.exit(main())
