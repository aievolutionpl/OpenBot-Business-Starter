import json
import subprocess
import sys
import tempfile
import unittest
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

PACKAGE = Path(__file__).resolve().parents[1]
INSTALLER = PACKAGE / "install_files.py"


class InstallTest(unittest.TestCase):
    def setUp(self):
        scratch = tempfile.TemporaryDirectory()
        self.addCleanup(scratch.cleanup)
        self.shared = Path(scratch.name)
        self.workspace = self.shared / "jarvis-workspace"

    def run_installer(self, *args, success=True):
        completed = subprocess.run(
            [sys.executable, str(INSTALLER), *map(str, args)],
            capture_output=True,
            text=True,
        )
        if success:
            self.assertEqual(completed.returncode, 0, completed.stderr)
            return json.loads(completed.stdout)
        self.assertEqual(completed.returncode, 2, completed.stdout)
        return completed.stderr

    def test_package(self):
        result = self.run_installer()
        self.assertEqual((result["roles"], result["imageTools"]), (12, 2))
        self.assertEqual((result["skills"], result["avatars"]), (14, 14))

    def test_preview_install_and_repeat(self):
        preview = self.run_installer("--shared", self.shared)
        self.assertEqual(set(preview["files"].values()), {"missing"})
        self.assertFalse(self.workspace.exists())
        first = self.run_installer("--shared", self.shared, "--apply")
        self.assertEqual(len(first["files"]), 5)
        self.assertEqual(set(first["files"].values()), {"created"})
        second = self.run_installer("--shared", self.shared, "--apply")
        self.assertEqual(set(second["files"].values()), {"present"})

    def test_preserve_edit_and_restore_missing_file(self):
        self.run_installer("--shared", self.shared, "--apply")
        tasks = self.workspace / "TASKS.md"
        tasks.write_text("Mój wpis", encoding="utf-8")
        (self.workspace / "output/README.md").unlink()
        result = self.run_installer("--shared", self.shared, "--apply")
        self.assertEqual(result["files"]["TASKS.md"], "preserved")
        self.assertEqual(result["files"]["output/README.md"], "created")
        self.assertEqual(tasks.read_text(encoding="utf-8"), "Mój wpis")

    def test_path_conflict_does_not_partially_install(self):
        self.workspace.mkdir()
        (self.workspace / "projects").write_text("owned", encoding="utf-8")
        self.run_installer("--shared", self.shared, "--apply", success=False)
        self.assertEqual(sorted(path.name for path in self.workspace.iterdir()), ["projects"])

    def test_concurrent_file_install(self):
        def install():
            return self.run_installer("--shared", self.shared, "--apply")

        with ThreadPoolExecutor(max_workers=2) as executor:
            results = list(executor.map(lambda _: install(), range(2)))
        for name in results[0]["files"]:
            statuses = {result["files"][name] for result in results}
            self.assertEqual(statuses, {"created", "present"})
            self.assertEqual(
                (self.workspace / name).read_bytes(),
                (PACKAGE / "workspace" / name).read_bytes(),
            )


if __name__ == "__main__":
    unittest.main()
