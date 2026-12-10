import array
import shutil
import subprocess
from itertools import product
import tempfile
from pathlib import Path
import unittest

from nested_band_mesh import context, mapping, energy, bridge_inputs

I=((1,0,0),(0,1,0),(0,0,1)); N=tuple(tuple(-v for v in row) for row in I)


class NestedBandMeshTests(unittest.TestCase):
    def test_inversion_orbits_periodicity_layout_and_all_bands(self):
        n=4; points=list(product(range(n),repeat=3)); reps=[]; used=set()
        for p in points:
            if p in used:continue
            reps.append(p);used.update((p,tuple(-v%n for v in p)))
        coordinates=[tuple(v/n for v in p) for p in reps]
        indices=mapping(coordinates,[I,N],n)
        mesh=dict(grid=n,bands=26,fractional_coordinates=coordinates,
                  energies_ry=array.array('d',(1000*j+b for j in range(len(reps)) for b in range(26))))
        for p in points:
            candidates=[j for j,q in enumerate(reps) if p==q or p==tuple(-v%n for v in q)]
            self.assertEqual(len(candidates),1)
            for b in (0,5,6,25):
                expected=1000*candidates[0]+b
                self.assertEqual(energy(mesh,indices,p,b),expected)
                self.assertEqual(energy(mesh,indices,tuple(v+3*n for v in p),b),expected)
        self.assertEqual(indices[1],indices[3])
        self.assertNotEqual(indices[1],indices[n])

    def test_off_mesh_missing_overlap_and_invalid_rotation_rejected(self):
        full=[tuple(v/2 for v in p) for p in product(range(2),repeat=3)]
        for points,rotations,phrase in ((full[:-1],[I],'coverage'),(full+[full[0]],[I],'context'),
            (full[:-1]+[full[0]],[I],'Overlapping'),([(0.01,0,0)]+full[1:],[I],'Off-mesh'),
            (full,[((2,0,0),(0,1,0),(0,0,1))],'Unimodular')):
            with self.subTest(phrase=phrase),self.assertRaisesRegex(ValueError,phrase):mapping(points,rotations,2)
        for grid in (0,65):
            with self.assertRaises(ValueError):mapping(full,[I],grid)

    def xml(self):
        # Nonorthogonal primitive cell, explicitly column-major cyclic rotation.
        cell=((1.,1.,0.),(0.,1.,1.),(1.,0.,1.)); cyclic='0 0 1 1 0 0 0 1 0'
        bands=' '.join(str(i/4) for i in range(26))
        return f'''<qes><output><atomic_structure nat="1" alat="2"><cell>
<a1>2 2 0</a1><a2>0 2 2</a2><a3>2 0 2</a3></cell></atomic_structure>
<symmetries><nsym>3</nsym><colin_mag>-1</colin_mag>
<symmetry><rotation>1 0 0 0 1 0 0 0 1</rotation></symmetry>
<symmetry><rotation>-1 0 0 0 -1 0 0 0 -1</rotation></symmetry>
<symmetry><rotation>{cyclic}</rotation></symmetry></symmetries>
<band_structure><nbnd>26</nbnd><lsda>false</lsda><noncolin>false</noncolin><spinorbit>false</spinorbit>
<ks_energies><k_point>.0625 .125 -.03125</k_point><eigenvalues>{bands}</eigenvalues></ks_energies>
</band_structure></output></qes>'''

    def test_xml_units_nonorthogonal_cell_and_matrix_storage(self):
        with tempfile.TemporaryDirectory() as folder:
            p=Path(folder)/'bands.xml';p.write_text(self.xml());m=context(p,32)
            self.assertEqual(m['fractional_coordinates'],[(.1875,.09375,.03125)])
            self.assertEqual(m['rotations'][2],((0,1,0),(0,0,1),(1,0,0)))
            self.assertEqual(list(m['energies_ry']),[i/2 for i in range(26)])
            for before,after in (('<spinorbit>false','<spinorbit>true'),('<nbnd>26','<nbnd>25'),
                ('<nsym>3','<nsym>4'),('alat="2"','alat="0"'),('0 0 1 1 0 0 0 1 0','0 0 .5 1 0 0 0 1 0')):
                p.write_text(self.xml().replace(before,after))
                with self.subTest(before=before),self.assertRaises(ValueError):context(p,32)
            p.write_text(self.xml().replace('</qes>','<monkhorst_pack nk1="64" nk2="64" nk3="64" k1="0" k2="0" k3="0"/></qes>'))
            with self.assertRaisesRegex(ValueError,'mesh'):context(p,32)

    def test_stale_energy_map_and_band_rejected(self):
        mesh=dict(grid=2,bands=1,fractional_coordinates=[(0,0,0)],energies_ry=array.array('d',[2.]))
        for indices,point,band in (([-1]*8,(0,0,0),0),([0]*7,(0,0,0),0),([0]*8,(0,0,0),1),([0]*8,(0.,0,0),0)):
            with self.assertRaises(ValueError):energy(mesh,indices,point,band)

    def test_compiled_bridge_matches_all_python_indices_and_rejects_stale_input(self):
        compiler=shutil.which('gfortran');self.assertIsNotNone(compiler)
        research=Path(__file__).resolve().parent
        with tempfile.TemporaryDirectory() as folder:
            root=Path(folder);exe=root/'bridge.x'
            subprocess.run([compiler,'-O2','-ffp-contract=off','-fcheck=all','-ffree-line-length-none',
                str(research/'mesh_equivalence.f90'),str(research/'nested_band_mesh_bridge.f90'),
                '-o',str(exe)],cwd=root,check=True,capture_output=True)
            n=4;points=list(product(range(n),repeat=3));reps=[];used=set()
            for point in points:
                if point not in used:
                    reps.append(tuple(v/n for v in point));used.update((point,tuple(-v%n for v in point)))
            mesh=dict(grid=n,fractional_coordinates=reps,rotations=[I,N])
            bridge_inputs(root,mesh)
            with self.assertRaisesRegex(ValueError,'Fresh'):bridge_inputs(root,mesh)
            done=subprocess.run([str(exe)],cwd=root,check=True,capture_output=True,text=True)
            self.assertIn('NESTED_MESH_MAP_COMPLETE',done.stdout)
            native=array.array('i');native.frombytes((root/'native-mesh-map.bin').read_bytes())
            self.assertEqual(list(native),[v+1 for v in mapping(reps,[I,N],n)])
            (root/'native-mesh-map.bin').unlink()
            coordinate=root/'mesh-coordinates.bin';original=coordinate.read_bytes()
            coordinate.write_bytes(original+b'bad')
            failed=subprocess.run([str(exe)],cwd=root,capture_output=True,text=True)
            self.assertNotEqual(failed.returncode,0);self.assertIn('payload size',failed.stderr)
            self.assertFalse((root/'native-mesh-map.bin').exists())
            coordinate.write_bytes(original)
            with (root/'mesh-control.in').open('a') as stream:stream.write('stale\n')
            failed=subprocess.run([str(exe)],cwd=root,capture_output=True,text=True)
            self.assertNotEqual(failed.returncode,0);self.assertIn('Trailing mesh control',failed.stderr)
            self.assertFalse((root/'native-mesh-map.bin').exists())


if __name__=='__main__':unittest.main()
