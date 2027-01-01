# gwflow-hmftools-virusinterpreter

Use the virusinterpreter task for GRCh38 paired DNA analysis. Supply an absolute SIF path
for hmftools-virus-interpreter:1.7.2--hdfd78af_0 with the executable on PATH. The package does not bundle an image.

See [example/workflow.py](example/workflow.py) for the file inputs and budget.
Replace example paths with actual files and set WORKFLOW_SIF before planning.
The installed-package fixture checks registration only. Validate the runtime
separately with the reference bundle and the paired workflow.
