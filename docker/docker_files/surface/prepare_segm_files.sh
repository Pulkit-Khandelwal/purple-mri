#!/usr/bin/env bash
set -eo pipefail
working_dir=$1
str_split=$2
generated_files_folder=$3
segm_path=$4
hemis=$5
case "$hemis" in
    lh) cortex=3;  putamen=12; caudate=11; pallidum=13; thalamus=10; wm=2;  ventricle=4;  mtl=17 ;;
    rh) cortex=42; putamen=51; caudate=50; pallidum=52; thalamus=49; wm=41; ventricle=43; mtl=53 ;;
    *)  echo "Expected lh or rh, got: $hemis" >&2; exit 2 ;;
esac
read -r -a subjects <<< "$str_split"
for subj in "${subjects[@]}"; do
    base="${generated_files_folder}/${subj}_purple_corrected"
    # Keep the authoritative 10-label result intact. No repeated per-label CC cleanup.
    cp "${segm_path}/${subj}.nii.gz" "${base}.nii.gz"
    # Surface-only working copy: upstream convention treats WMH as WM.
    c3d "${base}.nii.gz" -replace 6 7 -o "${base}_surface_working.nii.gz"
    work="${base}_surface_working.nii.gz"
    # Encode anatomical labels for the selected hemisphere.
    c3d "$work" -replace 1 "$cortex" 2 "$putamen" 3 "$caudate" 4 "$pallidum" 5 "$thalamus" 7 "$wm" 8 "$ventricle" 9 192 10 "$mtl" \
        -o "${base}_FS_labels.nii.gz"
    mri_convert "${base}_FS_labels.nii.gz" "${generated_files_folder}/${subj}_aseg.mgz"
    cp "${generated_files_folder}/${subj}_aseg.mgz" "${generated_files_folder}/${subj}_aseg.presurf.mgz"
    c3d "${base}_FS_labels.nii.gz" \
        -replace 0 100 "$cortex" 142 "$caudate" 150 "$putamen" 151 "$pallidum" 152 "$thalamus" 149 "$wm" 241 "$ventricle" 143 "$mtl" 153 \
        -o "${base}_FS_labels_presurf_100.nii.gz"
    mri_convert "${base}_FS_labels_presurf_100.nii.gz" "${generated_files_folder}/${subj}_aseg.presurf_100.mgz"
    # Only the derived tessellation mask keeps its largest combined component.
    c3d "$work" -replace 1 0 10 0 -binarize \
        -o "${base}_WM_mask.nii.gz"
    c3d "${base}_WM_mask.nii.gz" -comp -threshold 1 1 1 0 \
        -o "${base}_WM_mask_cc.nii.gz"
    mri_convert "${base}_WM_mask_cc.nii.gz" "${generated_files_folder}/${subj}_wm.mgz"
    cp "${generated_files_folder}/${subj}_wm.mgz" "${generated_files_folder}/${subj}_filled.mgz"
    c3d "$work" -replace 1 "$cortex" 2 "$wm" 3 "$wm" 4 "$wm" 5 "$wm" 7 "$wm" 8 "$wm" 9 "$wm" 10 0 \
        -o "${base}_ribbon.nii.gz"
    c3d "$work" -threshold 1 1 1 0 -o "${base}_${hemis}.ribbon.nii.gz"
    mri_convert "${base}_${hemis}.ribbon.nii.gz" "${generated_files_folder}/${subj}_${hemis}.ribbon.mgz"
    mri_convert "${base}_ribbon.nii.gz" "${generated_files_folder}/${subj}.ribbon.mgz"
done
