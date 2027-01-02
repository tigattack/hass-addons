import runpy
import subprocess
import unittest
from contextlib import chdir
from pathlib import Path
from tempfile import TemporaryDirectory
from unittest.mock import patch

release_versions = runpy.run_path(Path(__file__).with_name("release-versions.py"))[
    "release_versions"
]
check_output = subprocess.check_output


class ReleaseVersionsTest(unittest.TestCase):
    def test_only_changed_versions_and_new_apps_publish(self):
        old_configs = {
            "unchanged/config.json": b'{"version":"1.0.0"}',
            "bumped/config.yaml": b'version: "1.0.0"\n',
        }

        def run(args, **kwargs):
            if args[:2] == ["git", "ls-tree"]:
                return b"\0".join(path.encode() for path in old_configs) + b"\0"
            if args[:2] == ["git", "show"]:
                return old_configs[args[2].split(":", 1)[1]]
            return check_output(args, **kwargs)

        with TemporaryDirectory() as directory, chdir(directory):
            for app, current in {
                "unchanged": "1.0.0",
                "bumped": "1.0.1",
                "new": "1.0.0",
            }.items():
                Path(app).mkdir()
                Path(app, "config.yaml").write_text(
                    f'version: "{current}"\n', encoding="utf-8"
                )
            with patch("subprocess.check_output", side_effect=run):
                self.assertEqual(
                    release_versions(
                        "before", ["unchanged", "bumped", "new", "missing"]
                    ),
                    {"bumped": "1.0.1", "new": "1.0.0"},
                )


if __name__ == "__main__":
    unittest.main()
