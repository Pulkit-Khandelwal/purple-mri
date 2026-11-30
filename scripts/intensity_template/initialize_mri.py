#!/usr/bin/env python3
"""Initialize an MRI template from completed segmentation-template transforms.

Adapted from purple-mri/scripts/intensity_template/warp_and_mri_init_template.sh.
Requires greedy and greedy_template_average in PATH. Does not run inference.
"""
import argparse
import csv
import json
import re
import shutil
import subprocess
from pathlib import Path


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument('--manifest', type=Path, required=True,
                   help='Headerless CSV: case identifier, absolute MRI path')
    p.add_argument('--segmentation-dir', type=Path, required=True)
    p.add_argument('--reference', type=Path, required=True,
                   help='Final segmentation-template image used for resampling')
    p.add_argument('--output', type=Path, required=True,
                   help='New directory; parent must exist')
    args = p.parse_args()
    for binary in ('greedy', 'greedy_template_average'):
        if not shutil.which(binary):
            p.error(f'Required executable not in PATH: {binary}')
    args.reference = args.reference.resolve(strict=True)
    args.segmentation_dir = args.segmentation_dir.resolve(strict=True)
    args.output = args.output.resolve()
    rows = []
    seen = set()
    with args.manifest.open(newline='') as stream:
        for number, row in enumerate(csv.reader(stream), 1):
            if not row:
                continue
            if len(row) != 2:
                p.error(f'Manifest row {number} must contain exactly two fields')
            case, filename = (v.strip() for v in row)
            if not re.fullmatch(r'[A-Za-z0-9][A-Za-z0-9_.-]*', case) or case in seen:
                p.error(f'Invalid or duplicate case identifier at row {number}')
            seen.add(case)
            mri = Path(filename)
            if not mri.is_absolute():
                p.error(f'MRI path must be absolute at row {number}')
            mri = mri.resolve(strict=True)
            warp = args.segmentation_dir / f'warp_{case}_to_template.nii.gz'
            affine = args.segmentation_dir / f'affine_{case}_to_template.mat'
            for required in (mri, warp, affine):
                if not required.is_file():
                    p.error(f'Missing input: {required}')
            rows.append((case, mri, warp, affine))
    if not rows:
        p.error('The MRI manifest is empty')
    # This helper expects the example segmentation schedule, whose final linear
    # transform is the affine matrix. Other schedules require explicit review.
    args.output.mkdir(exist_ok=False)
    commands = []
    warped = []
    with (args.output / 'commands.jsonl').open('w') as command_log:
        def run(command):
            commands.append(command)
            command_log.write(json.dumps(command) + '\n')
            command_log.flush()
            subprocess.run(command, check=True)

        for case, mri, warp, affine in rows:
            target = args.output / f'{case}_mri_initial.nii.gz'
            run(['greedy', '-d', '3', '-rf', str(args.reference),
                 '-ri', 'LINEAR', '-rm', str(mri), str(target),
                 '-r', str(warp), str(affine)])
            if not target.is_file():
                raise RuntimeError(f'Resampling did not create {target}')
            warped.append((case, target))
        template = args.output / 'mri_initial_template.nii.gz'
        run(['greedy_template_average', '-d', '3', '-i',
             *(str(path) for _, path in warped), str(template),
             '-U', '1', '-N', '0', '.98', '0', '1'])
        if not template.is_file():
            raise RuntimeError('MRI averaging did not create the initial template')
    with (args.output / 'manifest_mri_warped.csv').open('w', newline='') as stream:
        csv.writer(stream).writerows(warped)
    print(f'Created {template}')


if __name__ == '__main__':
    main()
