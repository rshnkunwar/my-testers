#!/usr/bin/env python3
"""Validate the optional GitHub repository input used to check out an app."""
import re
import sys


def is_github_repository(value):
    if not value:
        return True
    parts = value.split("/")
    return (
        len(parts) == 2
        and all(part not in ("", ".", "..") for part in parts)
        and re.fullmatch(r"[A-Za-z0-9_.-]+/[A-Za-z0-9_.-]+", value) is not None
    )


if __name__ == "__main__":
    if len(sys.argv) != 2 or not is_github_repository(sys.argv[1]):
        print(
            "::error::source_repo must be a GitHub owner/repo name (not a local path); "
            "use app_dir for a folder in this repository"
        )
        raise SystemExit(1)
