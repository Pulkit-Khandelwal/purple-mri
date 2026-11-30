Groupwise anatomical analysis
=============================

.. admonition:: What this step does
   :class: purple-purpose

   Relate anatomical measurements across donors to pathology or other variables.
   Regional summaries, common-surface measurements and template-space volumes
   support complementary analyses at different spatial scales.

.. figure:: _static/figure1a/group_analysis.svg
   :width: 100%
   :alt: Native measurements and a donor design table enter models in common surface or volumetric coordinates.

   Surface- and voxel-based group analysis from Figure 1a.

These are separate research workflows under
`glm/ <https://github.com/Pulkit-Khandelwal/purple-mri/tree/main/glm>`_.
They contain dataset-specific paths, subject lists and statistical settings;
edit those before execution. They are not stages of ``purple-mri run``.

Regional analysis
-----------------

Extract atlas-defined thickness, area, cortical volumes or subcortical volumes
from the native outputs. Assemble one consistent subject-by-region table and
join it to the biological measurements. Regional analyses do not require
resampling each subject into a common voxel grid if anatomical definitions are
consistent. The repository's `regional statistics example
<https://github.com/Pulkit-Khandelwal/purple-mri/blob/main/glm/get_roi_statistics.sh>`_
illustrates extraction; model fitting and covariates depend on the study.

Possible analyses include partial correlations, multiple regression and
mixed-effects models, with a prespecified multiple-comparison procedure.

Surface-based analysis
----------------------

Map cortical measurements to *fsaverage* using the registered spheres. Review
hemisphere correspondence, medial-wall exclusion and the smoothing kernel.
When combining left and right hemispheres, use an explicit cross-hemisphere
correspondence rather than renaming files.

The reference sequence, after editing paths and settings, is:

.. code-block:: bash

   bash glm/warp_to_template_space.sh
   python glm/prepare_vtk_files_for_glm.py
   bash glm/glm.sh

`warp_to_template_space.sh
<https://github.com/Pulkit-Khandelwal/purple-mri/blob/main/glm/warp_to_template_space.sh>`_
resamples measurements and writes VTK data in common surface coordinates.
`prepare_vtk_files_for_glm.py
<https://github.com/Pulkit-Khandelwal/purple-mri/blob/main/glm/prepare_vtk_files_for_glm.py>`_
converts point arrays to cell arrays and replaces zero thickness with NaN in
its example preparation. Match that convention to the mesh model; a cell array
is not a vertex array. Verify how missing measurements are handled.

Build the design matrix and contrasts in exactly the same subject order as the
merged measurement arrays. A typical general linear model is:

.. code-block:: text

   cortical thickness ~ pathology + age + sex + imaging_interval

Choose pathology measures and covariates for the study, such as p-tau burden,
neuronal loss, postmortem interval or antemortem scan interval. The supplied
`glm.sh <https://github.com/Pulkit-Khandelwal/purple-mri/blob/main/glm/glm.sh>`_
uses ``mesh_merge_arrays`` and ``meshglm`` with example settings including
5 mm smoothing and 1,000 permutations. These defaults are not a statement of
the manuscript's final inference settings. Set the actual model, contrasts,
permutations and correction method before analysis.

The surface example writes merged measurement VTKs and statistical VTKs, such
as ``all_hemis.glm_merged_5mm_pial.vtk`` and
``all_hemis.glm_output_for_ABETA_5mm_pial.vtk``. Inspect the output array names
and inference settings before interpreting coefficients, t statistics or
corrected probabilities. ParaView can display these maps.

Voxel-based cortical-thickness analysis
---------------------------------------

Use the transformations described in :doc:`template_construction` to map each
donor's continuous thickness estimates into the study-specific volumetric grid.
Analyze the thickness values within a common mask using the study's design,
covariates, smoothing and multiple-comparison procedure. Preserve millimeter
units. Volumetric slices and cortical renderings can show the same voxel-based
statistical map; a surface rendering alone does not make an analysis surface-based.

Deformation-based morphometry is a different outcome
----------------------------------------------------

Deformation-based morphometry analyzes deformation-derived quantities, such as
Jacobian determinants. The separate `glm_dbm.sh example
<https://github.com/Pulkit-Khandelwal/purple-mri/blob/main/glm/glm_dbm.sh>`_
multiplies a warped gray-matter measure by a Jacobian map and uses FSL
``randomise``. That modulated tissue outcome is distinct from cortical thickness
and is not a substitute for the paper's voxel-based thickness analysis.

Dependencies and quality control
--------------------------------

The surface examples use FreeSurfer, ``mesh_merge_arrays``, ``meshglm`` and Python.
The supplied VTK preparation script imports NumPy, SciPy, pandas, VTK, PyTorch,
PyMeshLab, PyKeOps, GeomLoss and Plotly; install its actual requirements if using
that script. The separate modulation example additionally needs Greedy,
Convert3D and FSL. Inspect binary compatibility on the processing host.

Before inference, check subject ordering, exclusion masks, missing values,
hemisphere correspondence, units, model rank and contrast definitions.
Keep regional tables, design/contrast files, commands and corrected statistical
maps together. :doc:`qc` covers the anatomical checks that precede these analyses.
