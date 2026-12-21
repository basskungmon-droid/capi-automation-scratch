import subprocess
import unittest
from pathlib import Path


SCRIPT = Path(__file__).resolve().parents[1] / "infra" / "run_probe.sh"


class TestRunProbe(unittest.TestCase):
    def test_arguments_are_not_reparsed_as_shell_code(self):
        result = subprocess.run(
            ["bash", str(SCRIPT), "printf", "<%s>\\n", "$(printf injected); *"],
            check=True,
            capture_output=True,
            text=True,
        )
        self.assertEqual(
            result.stdout, "Running probe command: printf\n<$(printf injected); *>\n"
        )

    def test_missing_command_fails(self):
        result = subprocess.run(["bash", str(SCRIPT)], capture_output=True, text=True)
        self.assertNotEqual(result.returncode, 0)
        self.assertIn("Usage:", result.stderr)


if __name__ == "__main__":
    unittest.main()
