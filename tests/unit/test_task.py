import runpy
import unittest
from pathlib import Path
from unittest.mock import patch

from gwflow_hmftools_virusinterpreter import virusinterpreter


class TaskTests(unittest.TestCase):
    def test_default_image(self):
        ref = "oras://ghcr.io/moma-auh/gwflow-hmftools-virusinterpreter@sha256:" + "a" * 64
        with patch.dict("os.environ", clear=True), patch("gwflow_hmftools_virusinterpreter.inputs.files") as resources:
            manifest = resources.return_value.joinpath.return_value.read_text
            manifest.return_value = '{"runtime":{"registry_ref":"' + ref + '"}}'
            example = runpy.run_path(Path(__file__).resolve().parents[2] / "example/workflow.py")
            self.assertEqual(example["task"].targets["process"].image, ref)
            manifest.return_value = "{}"
            with self.assertRaisesRegex(ValueError, "No released image"):
                runpy.run_path(Path(__file__).resolve().parents[2] / "example/workflow.py")

    def test_graph(self):
        with patch.dict("os.environ", WORKFLOW_SIF="/test.sif"):
            example = runpy.run_path(Path(__file__).resolve().parents[2] / "example/workflow.py")
        target = example["task"].targets["process"]
        self.assertIn("annotated", example["analysis"].outputs)
        self.assertEqual(Path(target.image), Path("/test.sif"))
        self.assertTrue(target.spec.startswith("virusinterpreter "))
        self.assertCountEqual(target.inputs, target.stage_as.values())
        with self.assertRaisesRegex(ValueError, "image"):
            virusinterpreter(**example["inputs"], resources=dict(cores=1, memory="1g", walltime="01:00:00"),
                    image="relative.sif")
