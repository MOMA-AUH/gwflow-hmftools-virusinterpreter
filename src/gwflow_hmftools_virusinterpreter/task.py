import shlex
from pathlib import Path

from gwflow import Task, task_template

from .inputs import validate
from .parameters import validate_sample
from .resources import job_budget


@task_template
def virusinterpreter(*, tumor, summary, purple, metrics, taxonomy, reporting, blacklist, resources, image) -> Task:
    """Run hmftools-virus-interpreter:1.7.2--hdfd78af_0 in an explicitly staged SIF."""
    options, heap = job_budget(resources)

    validate_sample(tumor)
    staged = {"summary.tsv": summary, f"purple/{tumor}.purple.purity.tsv": purple["purity"],
              f"purple/{tumor}.purple.qc": purple["purple_qc"],
              f"metrics/{tumor}.bam_metric.summary.tsv": metrics["summary"],
              "taxonomy.tsv": taxonomy, "reporting.tsv": reporting, "blacklist.tsv": blacklist}
    outputs = {"annotated": f"{tumor}.virus.annotated.tsv"}
    args = ["virusinterpreter", f"-Xmx{heap}m", "-sample", tumor, "-purple_dir", "purple/",
            "-tumor_metrics_dir", "metrics/", "-virus_breakend_tsv", "summary.tsv",
            "-taxonomy_db_tsv", "taxonomy.tsv", "-virus_reporting_db_tsv", "reporting.tsv",
            "-virus_blacklisting_db_tsv", "blacklist.tsv", "-output_dir", "./"]

    validate(staged, image)
    task = Task(inputs=list(staged.values()))
    target = task.target("process", inputs=task.inputs, stage_as=staged,
                         outputs=list(outputs.values()), image=Path(image), **options)
    target << shlex.join(args)
    for key, filename in outputs.items():
        task.retain(key, source=target.output(filename), path=filename)
    return task
