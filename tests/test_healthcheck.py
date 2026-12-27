"""Run the container probe without loading third-party packages."""

import os
from pathlib import Path
import subprocess
import sys
import tempfile
import time
import unittest


PROBE = Path(__file__).resolve().parents[1] / "healthcheck.py"


class HealthcheckTests(unittest.TestCase):
    def test_probe_exit_status(self):
        with tempfile.TemporaryDirectory() as directory:
            heartbeat = Path(directory) / "web-metrics-scraper-health"
            for age, expected in [(None, 1), (0, 0), (181, 1), (-60, 1)]:
                with self.subTest(age=age):
                    if age is not None:
                        heartbeat.touch()
                        timestamp = time.time() - age
                        os.utime(heartbeat, (timestamp, timestamp))
                    result = subprocess.run(
                        [sys.executable, "-S", str(PROBE)],
                        env={**os.environ, "TMPDIR": directory},
                        capture_output=True,
                        check=False,
                    )
                    self.assertEqual(result.stderr, b"")
                    self.assertEqual(result.returncode, expected)
