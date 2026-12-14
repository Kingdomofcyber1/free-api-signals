"""Smoke tests with dummy/recorded data only. No API keys, no live calls."""
import compileall
import pathlib
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[1]


class TestRepoHygiene(unittest.TestCase):
    def test_readme_exists(self):
        self.assertTrue((ROOT / "README.md").is_file())

    def test_no_env_file_committed(self):
        self.assertFalse((ROOT / ".env").exists())

    def test_python_files_compile(self):
        self.assertTrue(compileall.compile_dir(ROOT, quiet=1))

    def test_dummy_signal_threshold(self):
        # Dummy recorded-style values only.
        prices = [100.0, 102.0, 101.0, 105.0]
        change_pct = (prices[-1] - prices[0]) / prices[0] * 100
        self.assertAlmostEqual(change_pct, 5.0)


if __name__ == "__main__":
    unittest.main()
