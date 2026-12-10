import io
import array
import json
import struct
from pathlib import Path
import tempfile
import unittest
from unittest.mock import patch
import prepare_temperature_occupation_v7 as owner


class OccupationPreparationBoundaryTests(unittest.TestCase):
    def test_bounded_copy_preserves_layout_and_rejects_truncation(self):
        source=io.BytesIO(b'QUtail');target=io.BytesIO()
        owner.copy_block(source,target,2);target.write(b'newQ')
        owner.copy_block(source,target,4)
        self.assertEqual(target.getvalue(),b'QUnewQtail')
        with self.assertRaises(ValueError):owner.copy_block(io.BytesIO(b'x'),io.BytesIO(),2)

    def test_reused_output_rejected_before_reading_any_parent(self):
        with tempfile.TemporaryDirectory() as folder,patch.object(owner,'accepted') as parent:
            with self.assertRaisesRegex(ValueError,'Fresh occupation'):owner.prepare('m','r',folder)
            parent.assert_not_called()

    def test_incomplete_action_old_temperature_or_unverified_basis_not_used(self):
        am=dict(candidate_manifest='cm',candidate_result='cr')
        ar=dict(temperature_kelvin=2,phase='full',full_native_action_computed=True,
                qualification_left_prefix_preserved=True,validation_nonrejection=dict(candidate_rejected=False),full_native_residual_verified=False)
        cm=dict(preparation_manifest='pm',preparation_result='pr',context_sha256='a'*64)
        cr=dict(temperature_kelvin=2,reduced_candidate_verified=True)
        prep=dict(new_rank=57,context_sha256='a'*64)
        for target,key,value in ((ar,'full_native_action_computed',False),(ar,'phase','partial'),
                                 (ar['validation_nonrejection'],'candidate_rejected',True),
                                 (ar,'validation_nonrejection',{}),
                                 (ar,'full_native_residual_verified',True),(ar,'temperature_kelvin',8.05),
                                 (prep,'new_rank',56)):
            original=target[key];target[key]=value
            with self.subTest(key=key),tempfile.TemporaryDirectory() as folder:
                output=Path(folder)/'new'
                with patch.object(owner,'accepted',side_effect=[(am,ar,{}),(cm,cr,{})]),patch.object(owner,'preparation',return_value=(prep,{},{})):
                    with self.assertRaisesRegex(ValueError,'Unqualified2K'):owner.prepare('m','r',output)
                self.assertFalse(output.exists())
            target[key]=original

    def test_new_basis_preserves_both_old_blocks_and_inserts_new_columns(self):
        with tempfile.TemporaryDirectory() as folder:
            root=Path(folder);basis=root/'old';basis.mkdir();zroot=root/'z';zroot.mkdir()
            candidate=root/'candidate';candidate.mkdir();geometry=root/'geometry'
            n=135880;rank=57;block=8*n*rank;beta=owner.expected_beta(2)
            (basis/'basis.meta').write_text(f'tc-basis-v1\n{n} {rank}\n{beta}\n'+ 'a'*64+'\n100 10 10 2 66867 67940\n')
            with (basis/'basis.bin').open('wb') as out:
                out.truncate(2*block);out.seek(0);out.write(struct.pack('=d',7.))
                out.seek(block);out.write(struct.pack('=d',11.))
            gap=array.array('d',[1e-4])*n;gap[66867:67940]=array.array('d',[0.])*(67940-66867)
            payload=array.array('d',[0.])*(2*rank);payload.extend(gap);payload.extend(gap)
            (candidate/'temperature-candidate.bin').write_bytes(payload.tobytes())
            (zroot/'full-z.bin').write_bytes((array.array('d',[2.])*n).tobytes())
            completed=root/'completed.json';completed.write_text(json.dumps(dict(cwd=str(zroot))))
            oracle=root/'oracle.json';oracle.write_text(json.dumps(dict(geometry_root=str(geometry),completed_manifest=str(completed))))
            files=[owner.identity(p) for p in (basis/'basis.meta',basis/'basis.bin',zroot/'full-z.bin',candidate/'temperature-candidate.bin')]
            pins={p['path']:p for p in files}
            am=dict(candidate_manifest='cm',candidate_result='cr',oracle_manifest=str(oracle),cwd=str(root),
                    context_sha256='c'*64,qe_root='/qe',files=files)
            ar=dict(temperature_kelvin=2,phase='full',full_native_action_computed=True,
                    qualification_left_prefix_preserved=True,validation_nonrejection=dict(candidate_rejected=False),full_native_residual_verified=False,residual={'infinity_ry':1e-5})
            prepmp=root/'prior-preparation.json';prepmp.write_text(json.dumps(dict(output_root=str(basis))))
            cm=dict(cwd=str(candidate),preparation_manifest=str(prepmp),preparation_result='prior-result',context_sha256='a'*64)
            cr=dict(temperature_kelvin=2,reduced_candidate_verified=True,dimensions=[66867,67940,67940,100,57,2])
            prep=dict(new_rank=57,context_sha256='a'*64,geometry_root=str(geometry))
            direction=array.array('d',[0.])*n;direction[0]=1.;action=array.array('d',[0.])*n;action[0]=2.
            output=root/'new'
            with patch.object(owner,'accepted',side_effect=[(am,ar,pins),(cm,cr,{})]), \
                 patch.object(owner,'preparation',return_value=(prep,{},{})), \
                 patch.object(owner,'native_arrays',return_value=([66867,67940,67940,100],{'xi':array.array('d',[0.])*n})), \
                 patch.object(owner,'checkpoint',return_value=array.array('d',[0.])*n), \
                 patch.object(owner,'stream_enrich',return_value=(direction,action,{})):
                report=owner.prepare(root/'am.json',root/'ar.json',output)
            self.assertEqual((output/'basis.bin').stat().st_size,16*n*58)
            with (output/'basis.bin').open('rb') as incoming:
                for offset,want in ((0,7.),(block,1.),(block+8*n,11.),(2*block+8*n,2.)):
                    incoming.seek(offset);self.assertEqual(struct.unpack('=d',incoming.read(8))[0],want)
            self.assertEqual((output/'basis.meta').read_text().splitlines()[1],f'{n} 58')
            self.assertFalse(report['new_candidate_solved']);self.assertTrue(report['full_action_parent_accepted'])


if __name__=='__main__':unittest.main()
