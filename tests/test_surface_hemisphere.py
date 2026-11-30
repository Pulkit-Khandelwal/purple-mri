"""Exercise the container surface-preparation script with recording tool stubs.

These tests verify hemisphere dispatch and intensity/label encodings. They do
not emulate neuroimaging algorithms or validate anatomical reconstruction.
"""
import json
import os
from pathlib import Path
import subprocess
import tempfile
import unittest

SCRIPT = Path(__file__).resolve().parents[1] / 'docker/docker_files/surface/prepare_segm_files.sh'
STUB = '''#!/usr/bin/env python3
import json, os, pathlib, sys
args=sys.argv[1:]
with open(os.environ['PURPLE_TEST_COMMANDS'], 'a') as f:
 f.write(json.dumps([pathlib.Path(sys.argv[0]).name, *args])+'\\n')
if pathlib.Path(sys.argv[0]).name == 'c3d':
 if '-o' in args: pathlib.Path(args[args.index('-o')+1]).touch()
else:
 pathlib.Path(args[-1]).touch()
'''

def replaced(values, command):
    a = command.index('-replace') + 1
    b = command.index('-o')
    mapping = dict(zip(map(int, command[a:b:2]), map(int, command[a+1:b:2])))
    return [mapping.get(v, v) for v in values]

class HemispherePreparationTests(unittest.TestCase):
    def run_case(self, hemi):
        with tempfile.TemporaryDirectory() as tmp:
            root=Path(tmp); bins=root/'bin'; bins.mkdir()
            seg=root/'seg'; seg.mkdir(); (seg/'case001.nii.gz').touch()
            output=root/'out'; output.mkdir(); log=root/'commands.jsonl'
            for tool in ('c3d', 'mri_convert'):
                p=bins/tool;p.write_text(STUB);p.chmod(0o755)
            env=dict(os.environ, PATH=str(bins)+os.pathsep+os.environ['PATH'],
                     PURPLE_TEST_COMMANDS=str(log))
            proc=subprocess.run(['bash',str(SCRIPT),str(root),'case001',str(output),str(seg),hemi],
                                env=env,capture_output=True,text=True)
            commands=[json.loads(l) for l in log.read_text().splitlines()] if log.exists() else []
            return proc,commands

    def test_left_and_right_anatomy_with_identical_pseudo_intensities(self):
        expected={
            'lh':[0,3,12,11,13,10,2,4,192,17],
            'rh':[0,42,51,50,52,49,41,43,192,53],
        }
        for hemi in expected:
            with self.subTest(hemisphere=hemi):
                result,commands=self.run_case(hemi)
                self.assertEqual(result.returncode,0,result.stderr)
                anatomical=next(c for c in commands if c[0]=='c3d' and c[-1].endswith('_FS_labels.nii.gz'))
                ids=replaced([0,1,2,3,4,5,7,8,9,10],anatomical)
                self.assertEqual(ids,expected[hemi])
                pseudo=next(c for c in commands if c[0]=='c3d' and c[-1].endswith('_FS_labels_presurf_100.nii.gz'))
                self.assertEqual(replaced(ids,pseudo),[100,142,151,150,152,149,241,143,192,153])
                ribbon=next(c for c in commands if c[0]=='c3d' and c[-1].endswith('_ribbon.nii.gz'))
                cortex,wm=(3,2) if hemi=='lh' else (42,41)
                self.assertEqual(replaced([1,2,3,4,5,7,8,9,10],ribbon),[cortex,wm,wm,wm,wm,wm,wm,wm,0])

    def test_invalid_hemisphere_fails_before_processing(self):
        result,commands=self.run_case('both')
        self.assertEqual(result.returncode,2)
        self.assertIn('Expected lh or rh',result.stderr)
        self.assertEqual(commands,[])

if __name__=='__main__':unittest.main()
