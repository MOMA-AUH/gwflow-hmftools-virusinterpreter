"""Register the installed package in a real gwflow workflow without submitting jobs."""
import argparse
import json
import os
import runpy
from pathlib import Path

parser = argparse.ArgumentParser()
parser.add_argument("--workdir", type=Path, required=True)
work = parser.parse_args().workdir
work.mkdir(parents=True)
os.environ.setdefault("WORKFLOW_SIF", "/fixture.sif")
example = runpy.run_path(Path(__file__).resolve().parents[2] / "example/workflow.py")
outputs = sorted(example["analysis"].outputs)
assert "annotated" in outputs
(work / "fixture-evidence.json").write_text(json.dumps({"registered_outputs": outputs}))
