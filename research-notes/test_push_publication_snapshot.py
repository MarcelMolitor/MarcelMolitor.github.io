"""Offline Git integration tests: no external remote or credentials."""
import os
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest

from push_publication_snapshot import SNAPSHOT, PROTECTED

SCRIPT = Path(__file__).with_name("push_publication_snapshot.py").resolve()


class PushTests(unittest.TestCase):
    def git(self, cwd, *args):
        return subprocess.check_output(
            ["git", *args], cwd=cwd, env=self.env, stderr=subprocess.STDOUT, text=True
        ).strip()

    def write(self, repo, path, value):
        target = repo / path
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_text(value, encoding="utf-8")
        self.git(repo, "add", path)

    def commit(self, repo, path, value):
        self.write(repo, path, value)
        self.git(repo, "commit", "-m", "test change")
        return self.git(repo, "rev-parse", "HEAD")

    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        root = Path(self.temp.name)
        self.remote, self.seed, self.local = [root / n for n in ("remote.git", "seed", "local")]
        self.env = dict(os.environ, GIT_AUTHOR_NAME="Test", GIT_AUTHOR_EMAIL="test@example.invalid",
                        GIT_COMMITTER_NAME="Test", GIT_COMMITTER_EMAIL="test@example.invalid",
                        GIT_CONFIG_NOSYSTEM="1", GIT_CONFIG_GLOBAL=os.devnull)
        self.git(root, "init", "--bare", "--initial-branch=main", str(self.remote))
        self.git(root, "clone", self.remote.as_uri(), str(self.seed))
        for path in PROTECTED:
            self.write(self.seed, path, "baseline\n")
        self.write(self.seed, "unrelated.txt", "baseline\n")
        self.git(self.seed, "commit", "-m", "baseline")
        self.git(self.seed, "push", "origin", "main")
        # Match Actions' default shallow checkout, including detached HEAD.
        self.git(root, "clone", "--depth=1", self.remote.as_uri(), str(self.local))
        self.git(self.local, "checkout", "--detach", "HEAD")
        self.snapshot = self.commit(self.local, SNAPSHOT, "new snapshot\n")

    def advance(self, path, value):
        sha = self.commit(self.seed, path, value)
        self.git(self.seed, "push", "origin", "main")
        return sha

    def run_script(self):
        return subprocess.run([sys.executable, str(SCRIPT)], cwd=self.local, env=self.env,
                              capture_output=True, text=True)

    def remote_head(self):
        return self.git(self.remote, "rev-parse", "main")

    def remote_file(self, path):
        return self.git(self.remote, "show", "main:" + path)

    def test_normal_push(self):
        result = self.run_script()
        self.assertEqual(result.returncode, 0, result.stdout + result.stderr)
        self.assertEqual(self.remote_head(), self.snapshot)

    def test_unrelated_update_preserved(self):
        other = self.advance("unrelated.txt", "other writer\n")
        result = self.run_script()
        self.assertEqual(result.returncode, 0, result.stdout + result.stderr)
        self.assertEqual(self.remote_file("unrelated.txt"), "other writer")
        self.assertEqual(self.remote_file(SNAPSHOT), "new snapshot")
        self.assertEqual(self.git(self.remote, "rev-parse", "main^"), other)

    def test_newer_snapshot_preserved(self):
        newer = self.advance(SNAPSHOT, "newer snapshot\n")
        result = self.run_script()
        self.assertNotEqual(result.returncode, 0)
        self.assertIn("Protected inputs", result.stdout)
        self.assertEqual(self.remote_head(), newer)

    def test_registry_change_blocks_retry(self):
        newer = self.advance("research-notes/publications.json", "new registry\n")
        result = self.run_script()
        self.assertNotEqual(result.returncode, 0)
        self.assertIn("Protected inputs", result.stdout)
        self.assertEqual(self.remote_head(), newer)

    def test_helper_change_blocks_retry(self):
        newer = self.advance("research-notes/zenodo_api.py", "changed helper\n")
        result = self.run_script()
        self.assertNotEqual(result.returncode, 0)
        self.assertIn("Protected inputs", result.stdout)
        self.assertEqual(self.remote_head(), newer)

    def test_non_snapshot_commit_rejected(self):
        self.commit(self.local, "unrelated.txt", "unexpected\n")
        before = self.remote_head()
        result = self.run_script()
        self.assertNotEqual(result.returncode, 0)
        self.assertIn("snapshot-only", result.stdout)
        self.assertEqual(self.remote_head(), before)

    def test_rejected_push_without_remote_advance(self):
        hook = self.remote / "hooks" / "pre-receive"
        hook.write_text("#!/bin/sh\nexit 1\n")
        hook.chmod(0o755)
        before = self.remote_head()
        result = self.run_script()
        self.assertNotEqual(result.returncode, 0)
        self.assertIn("Remote has not advanced", result.stdout)
        self.assertEqual(self.remote_head(), before)

    def test_second_push_rejected_no_third_attempt(self):
        self.advance("unrelated.txt", "other writer\n")
        marker = self.remote / "attempts"
        hook = self.remote / "hooks" / "pre-receive"
        hook.write_text(f"#!/bin/sh\necho attempt >> '{marker}'\nexit 1\n")
        hook.chmod(0o755)
        before = self.remote_head()
        result = self.run_script()
        self.assertNotEqual(result.returncode, 0, result.stdout + result.stderr)
        self.assertIn("One retry failed", result.stdout)
        # Git rejects the initial non-fast-forward locally, so only the retry
        # reaches pre-receive. A third push would create a second marker.
        self.assertEqual(marker.read_text().splitlines(), ["attempt"])
        self.assertEqual(self.remote_head(), before)


if __name__ == "__main__":
    unittest.main()
