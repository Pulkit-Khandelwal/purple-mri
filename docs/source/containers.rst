Docker and Singularity distributions
======================================

The Python package provides the Docker launcher. Docker and the Singularity SIF
provide the scientific environment and trained weights. Follow :doc:`quickstart`,
:doc:`docker` or :doc:`singularity` for your execution route.

Docker v1.2.1
---------------

The release image is ``pulks/docker_purple_mri:v1.2.1``. Its registry manifest
was checked on 29 November 2026:

.. code-block:: text

   sha256:e39b799b305181f1ae7d0c9de491962b35f25a931b4b9b5bafb61680170818b2

The CLI records the actual immutable image ID, available registry digests and
input hashes for each run. A compatible digest reference can be selected with
``--image``. An image tag is a human-readable reference; archive the resolved
identity with the analysis.

Singularity v1.2.1
--------------------

The native-runtime SIF is published at:

.. code-block:: text

   oras://registry-1.docker.io/pulks/singularity_purple_mri:v1.2.1

The checked OCI manifest digest is
``sha256:3061b353c1bb21cc4eec23ad823cc5c8b84db8bf0aae3e20f9dd9e51f075c068``.
This is the registry artifact identity, not the SIF file's checksum.

Download using the ORAS URI and retain the SIF's SHA-256 alongside the runtime
version and run log. A SIF checksum, Docker image ID and OCI registry digest
identify different artifacts. The SIF includes its native-runtime setup; keep
the published image and its build provenance together.

The local CLI's ``purple_run.json`` belongs to the Python execution route.
Direct Docker and SIF examples save their image identity and logs explicitly.
All routes require specimen-level review of the scientific outputs.
