from array import array
import copy
import json
from pathlib import Path
import tempfile
import unittest
from unittest.mock import patch

import expanded_moment_basis as basis
from inverse_material_run import identity
from projected_gram_enclosure import projected_gram


class ExpandedMomentBasisTest(unittest.TestCase):
    def fixture(self,root,rank=2):
        args=[root/(n+'.json') for n in ('full-m','full-r','screen-m','screen-r','screen-v')]
        for p in args:p.write_text('{}')
        singular=[2.,1.] if rank==2 else [1.]*rank;counts=[rank+1,rank+2];width=min(48,rank)
        gram=[[[singular[i]**2 if i==j else 0.]*2 for j in range(rank)] for i in range(rank)]
        s=[[float(i==j)/singular[j] for j in range(width)] for i in range(rank)];payloads=[]
        for side in (1,2):
            for suffix,values in (('singular',singular),('vt',[float(i==j) for i in range(rank) for j in range(rank)])):
                p=root/f'block-{side}-factor-{suffix}.bin';p.write_bytes(array('d',values).tobytes());payloads.append(p)
        selection=root/'selection.json';selection.write_text(json.dumps(dict(inputs=[identity(p) for p in payloads])))
        ci=dict(headSha='fixture',status='completed',conclusion='success')
        m=dict(selection=str(selection),source_ci=ci,source_commit='fixture')
        r=dict(independent_persisted_recheck=True,full_input_coverage=True,independent_persisted_column_checks=sum(counts),source_ci=ci,source_commit='fixture')
        pins={str(p):identity(p) for p in (*args[:2],selection,*payloads)}
        data=dict(rank=rank,counts=counts,transforms=[[row[:min(16,rank)] for row in s] for _ in range(2)],blocks=[dict(gram=copy.deepcopy(gram)) for _ in range(2)],pins=copy.deepcopy(pins))
        sm=dict(source_ci=ci,inputs=[identity(p) for p in (*args[:2],selection,*payloads)])
        bound=projected_gram(gram,s);a,b=basis.replay_bounds(bound['gram_intervals'])
        sr=dict(inputs=[identity(p) for p in args[:2]],source_ci=ci,source_commit='fixture',original_gram_unchanged=True,exact_stored_transform_points=True,
                blocks=[dict(side=side,candidates=[dict(width=width,transform_rows=s,**bound)]) for side in (1,2)])
        args[2].write_text(json.dumps(sm));args[3].write_text(json.dumps(sr))
        sv=dict(result=identity(args[3]),independent_rounded_interval_gershgorin_replay=True,all_prefix16_controls_equal=True,all_classifications_unchanged=True,
                rows=[dict(side=side,width=width,replayed_lower=a,replayed_upper=b,positive_lower=True) for side in (1,2)])
        args[4].write_text(json.dumps(sv));return args,m,r,pins,data,sm,sr,sv

    def test_reconstructs_actual_expanded_gram_and_pins_screen(self):
        with tempfile.TemporaryDirectory() as directory:
            args,m,r,pins,data,*_=self.fixture(Path(directory))
            with patch.object(basis,'accepted',return_value=(m,r,pins)),patch.object(basis.base,'context',return_value=(None,None,None,data)):
                selected=basis.parents(*args)
            self.assertEqual(selected['expanded_block_width'],2)
            self.assertEqual(selected['basis_gram_lower'],1.)
            self.assertEqual(selected['basis_gram_upper'],1.)
            for p in args[2:]:self.assertEqual(selected['pins'][str(p)],identity(p))

    def test_real_48_column_basis_extends_16_column_prefix(self):
        with tempfile.TemporaryDirectory() as directory:
            args,m,r,pins,data,*_=self.fixture(Path(directory),rank=58)
            prefix=copy.deepcopy(data['transforms'])
            with patch.object(basis,'accepted',return_value=(m,r,pins)),patch.object(basis.base,'context',return_value=(None,None,None,data)):
                selected=basis.parents(*args)
            self.assertEqual(selected['expanded_block_width'],48)
            self.assertEqual(len(selected['transforms'][0][0]),48)
            self.assertEqual([[row[:16] for row in s] for s in selected['transforms']],prefix)
            self.assertEqual(selected['basis_gram_lower'],1.)

    def test_rejects_stale_screen_transform_gram_replay_and_parent(self):
        for mutation in ('transform','gram','replay','coverage','missing-pin','source-ci','parent-ci','screen-input','prefix'):
            with self.subTest(mutation=mutation),tempfile.TemporaryDirectory() as directory:
                args,m,r,pins,data,sm,sr,sv=self.fixture(Path(directory))
                if mutation=='transform':sr['blocks'][0]['candidates'][0]['transform_rows'][0][0]=.75
                if mutation=='gram':data['blocks'][0]['gram'][0][0]=[-4.,-4.]
                if mutation=='replay':sv['rows'][0]['replayed_lower']=2.
                if mutation=='coverage':r['full_input_coverage']=False
                if mutation=='missing-pin':pins.pop(next(p for p in pins if p.endswith('singular.bin')))
                if mutation=='source-ci':sm['source_ci']=dict(sm['source_ci'],status='in_progress')
                if mutation=='parent-ci':
                    m['source_ci']=dict(m['source_ci'],status='in_progress');r['source_ci']=m['source_ci']
                if mutation=='screen-input':sm['inputs'][0]['sha256']='0'*64
                if mutation=='prefix':data['transforms'][0][0][0]=.75
                args[2].write_text(json.dumps(sm));args[3].write_text(json.dumps(sr));sv['result']=identity(args[3]);args[4].write_text(json.dumps(sv))
                with patch.object(basis,'accepted',return_value=(m,r,pins)),patch.object(basis.base,'context',return_value=(None,None,None,data)),self.assertRaises(ValueError):
                    basis.parents(*args)


if __name__=='__main__':unittest.main()
