#!/usr/bin/env python3
"""Run existing pure pump-mapping regressions without importing Home Assistant."""
import importlib.util
from pathlib import Path
import sys
import types
import unittest

ROOT = Path(__file__).resolve().parents[1]
package = types.ModuleType("custom_components.sicce_contrall")
package.__path__ = [str(ROOT / "custom_components/sicce_contrall")]
sys.modules[package.__name__] = package
spec = importlib.util.spec_from_file_location("sicce_pump_regressions", ROOT / "tests/test_pump_speed.py")
module = importlib.util.module_from_spec(spec)
spec.loader.exec_module(module)
result = unittest.TextTestRunner(verbosity=2).run(unittest.defaultTestLoader.loadTestsFromModule(module))
raise SystemExit(0 if result.wasSuccessful() else 1)
