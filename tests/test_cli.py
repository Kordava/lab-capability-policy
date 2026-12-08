"""Verify lab-capability-policy through the installed command."""
import json
import subprocess
import tempfile
import unittest
from pathlib import Path


class CommandTests(unittest.TestCase):
    """Compare command results with independently specified cases."""

    def test_examples(self):
        """Check valid outputs and diagnostic failures through JSON and process status."""
        cases = [('intersect',
          {'role': ['screen', 'print', 'screen', 'file'],
           'equipment': ['screen', 'clipboard', 'print']},
          {'allowed': ['print', 'screen'], 'excluded': {'clipboard': 'role', 'file': 'equipment'}},
          None),
         ('empty role',
          {'role': [], 'equipment': ['print']},
          {'allowed': [], 'excluded': {'print': 'role'}},
          None)]
        with tempfile.TemporaryDirectory() as work:
            scenario = Path(work) / "scenario.json"
            for name, payload, expected, diagnostic in cases:
                with self.subTest(case=name):
                    scenario.write_text(json.dumps(payload), encoding="utf-8")
                    result = subprocess.run(["lab-capability-policy", scenario], capture_output=True,
                                            text=True, timeout=8)
                    if diagnostic is None:
                        self.assertEqual(result.returncode, 0, result.stderr)
                        self.assertEqual(json.loads(result.stdout), expected)
                    else:
                        self.assertEqual(result.returncode, 2)
                        self.assertEqual(result.stdout, "")
                        self.assertIn(diagnostic, result.stderr)
