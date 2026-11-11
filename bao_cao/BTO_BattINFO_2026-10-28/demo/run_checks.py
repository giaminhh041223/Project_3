"""Run reproducible model checks and save an auditable JSON/log result."""
import io
import json
import platform
import unittest
from datetime import datetime, timezone
from pathlib import Path

here = Path(__file__).resolve().parent
stream = io.StringIO()
suite = unittest.defaultTestLoader.discover(str(here), pattern="test_simulator.py")
result = unittest.TextTestRunner(stream=stream, verbosity=2).run(suite)
(here / "test_log.txt").write_text(stream.getvalue(), encoding="utf-8")
report = {"executed_utc": datetime.now(timezone.utc).isoformat(), "python": platform.python_version(),
          "tests_run": result.testsRun, "failures": len(result.failures), "errors": len(result.errors),
          "skipped": len(result.skipped), "success": result.wasSuccessful(),
          "scope": "Synthetic fixture validation and two hand-calculated optimizer checks; not physical BESS acceptance."}
(here / "test_results.json").write_text(json.dumps(report, indent=2), encoding="utf-8")
print(stream.getvalue())
print(json.dumps(report, indent=2))
raise SystemExit(0 if result.wasSuccessful() else 1)
