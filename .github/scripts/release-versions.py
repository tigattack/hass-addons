import json
import os
import subprocess
from pathlib import Path


def config_paths(app):
    for extension in ("json", "yml", "yaml"):
        yield Path(app) / f"config.{extension}"


def version(config, path):
    result = subprocess.check_output(["yq", "-o=json", ".version", "-"], input=config)
    value = json.loads(result)
    if not isinstance(value, str) or not value:
        raise SystemExit(f"{path}: expected a non-empty version string")
    return value


def release_versions(before, apps):
    previous_paths = set()
    if before != "0" * 40:
        tree = subprocess.check_output(
            [
                "git",
                "ls-tree",
                "-r",
                "--name-only",
                "-z",
                f"{before}^{{commit}}",
                "--",
                *apps,
            ]
        )
        previous_paths = set(tree.decode().split("\0"))

    releases = {}
    for app in apps:
        current = next((path for path in config_paths(app) if path.is_file()), None)
        if current is None:
            continue
        current_version = version(current.read_bytes(), current)
        previous = next(
            (path for path in config_paths(app) if path.as_posix() in previous_paths),
            None,
        )
        if previous is not None:
            old_config = subprocess.check_output(
                ["git", "show", f"{before}:{previous.as_posix()}"]
            )
            if current_version == version(old_config, previous):
                continue
        releases[app] = current_version
    return releases


if __name__ == "__main__":
    releases = release_versions(os.environ["BEFORE"], json.loads(os.environ["APPS"]))
    with open(os.environ["GITHUB_OUTPUT"], "a", encoding="utf-8") as output:
        print(f"versions={json.dumps(releases, separators=(',', ':'))}", file=output)
