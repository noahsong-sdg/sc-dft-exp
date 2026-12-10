from pathlib import Path
import tempfile
import unittest

from native_dense_band_mesh import context
import test_nested_band_mesh as fixture


class NativeDenseContextTests(unittest.TestCase):
    def dense(self,grid=32):
        return ('26 2\n'+' '.join(str(100+i/8) for i in range(52))+'\n'
                +'0 0 0 .0625 .125 -.03125\n1 1\n'+f'{grid} {grid} {grid}\n')

    def test_released_xml_band_set_is_not_substituted_for_native_dense_data(self):
        with tempfile.TemporaryDirectory() as folder:
            root=Path(folder);xml=root/'bands.xml';dense=root/'bands.a2Fsave'
            xml.write_text(fixture.NestedBandMeshTests().xml());dense.write_text(self.dense())
            m=context(xml,dense,32)
            self.assertEqual(len(m['xml_reference']['fractional_coordinates']),1)
            self.assertEqual(len(m['fractional_coordinates']),2)
            self.assertEqual(m['fractional_coordinates'],[(0.,0.,0.),(.1875,.09375,.03125)])
            self.assertEqual(m['energies_ry'][0],100.)
            self.assertEqual(m['energies_ry'][-1],106.375)
            self.assertFalse(m['xml_band_rows_used'])
            self.assertNotEqual(m['xml_reference']['energies_ry'][0],m['energies_ry'][0])

    def test_stale_mesh_and_nonfinite_native_payload_rejected(self):
        with tempfile.TemporaryDirectory() as folder:
            root=Path(folder);xml=root/'bands.xml';dense=root/'bands.a2Fsave'
            xml.write_text(fixture.NestedBandMeshTests().xml())
            for text in (self.dense(64),self.dense().replace('100.0','nan',1)):
                dense.write_text(text)
                with self.assertRaises(ValueError):context(xml,dense,32)


if __name__=='__main__':unittest.main()
