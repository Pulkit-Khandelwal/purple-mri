purple-mri
==========

**Penn Utilities for Registration and ParcelLation of Ex vivo MRI**

Open source toolkit for reconstruction, segmentation, parcellation, registration and groupwise analysis for high resolution postmortem imaging

.. figure:: _static/figure1a/figure_1a.svg
   :width: 100%
   :target: _static/figure1a/figure_1a.svg
   :alt: Segmentation, cortical reconstruction, parcellation, paired registration and groupwise analysis.
   :class: purple-example purple-overview

   From postmortem MRI to anatomical measurements and group analysis.
   Select the figure to open the full-resolution artwork.

With ``purple-mri``, high-resolution postmortem MRI can be processed into
anatomical segmentations, cortical surfaces and atlas-based parcellations in
native specimen space. Segmentation-guided registration links paired scans,
while volumetric templates and common surface coordinates support groupwise
analyses of anatomy and pathology. The local processing pipeline is available
through Docker, Singularity/Apptainer and a Python command-line interface;
ITK-SNAP provides access through compatible remote services.

Choose your access route
------------------------

.. list-table::
   :header-rows: 1
   :widths: 25 75

   * - Route
     - Start here
   * - Python CLI / PyPI
     - :doc:`installation`, then :doc:`quickstart`. The lightweight launcher runs Docker.
   * - Docker
     - :doc:`docker` for direct execution on a Linux Docker host.
   * - Singularity / Apptainer
     - :doc:`singularity` for the published SIF and cluster execution.
   * - ITK-SNAP / DSS
     - :doc:`itksnap` for illustrated remote submission and download.

Current local release: **1.2.1**. Registration, template construction and group
analysis are separate research modules with their own host dependencies.
The illustrated DSS service has its own version and supported inputs.

.. code-block:: bash

   python -m pip install 'purple-mri==1.2.1'
   purple-mri pull
   purple-mri run exvivo_dl exvivo_surface \
     --contrast flash --hemi rh \
     --input /absolute/path/inputs --output /absolute/path/new_results \
     --license /absolute/path/license.txt --threads 8 --gpus device=0

Choose the actual contrast and hemisphere. Read :doc:`inputs` before running,
then use :doc:`outputs` and :doc:`qc` to review the results.

Using this guide
----------------

Start with an access route and a complete example. The workflow pages then
explain each processing step, its inputs and outputs, and the corresponding
source files. :doc:`source_navigation` identifies the active container code and
the separate research and historical workflows.

Introductory video
------------------

.. raw:: html

   <div class="purple-video">
     <iframe src="https://www.youtube-nocookie.com/embed/DBdzbIAJBw4"
             title="purple-mri introductory video"
             loading="lazy"
             allow="accelerometer; autoplay; clipboard-write; encrypted-media; gyroscope; picture-in-picture; web-share"
             allowfullscreen></iframe>
   </div>

`Watch the introductory video on YouTube <https://youtu.be/DBdzbIAJBw4>`_.

.. toctree::
   :maxdepth: 1
   :caption: Start here

   installation
   quickstart
   docker
   singularity
   itksnap
   cli
   source_navigation
   inputs
   outputs

.. toctree::
   :maxdepth: 1
   :caption: Processing and quality control

   segmentation
   posthoc_correction
   parcellation
   qc

.. toctree::
   :maxdepth: 1
   :caption: Registration and group analysis

   registration
   template_construction
   group_analysis

.. toctree::
   :maxdepth: 1
   :caption: Reference

   troubleshooting
   containers
   legacy
   release_notes
   publishing
   api
   usage
   citations

Development and Evolution
---------------------------

``purple-mri`` originated at the **University of Pennsylvania** in the
`Penn ADRD Trajectories, Copathology, and Heterogeneity (PATCH) Lab
<https://patchlab.pennbrain.upenn.edu/>`_ within the
`Penn Image Computing and Science Laboratory (PICSL)
<https://www.med.upenn.edu/sbia/>`_.

The framework was conceived by **Pulkit Khandelwal and Paul A. Yushkevich**
and grew out of Pulkit's doctoral research at Penn on the computational
analysis of ultra-high-resolution postmortem MRI in Alzheimer's disease and
related dementias.

The initial development focused on segmentation, image registration, cortical
surface reconstruction, anatomical parcellation, spatial normalization, and
quantitative morphometric analysis of high-resolution postmortem human brain
MRI.

The development of ``purple-mri`` was closely integrated with Penn's broader
neurodegeneration research ecosystem. Collaborations with the
`Penn Alzheimer's Disease Research Center (ADRC)
<https://www.med.upenn.edu/adrc/>`_ and the
`Penn Frontotemporal Degeneration Center (FTDC)
<https://www.med.upenn.edu/ftd/>`_ enabled the methods to be developed and
evaluated across deeply characterized postmortem brain specimens spanning
Alzheimer's disease, Lewy body disease, frontotemporal lobar degeneration,
and related neuropathologies.

Through the PATCH Lab, these efforts brought together computational
neuroimaging at PICSL with postmortem MRI, neuropathology, and clinical
characterization from the Penn ADRC, Penn FTDC, and collaborating Penn
research programs. This environment enabled ``purple-mri`` to evolve from
individual image-processing methods into an integrated framework for studying
structure-pathology relationships across the postmortem human brain.

The framework has subsequently expanded beyond its original focus on
neurodegenerative disease. At
`Massachusetts General Hospital (MGH)
<https://www.massgeneral.org/>`_ and
`Harvard Medical School
<https://hms.harvard.edu/>`_, work at the
`Athinoula A. Martinos Center for Biomedical Imaging
<https://www.martinos.org/>`_ has extended ``purple-mri`` toward
high-resolution multimodal postmortem imaging of the developing human brain.

In collaboration with investigators at
`Boston Children's Hospital
<https://www.childrenshospital.org/>`_, these developments have included
cortical reconstruction and anatomical parcellation of postmortem infant MRI,
infant-specific atlas mapping, multimodal image analysis, and comparison with
normative in vivo brain development.

``purple-mri`` has therefore evolved from a framework developed for
7 Tesla postmortem MRI in Alzheimer's disease and related dementias into a
broader computational platform for studying human brain anatomy across the
lifespan, from early postnatal development to late-life neurodegeneration.


Scientific Context
--------------------

Postmortem MRI provides a bridge between macroscopic neuroimaging and
microscopic neuropathology.

Ultra-high-resolution MRI of fixed human brain tissue can reveal anatomical
patterns that are difficult to resolve with conventional in vivo imaging,
while retaining a three-dimensional coordinate system in which imaging,
histology, pathology, and antemortem measurements can be related.

``purple-mri`` was developed to support this type of multiscale analysis.

In neurodegenerative disease, the framework enables whole-hemisphere
morphometric analyses and spatial association of cortical and subcortical
anatomy with neuropathological measurements.

In developmental applications, the same computational framework is being
extended to high-resolution multimodal postmortem infant MRI, allowing
cortical anatomy and developmental patterns to be compared with normative
in vivo imaging.
