"""Use native dense bands explicitly; XML supplies lattice and symmetry metadata."""
import array
from pathlib import Path
import xml.etree.ElementTree as ET

from nested_band_mesh import context as xml_context
from public_band_grid_analysis import read_dense
from stage_public_band_pilot import numbers


def context(xml_path, dense_path, grid):
    reference = xml_context(xml_path, grid)
    rows = read_dense(Path(dense_path).read_text(), grid)
    if len(rows) > grid**3:
        raise ValueError('Native irreducible count exceeds mesh')
    structure = ET.parse(xml_path).getroot().find('output/atomic_structure')
    alat = float(structure.get('alat'))
    cell = [numbers(structure.findtext('cell/a'+str(i))) for i in (1,2,3)]
    coordinates = [tuple(sum(row['k_tpiba'][j]*a[j]/alat for j in range(3)) for a in cell) for row in rows]
    energies = array.array('d',(v for row in rows for v in row['eigenvalues_ry']))
    return dict(grid=grid,bands=26,fractional_coordinates=coordinates,
                rotations=reference['rotations'],energies_ry=energies,xml_reference=reference,
                energy_source='native a2Fsave; Rydberg already',xml_band_rows_used=False)
