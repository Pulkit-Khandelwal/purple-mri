# Population-template construction

Follow the [template guide](https://purple-mri.readthedocs.io/en/latest/template_construction.html)
for the two-stage segmentation/MRI workflow, manifest format, schedules,
reslicing order and quality control.

- `greedy_build_template.sh` and `pybatch.sh`: template driver and scheduler helper.
- `params_ssd.json`: six-iteration segmentation initialization.
- `params_ncc.json`: ten-iteration MRI refinement.
- `initialize_mri.py`: explicit MRI initialization interface with a headerless
  manifest and the final segmentation-template reference supplied by the user.
- `warp_and_mri_init_template.sh`: historical dataset-specific blueprint.

Run the driver with `-S` first to inspect its schedule. The segmentation example
finishes at iteration 05; the MRI example finishes at iteration 09. Negative
schedule endpoints count from the final iteration. The MRI example performs a
rigid update on the last iteration; read the final reslice command to select
the effective linear transform when composing stages.

Requirements: Bash, Greedy, `greedy_template_average`, Convert3D, `jq`, and Python 3.
The initialization helper uses the Python standard library. Keep paths free of
spaces and commas for the shell driver and use new output directories.

The driver is based on [Paul Yushkevich's Greedy template scripts](https://github.com/pyushkevich/greedy/tree/master/scripts/template).
