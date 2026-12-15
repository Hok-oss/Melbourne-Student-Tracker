import os
import sys
import unittest

# Ensure the project root and script/ folder are importable
PROJECT_ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
SCRIPT_DIR = os.path.join(PROJECT_ROOT, "script")
for path in (PROJECT_ROOT, SCRIPT_DIR):
    if path not in sys.path:
        sys.path.insert(0, path)


class TestRepositorySetup(unittest.TestCase):
    def test_script_directory_exists(self):
        self.assertTrue(os.path.isdir(SCRIPT_DIR))


if __name__ == "__main__":
    unittest.main()