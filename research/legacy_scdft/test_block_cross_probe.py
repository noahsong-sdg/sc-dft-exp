"""Closed-form nonsymmetric measured-field probes and domain rejection."""
import array
from fractions import Fraction as F
from pathlib import Path
import tempfile
import unittest

from block_cross_probe import probes


class CrossProbeTest(unittest.TestCase):
    def test_exact_cross_blocks_without_inherited_basis_actions(self):
        with tempfile.TemporaryDirectory() as directory:
            root=Path(directory);u=[F(1,2),F(-1,4),F(1,8),F(3,8)]
            c=[F(1,4),F(1,8),F(-1,4),F(1,2)];d=[F(1,2),F(3,4),F(1,4),F(1)]
            f=[F(1,8),F(-1,4),F(3,8),F(1,2)]
            a=[[F(0) if i//2==j//2 else F((i+2*j)%5-2,8) for j in range(4)] for i in range(4)]
            image=[sum(a[i][j]*f[j] for j in range(4)) for i in range(4)]
            for name,values in (('u',u),('c',c)):
                with (root/name).open('wb') as stream:array.array('d',map(float,values)).tofile(stream)
            expected=[]
            for side,first in enumerate((0,2),1):
                m=1-sum(c[k]*d[k]*u[k] for k in range(first,first+2));w=1/m
                with (root/f'block-{side}-inverse.bin').open('wb') as stream:array.array('d',[float(w)]).tofile(stream)
                other=range(2,4) if side==1 else range(2)
                base=[image[i]+u[i]*sum(c[j]*f[j] for j in other) for i in range(first,first+2)]
                coef=w*sum(c[i]*d[i]*base[i-first] for i in range(first,first+2))
                y=[base[i-first]+u[i]*coef for i in range(first,first+2)]
                expected.append((sum(x*x for x in y)/sum((f[j]/d[j])**2 for j in other))**F(1,2))
            measured=probes(root,root/'u',root/'c',d,f,image,[2,2],1)
            self.assertFalse(measured['inherited_basis_actions_assumed'])
            for item,value in zip(measured['probes'],expected):self.assertAlmostEqual(item['unit_two_norm_lower_bound_probe'],value,delta=1e-14)
            for bad in ([0.,*d[1:]],[-1.,*d[1:]]):
                with self.assertRaisesRegex(ValueError,'Invalid'):probes(root,root/'u',root/'c',bad,f,image,[2,2],1)
            with (root/'block-1-inverse.bin').open('wb') as stream:array.array('d',[123.]).tofile(stream)
            with self.assertRaisesRegex(ValueError,'identity mismatch'):probes(root,root/'u',root/'c',d,f,image,[2,2],1)

    def test_owner_rejects_sampled_or_singular_parent(self):
        from unittest.mock import patch
        import temperature_block_cross_probe as owner
        m=dict(counts=[66867,67940],rank=58,temperature_kelvin=2)
        for full in ({'full_matrix_replayed':False}, {'full_matrix_replayed':True,'all_blocks_invertible':False}):
            with patch.object(owner,'accepted',return_value=(m,dict(independent_persisted_recheck=True,
                    independent_full_matrix_recheck=full),{})):
                with self.assertRaisesRegex(ValueError,'Unaccepted'):owner.analyze('m','r')
