"""The workflow source_repo input must be a GitHub owner/repo name."""
import subprocess
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
VALIDATOR = ROOT / "scripts" / "validate_source_repo.py"


class SourceRepo(unittest.TestCase):
    def validate(self, value):
        return subprocess.run(
            [sys.executable, str(VALIDATOR), value],
            capture_output=True,
            text=True,
        )

    def test_empty_value_uses_current_repository(self):
        self.assertEqual(self.validate("").returncode, 0)

    def test_owner_and_repo_are_accepted(self):
        self.assertEqual(self.validate("rshnkunwar/my-testers").returncode, 0)

    def test_local_path_is_rejected_with_guidance(self):
        result = self.validate("../myshop_app")
        self.assertNotEqual(result.returncode, 0)
        self.assertIn("GitHub owner/repo", result.stdout)
        self.assertIn("use app_dir", result.stdout)


if __name__ == "__main__":
    unittest.main()
