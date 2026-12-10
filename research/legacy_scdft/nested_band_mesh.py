"""Bounded nonmagnetic QE band-mesh mapping; no gap transfer or derivatives."""
import array
import math
from pathlib import Path
import xml.etree.ElementTree as ET

from stage_public_band_pilot import numbers


def determinant(a):
    return (a[0][0]*(a[1][1]*a[2][2]-a[1][2]*a[2][1])
            -a[0][1]*(a[1][0]*a[2][2]-a[1][2]*a[2][0])
            +a[0][2]*(a[1][0]*a[2][1]-a[1][1]*a[2][0]))


def context(path, grid):
    path = Path(path)
    if grid not in (32, 64) or path.stat().st_size > 32*1024**2:
        raise ValueError('Declared32/64 mesh and bounded XML required')
    root = ET.parse(path).getroot()
    bands = root.find('output/band_structure')
    if bands is None or any(bands.findtext(k) != 'false' for k in ('lsda', 'noncolin', 'spinorbit')):
        raise ValueError('Nonmagnetic scalar-band context required')
    if bands.findtext('nbnd') != '26':
        raise ValueError('Declared26 bands required')
    for mesh in root.iter('monkhorst_pack'):
        if [int(mesh.get(k, '-1')) for k in ('nk1','nk2','nk3','k1','k2','k3')] != [grid]*3+[0]*3:
            raise ValueError('Changed declared unshifted mesh')
    structure = root.find('output/atomic_structure')
    if structure is None or structure.get('nat') != '1':
        raise ValueError('One-atom geometry required')
    alat = float(structure.get('alat', 'nan'))
    if not math.isfinite(alat) or alat <= 0:
        raise ValueError('Positive finite lattice scale required')
    cell = [numbers(structure.findtext('cell/a'+str(i))) for i in (1,2,3)]
    if any(len(a) != 3 for a in cell) or abs(determinant(cell)) <= 1e-12*alat**3:
        raise ValueError('Nonsingular three-dimensional cell required')
    symmetries = root.find('output/symmetries')
    if symmetries is None or symmetries.findtext('colin_mag') != '-1':
        raise ValueError('Nonmagnetic native symmetry context required')
    rotations = []
    for node in symmetries.findall('symmetry/rotation'):
        flat = numbers(node.text)
        if len(flat) != 9 or any(v != round(v) for v in flat):
            raise ValueError('Integer3x3 crystal rotations required')
        # XML and the native response export flatten the Fortran matrix by column.
        rotations.append(tuple(tuple(int(flat[i+3*j]) for j in range(3)) for i in range(3)))
    if not 1 <= len(rotations) <= 48 or int(symmetries.findtext('nsym', '0')) != len(rotations):
        raise ValueError('Changed native symmetry count')
    inversion = ((-1,0,0),(0,-1,0),(0,0,-1))
    if inversion not in rotations:
        raise ValueError('Explicit inversion required; no inferred time reversal')
    coordinates = []; energies = array.array('d')
    for state in bands.findall('ks_energies'):
        k = numbers(state.findtext('k_point')); values = numbers(state.findtext('eigenvalues'))
        if len(k) != 3 or len(values) != 26:
            raise ValueError('Changed native band payload')
        coordinates.append(tuple(math.fsum(k[j]*a[j]/alat for j in range(3)) for a in cell))
        energies.extend(2*v for v in values)  # XML Hartree -> native Rydberg.
    if not 1 <= len(coordinates) <= grid**3 or not all(map(math.isfinite, energies)):
        raise ValueError('Invalid irreducible count or converted energies')
    return dict(grid=grid, bands=26, fractional_coordinates=coordinates,
                rotations=rotations, energies_ry=energies)


def mapping(coordinates, rotations, grid):
    if (not isinstance(grid, int) or not 2 <= grid <= 64 or not 1 <= len(coordinates) <= grid**3
            or not 1 <= len(rotations) <= 48):
        raise ValueError('Bounded uniform-mesh context required')
    for s in rotations:
        if (len(s) != 3 or any(len(row) != 3 for row in s)
                or any(not isinstance(v, int) for row in s for v in row) or abs(determinant(s)) != 1):
            raise ValueError('Unimodular integer crystal rotation required')
    result = array.array('i', [-1])*grid**3
    seen = set()
    for source, k in enumerate(coordinates):
        if len(k) != 3 or not all(math.isfinite(x) and abs(x) <= 2 for x in k):
            raise ValueError('Finite bounded crystal coordinates required')
        for s in rotations:
            scaled = [math.fsum(s[i][j]*k[j] for j in range(3))*grid for i in range(3)]
            index = [round(x) for x in scaled]
            if any(abs(x-i) > 1e-8 for x,i in zip(scaled,index)):
                raise ValueError('Off-mesh reciprocal coordinate')
            a,b,c = (i % grid for i in index)
            target = c+grid*b+grid*grid*a
            if result[target] not in (-1, source):
                raise ValueError('Overlapping irreducible symmetry orbits')
            result[target] = source
            seen.add(source)
    if any(x < 0 for x in result) or len(seen) != len(coordinates):
        raise ValueError('Incomplete forward or reverse mesh coverage')
    return result


def energy(mesh, index_map, point, band):
    """Retrieve a periodic energy without allocating a dense26-band array."""
    grid = mesh['grid']; bands = mesh['bands']
    if len(index_map) != grid**3 or len(point) != 3 or not 0 <= band < bands:
        raise ValueError('Changed mesh/point/band shape')
    if any(not isinstance(i, int) for i in point):
        raise ValueError('Integer periodic point required')
    a,b,c = (i % grid for i in point)
    source = index_map[c+grid*b+grid*grid*a]
    if not 0 <= source < len(mesh['fractional_coordinates']):
        raise ValueError('Incomplete mesh index')
    return mesh['energies_ry'][source*bands+band]


def bridge_inputs(root, mesh):
    """Write exact little-endian native bridge inputs into an existing fresh root."""
    import sys
    root = Path(root)
    if sys.byteorder != 'little' or array.array('i').itemsize != 4:
        raise ValueError('Little-endian binary32/64 bridge required')
    outputs = ('mesh-control.in','mesh-coordinates.bin','mesh-rotations.bin')
    if any((root/name).exists() for name in outputs):
        raise ValueError('Fresh native bridge inputs required')
    coordinates = array.array('d',(v for k in mesh['fractional_coordinates'] for v in k))
    rotations = array.array('i',(s[i][j] for s in mesh['rotations'] for j in range(3) for i in range(3)))
    (root/outputs[0]).write_text(f'nested-band-mesh-v1\n{mesh["grid"]} {len(mesh["fractional_coordinates"])} {len(mesh["rotations"])}\n')
    (root/outputs[1]).write_bytes(coordinates.tobytes())
    (root/outputs[2]).write_bytes(rotations.tobytes())
