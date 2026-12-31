import subprocess
import sys
import unittest
from pathlib import Path

PROJECT = Path(__file__).resolve().parent.parent


def run_cli(*args):
    return subprocess.run(
        [sys.executable, "-B", "-m", "book_loans", *args],
        cwd=PROJECT,
        capture_output=True,
        text=True,
    )


class CliTest(unittest.TestCase):
    def test_prints_the_fee_with_two_decimals(self):
        result = run_cli("2030-03-15", "2030-03-18")
        self.assertEqual(result.returncode, 0)
        self.assertEqual(result.stdout.strip(), "1.50")

    def test_rejects_an_invalid_date(self):
        result = run_cli("2030-03-15", "2030-02-31")
        self.assertEqual(result.returncode, 2)
        self.assertIn("2030-02-31", result.stderr)


if __name__ == "__main__":
    unittest.main()
