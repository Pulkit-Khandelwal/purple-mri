Access routes and source navigation
===================================

.. admonition:: What this guide provides
   :class: purple-purpose

   Find the implementation behind each interface and processing step.
   Start with an access route; use the source links when inspecting or adapting
   a particular operation.

Access routes
-------------

Use :doc:`installation` and :doc:`quickstart` for the Python CLI,
:doc:`docker` for direct Docker, :doc:`singularity` for cluster execution, or
:doc:`itksnap` for a compatible remote service.

.. list-table:: Active implementations
   :header-rows: 1
   :widths: 30 70

   * - Component
     - Source
   * - Python command-line interface
     - `pkg_src/purple_mri/cli.py <https://github.com/Pulkit-Khandelwal/purple-mri/blob/main/pkg_src/purple_mri/cli.py>`_
   * - Docker command construction
     - `pkg_src/purple_mri/containers.py <https://github.com/Pulkit-Khandelwal/purple-mri/blob/main/pkg_src/purple_mri/containers.py>`_
   * - Model/stage selection and default image
     - `pkg_src/purple_mri/workflows.py <https://github.com/Pulkit-Khandelwal/purple-mri/blob/main/pkg_src/purple_mri/workflows.py>`_
   * - Container dispatcher
     - `commands_nnunet_inference.sh <https://github.com/Pulkit-Khandelwal/purple-mri/blob/main/docker/docker_files/commands_nnunet_inference.sh>`_
   * - Surface-stage orchestration
     - `run_exvivo_surface.sh <https://github.com/Pulkit-Khandelwal/purple-mri/blob/main/docker/docker_files/run_exvivo_surface.sh>`_
   * - Hemisphere-specific surface preparation
     - `prepare_segm_files.sh <https://github.com/Pulkit-Khandelwal/purple-mri/blob/main/docker/docker_files/surface/prepare_segm_files.sh>`_
   * - White/pial surfaces and cortical atlases
     - `parcellation.sh <https://github.com/Pulkit-Khandelwal/purple-mri/blob/main/docker/docker_files/surface/parcellation.sh>`_
   * - Paired registration
     - `registration_exvivo_invivo_greedy_v3.sh <https://github.com/Pulkit-Khandelwal/purple-mri/blob/main/scripts/registration_exvivo_invivo_greedy_v3.sh>`_
   * - Population templates
     - `scripts/intensity_template/ <https://github.com/Pulkit-Khandelwal/purple-mri/tree/main/scripts/intensity_template>`_
   * - Group analyses
     - `glm/ <https://github.com/Pulkit-Khandelwal/purple-mri/tree/main/glm>`_
   * - ITK-SNAP service integration
     - `purple-dss <https://github.com/Pulkit-Khandelwal/purple-dss>`_

Left and right hemispheres
--------------------------

Choose ``--hemi lh`` or ``--hemi rh`` for the actual anatomical side. In the
active container source, ``docker/docker_files/surface/prepare_segm_files.sh``
selects the corresponding FreeSurfer anatomical codes before surface
reconstruction. Gray matter uses 3/42 and white matter uses 2/41 for left/right,
respectively; deep structures and ventricles also use the matching side.
The pseudo-MRI intensity scheme is identical for both hemispheres.

The standalone ``purple_mri/`` scripts and the older native scripts under
``pkg_src/purple_mri/scripts/`` are historical workflows with different input
contracts. They are not the container implementation; see :doc:`legacy`.
Editing a repository file does not modify an already published Docker image or
SIF. Container rebuilds and package publication are separate release operations.

Model identifiers
-----------------

A **task** is an nnU-Net dataset/model identifier used to select trained weights
and their input/output conventions. It is not a subject ID, anatomical code or
job number. :doc:`segmentation` introduces the task IDs used by the processing
pipeline; :doc:`cli` lists the available stage names.
