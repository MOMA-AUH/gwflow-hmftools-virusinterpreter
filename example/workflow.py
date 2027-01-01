import os
from gwflow import Workflow
from gwflow_hmftools_virusinterpreter import virusinterpreter

inputs = dict(tumor="T", summary="T.virusbreakend.vcf.summary.tsv",
            purple={"purity": "T.purple.purity.tsv", "purple_qc": "T.purple.qc"},
            metrics={"summary": "T.bam_metric.summary.tsv"}, taxonomy="taxonomy_db.tsv",
            reporting="virus_reporting_db.tsv", blacklist="virus_blacklisting_db.tsv")
gwf = Workflow()
task = virusinterpreter(**inputs, resources=dict(cores=4, memory="16g", walltime="12:00:00"),
                 image=os.environ.get("WORKFLOW_SIF"))
analysis = gwf.task(task, key="pair")
