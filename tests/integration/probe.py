"""Use the image selected by the installed wrapper in a tiny worker job."""

import runpy

from gwflow import Task, Workflow, task_template


@task_template
def probe(*, image):
    task = Task(inputs=[])
    target = task.target("inspect", inputs=[], outputs=["binary.txt"], image=image)
    target << "command -v virusinterpreter > binary.txt"
    task.retain("binary", source=target.output("binary.txt"), path="binary.txt")
    return task


analysis = runpy.run_path("analysis.py")
image = analysis["task"].targets["process"].image
gwf = Workflow(defaults=dict(cores=1, memory="1g", walltime="00:05:00"))
gwf.task(probe(image=image), key="pair", result_dir="probe")
