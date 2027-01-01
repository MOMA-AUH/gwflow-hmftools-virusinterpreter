import runpy
import unittest
from pathlib import Path
from unittest.mock import patch

from gwflow_hmftools_virusinterpreter import virusinterpreter


class TaskTests(unittest.TestCase):
    def test_graph(self):
        with patch.dict("os.environ", WORKFLOW_SIF="/test.sif"):
            example = runpy.run_path(Path(__file__).resolve().parents[2] / "example/workflow.py")
        target = example["task"].targets["process"]
        self.assertIn("annotated", example["analysis"].outputs)
        self.assertTrue(target.spec.startswith("virusinterpreter "))
        self.assertCountEqual(target.inputs, target.stage_as.values())
        with self.assertRaisesRegex(ValueError, "image"):
            virusinterpreter(**example["inputs"], resources=dict(cores=1, memory="1g", walltime="01:00:00"),
                    image="relative.sif")
