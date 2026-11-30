import json
from pathlib import Path
import tempfile
import unittest
from unittest.mock import patch
from scripts.deploy import deploy, parse_debug

ROOT = Path(__file__).resolve().parents[1]


class DeploymentTests(unittest.TestCase):
    def test_simulation_writes_expected_files(self):
        with tempfile.TemporaryDirectory() as directory, patch.dict("os.environ", {}, clear=True):
            output = Path(directory) / "result"
            result = deploy(ROOT / "config/deployment.json", output)
            self.assertEqual(result["mode"], "simulation")
            self.assertEqual(json.loads((output / "deployment.json").read_text()), result)
            self.assertIn("deployment-complete", (output / "diagnostics.log").read_text())

    def test_refuses_non_fixture_config(self):
        with tempfile.TemporaryDirectory() as directory:
            config = Path(directory) / "config.json"
            config.write_text('{"APPLICATION_SECRET":"another-value"}')
            with self.assertRaises(ValueError):
                deploy(config, Path(directory) / "output")
            self.assertFalse((Path(directory) / "output").exists())

    def test_refuses_existing_output(self):
        with tempfile.TemporaryDirectory() as directory, patch.dict("os.environ", {}, clear=True):
            output = Path(directory)
            sentinel = output / "keep.txt"
            sentinel.write_text("keep")
            with self.assertRaises(FileExistsError):
                deploy(ROOT / "config/deployment.json", output)
            self.assertEqual(sentinel.read_text(), "keep")

    def test_debug_input(self):
        self.assertTrue(parse_debug("true"))
        self.assertFalse(parse_debug("false"))
        for value in ["yes", "", "True"]:
            with self.assertRaises(ValueError):
                parse_debug(value)
