Release notes
=============

1.2.1
-----

The current Python package, Docker image and Singularity artifact are version
1.2.1:

* Python: ``python -m pip install purple-mri==1.2.1``.
* Docker: ``pulks/docker_purple_mri:v1.2.1``.
* Singularity: ``oras://registry-1.docker.io/pulks/singularity_purple_mri:v1.2.1``.

The Python launcher selects the 1.2.1 Docker tag. The inspected Docker release
uses hemisphere-specific FreeSurfer anatomical codes during surface preparation,
with a common pseudo-MRI intensity scheme for both sides. See
:doc:`containers` for recorded artifact identities and :doc:`source_navigation`
for the active implementation paths.

Documentation refresh
~~~~~~~~~~~~~~~~~~~~~

The README and documentation share the original Figure 1a SVG, with standalone
white-background components for the workflow pages. Installation routes and
ITK-SNAP guidance come first. The registration guide describes the seven-channel
v3 driver; template construction includes explicit MRI initialization and
transform composition; group analysis distinguishes thickness from deformation-
derived measurements. The template SSD example also corrects the option spacing
from ``SSD-moments`` to ``SSD -moments``.

Repository documentation changes do not republish the existing PyPI wheel,
Docker image or SIF. The explicit initialization helper and this documentation
refresh belong to the repository update, not a claimed new container build.

1.2.0
-----

Version 1.2.0 provides coordinated Python, Docker and Singularity distributions
for contrast-aware segmentation, cortical reconstruction and atlas merging.

Processing
~~~~~~~~~~~~

* Explicit T2w, CISS, FLASH and T2* routing, with Task278 refinement for FLASH/T2*.
* MTL rim correction in the detailed tissue merge across all four contrasts.
* FLASH connected-component GM cleanup before reconstruction-label generation.
* ``11_final_merged`` detailed labels and ``12_surface_labels`` reconstruction
  vocabulary generated before cortical surface reconstruction.
* Seven native-grid atlas merges that replace cortical GM 101 and preserve
  detailed noncortical structures.
* Reuse of existing atlas projections with surface/annotation provenance checks.

Python interface
~~~~~~~~~~~~~~~~~~

The CLI adds ``--contrast``, ``--dl-dir``, ``--surface-dir``, ``--resume``,
``--preflight-only``, ``--save-qc-volumes`` and ``--max-roi-voxels``. Full runs use
``OUTPUT/dl``, ``OUTPUT/surface`` and ``OUTPUT/atlases``. The launcher records
immutable image identity, input hashes, container state and resumed attempts.

For migration from 1.1.0, supply the acquisition contrast and use the complete
v1.2.0 DL root with ``--dl-dir`` when reusing predictions for surfaces. The
reconstruction input is ``12_surface_labels``. See :doc:`quickstart` and
:doc:`outputs` for current commands and paths.

Distribution
~~~~~~~~~~~~~~

* Python: ``python -m pip install purple-mri==1.2.0``.
* Docker: ``pulks/docker_purple_mri:v1.2.0``.
* Singularity: ``oras://registry-1.docker.io/pulks/singularity_purple_mri:v1.2.0``.

The Python package remains a lightweight launcher. Native dependencies and
trained models are supplied by the container images. Documentation updates are
published from repository source independently of package/container releases.
