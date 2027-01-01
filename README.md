# gwflow-hmftools-virusinterpreter

Run virusinterpreter for paired GRCh38 DNA analysis with gwflow. Starting with 0.1.1,
omit `image` to let gwflow fetch the public, digest-pinned Apptainer image.
Set `GWFLOW_IMAGE_CACHE` to a shared directory on clusters. Pass an absolute
SIF path to `image` to override the default. The executable must be on PATH.

The [example](example/workflow.py) shows the required inputs. Replace the
placeholder paths with your files. Set `WORKFLOW_SIF` only for local overrides
or source builds. The source manifest stays empty until release packaging.

See the [runtime definition](images/runtime/Apptainer.def) and
[package lock](images/runtime/envs/runtime/conda-linux-64.lock).
The integration test registers the analysis and uses a small gwflow job to
verify executable discovery, image retrieval, and reuse without sample data.
