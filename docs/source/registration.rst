Paired registration
===================

.. admonition:: What this step does
   :class: purple-purpose

   Align an excised postmortem hemisphere with the same donor's antemortem
   *in vivo* or postmortem *in situ* scan. Seven anatomical channels guide the
   alignment despite differences in image contrast and tissue geometry.

.. figure:: _static/figure1a/registration.svg
   :width: 100%
   :alt: Seven-channel registration with moments, affine and deformable stages.

   Paired registration from Figure 1a. The white-matter channel includes white
   matter, amygdala and corpus callosum.

Use `registration_exvivo_invivo_greedy_v3.sh
<https://github.com/Pulkit-Khandelwal/purple-mri/blob/main/scripts/registration_exvivo_invivo_greedy_v3.sh>`_.
This separate research module is not a ``purple-mri run`` stage. It replaces
the older two-channel v2 example for the seven-channel protocol described here.
Install Bash, Greedy, Convert3D (``c3d``), Python 3, NumPy and NiBabel on the host.

Prepare anatomical channels
---------------------------

Supply two prepared single-hemisphere NIfTI class maps at nominal 1 mm spacing.
The fixed map represents the matched *in vivo* or *in situ* anatomy; the moving
map represents the *ex vivo* hemisphere. Both use this exact vocabulary:

.. list-table:: Registration classes
   :header-rows: 1
   :widths: 15 85

   * - Value
     - Anatomy
   * - 0
     - Background; no registration channel
   * - 1
     - Cortical gray matter
   * - 2
     - Putamen
   * - 3
     - Caudate
   * - 4
     - Globus pallidus
   * - 5
     - Thalamus
   * - 6
     - Combined white matter, amygdala and corpus callosum
   * - 7
     - Hippocampus

Map source segmentations into these classes before calling the script.
Raw FreeSurfer ``aseg``, DKT, detailed tissue and reconstruction maps do not
already satisfy this contract. Retain the anatomical definitions and remapping
used for each input, including the definition of the hippocampal class.

The maps may have different grids, but their headers must describe valid
physical coordinates. The driver checks integer values, channel presence and
geometry. It reports departures from nominal spacing without resampling.
``--hemi`` records anatomical side; it does not extract, flip or relabel a
hemisphere. Prepare the appropriate hemisphere upstream.

Run a pair
----------

From the repository root, edit paths and select the appropriate setting:

.. code-block:: bash

   bash scripts/registration_exvivo_invivo_greedy_v3.sh \
     --cohort upenn --hemi lh \
     --fixed-labels /absolute/inputs/in_vivo_classes.nii.gz \
     --moving-labels /absolute/inputs/ex_vivo_classes.nii.gz \
     --moving-mri /absolute/inputs/ex_vivo_mri.nii.gz \
     --out-dir /absolute/results/new_registration --threads 8

Use ``--cohort umc`` for the NABCA *ex vivo* to *in situ* setting and choose
the actual side. The output directory must not already exist. Add ``--dry-run``
to validate the inputs and print the planned commands without execution.
The optional MRI must already share the moving map's physical coordinates;
it is resliced after registration and does not drive optimization.

The documented UPenn exception permits ``--omit-hippocampus`` only when moving
class 7 is absent, fixed class 7 is present, and classes 1 to 6 are nonempty in
both maps. Other missing channels are not silently omitted.

Optimization and outputs
------------------------

The driver creates binary class channels with equal default weights, then uses:

* moments initialization with NCC, radius ``2x2x2``;
* 12-DOF affine registration with NCC and ``100x50x10`` iterations;
* stationary-velocity deformable registration with SSD, ``100x50x20`` iterations
  and smoothing parameters ``8.0mm 1.0mm``.

The output includes ``registration_channels/``, ``moments.mat``, ``affine.mat``,
``warp.nii.gz``, ``moving_labels_in_fixed.nii.gz``, and, when requested,
``moving_mri_in_fixed.nii.gz``. Commands, input checks and execution details are
recorded in ``commands.sh``, ``run.json`` and ``run.log``.

Labels use ``LABEL 0.2vox`` interpolation; MRI uses linear interpolation.
The reslicing chain is ``warp.nii.gz affine.mat`` on the fixed reference grid.
Additional cortical parcels can be propagated separately with the same chain
and label interpolation. DKT parcels are downstream evaluation regions, not
additional registration channels.

Quality control
---------------

Check donor pairing, anatomical side and each prepared channel before running.
Inspect the final MRI and class overlays at cortical boundaries, deep nuclei,
MTL structures, cut margins and regions of marked deformation. Execution success
and a ``SUCCESS.txt`` marker do not establish anatomical accuracy.

For group analyses across donors, continue with :doc:`template_construction`
and :doc:`group_analysis`; within-donor registration and population alignment
serve different purposes.
