import array
import math
from pathlib import Path
import shutil
import tempfile
import unittest

import test_cross_projection_native_pass_v4 as fixture
from block_factor_readback import vector
from native_joint_full_readback import check
from thermal_weight_enclosure import weight_interval


class FullJointReadbackTest(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.temp=tempfile.TemporaryDirectory();cls.base=Path(cls.temp.name)
        f=fixture.NativeJointPassTest()
        compact,result,_,_,cls.cpath=f.fixture(cls.base)
        cls.native,done=f.run_pass(cls.base,compact,result,cls.cpath,'native',65)
        if done.returncode:raise AssertionError(done.stderr)
        cls.pilot,done=f.run_pass(cls.base,compact,result,cls.cpath,'pilot',64)
        if done.returncode:raise AssertionError(done.stderr)
        cls.state=compact/'compact-state.bin';cls.upath=compact/'compact-u.bin';cls.qpath=compact/'compact-q.bin'
        cls.identities=['a'*64,result['padded_candidate_sha256'],'b'*64]
        state=vector(cls.state,660);cls.weights=cls.base/'weight-intervals.bin'
        cls.weights.write_bytes(array.array('d',(v for j in range(132)
            for v in weight_interval(state[132+j],state[264+j],1.25))).tobytes())
        cls.reference={label:cls.pilot/f'cross-{label}.bin' for label in ('h','g','p')}
        cls.reference.update(squares=cls.pilot/'cross-column-square.bin',weights=cls.pilot/'cross-weights.bin',
                             kernels=[cls.pilot/f'cross-kernel-{i}.bin' for i in (1,2)])

    @classmethod
    def tearDownClass(cls):cls.temp.cleanup()

    def setUp(self):
        self.root=self.base/self._testMethodName;shutil.copytree(self.native,self.root)

    def read(self):
        return check(self.root,self.reference,self.state,self.cpath,self.upath,self.qpath,
                     [65,67],3,'c'*64,self.identities,self.weights)

    def change(self,name,index,value):
        path=self.root/name;data=vector(path,path.stat().st_size//8);data[index]=value
        path.write_bytes(data.tobytes())

    def test_complete_both_orientations_against_independent_controls(self):
        r=self.read()
        self.assertTrue(r['complete_summaries']);self.assertEqual(r['completed_left_rows'],65)
        self.assertEqual(r['complete_LEFT_column_square_controls'],64)
        self.assertEqual(r['complete_RIGHT_column_square_controls'],3)
        self.assertEqual(r['all_projection_entries_finite'],3*3*132)
        for report in r['projections'].values():
            self.assertEqual(report['independent_complete_coefficients'],18)
            self.assertLessEqual(report['maximum_error_over_bound'],1.)
        self.assertLessEqual(r['count_aware_aggregate_max_error_over_bound'],1.)
        self.assertFalse(r['outward_certified']);self.assertFalse(r['physical_response_verified'])

    def test_old_and_partial_checkpoint_never_imply_complete_coverage(self):
        path=self.root/'cross-checkpoint.meta';before=path.read_text()
        lines=before.splitlines();lines[2]='65 67 3 64'
        partial='\n'.join(lines)+'\n'
        self.assertNotEqual(before,partial)
        for changed in (before.replace('checkpoint-v4','checkpoint-v3'),partial):
            path.write_text(changed)
            with self.assertRaises(ValueError):self.read()
        path.write_text(before)
        (self.root/'cross-progress.txt').write_bytes((self.pilot/'cross-progress.txt').read_bytes())
        with self.assertRaises(ValueError):self.read()

    def test_complete_RIGHT_tail_and_overlap_corruption_rejected(self):
        path=self.root/'cross-right-kernels.bin';before=path.read_bytes()
        for index in (0,64):
            self.change(path.name,index,99.)
            with self.subTest(index=index),self.assertRaises(ValueError):self.read()
            path.write_bytes(before)
        self.change('cross-p.bin',65*3,99.)
        with self.assertRaises(ValueError):self.read()

    def test_all_array_finiteness_shapes_and_pilot_bits(self):
        for name,index in (('cross-h.bin',64*3),('cross-g.bin',64*3),('cross-p.bin',64*3),
                           ('cross-column-square.bin',64),('cross-amax.bin',64)):
            path=self.root/name;before=path.read_bytes();self.change(name,index,math.nan)
            with self.subTest(name=name),self.assertRaises(ValueError):self.read()
            path.write_bytes(before)
        path=self.root/'cross-p.bin';before=path.read_bytes();path.write_bytes(before[:-8])
        with self.assertRaises(ValueError):self.read()
        path.write_bytes(before);self.change(path.name,0,99.)
        with self.assertRaises(ValueError):self.read()

    def test_complete_column_square_weight_and_global_summary_errors(self):
        for name,index,value in (('cross-column-square.bin',65,99.),('cross-amax.bin',65,99.),
                                 ('cross-weights.bin',100,99.),('cross-summary.bin',0,99.),
                                 ('cross-summary.bin',2,99.),('cross-column-square.bin',64,-1.)):
            path=self.root/name;before=path.read_bytes();self.change(name,index,value)
            with self.subTest(name=name,index=index),self.assertRaises(ValueError):self.read()
            path.write_bytes(before)


if __name__=='__main__':unittest.main()
