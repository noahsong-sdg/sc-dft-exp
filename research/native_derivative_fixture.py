"""Reproduce synthetic native/Python stencil agreement in a fresh directory.

Usage: python research/native_derivative_fixture.py PINNED_SOURCE FRESH_ROOT
Requires gfortran; source hash is checked by native_derivative_bridge.
This is a fixture, never a material response qualification.
"""
import array
from itertools import product
import json
import math
from pathlib import Path
import shutil
import subprocess
import sys

from native_derivative_bridge import source
from nested_band_derivatives import directional


def run(upstream, root):
    data = Path(upstream).read_bytes()
    sources = {order: source(data, order) for order in (2, 4)}
    root = Path(root).resolve()
    root.mkdir(exist_ok=False)
    points = list(product(range(8), repeat=3)); indices = list(range(512))
    q = (.31, -.7, .23)
    values = array.array('d', (1.3+b+.7*math.cos(2*math.pi*p[0]/8)
        -.3*math.sin(2*math.pi*(p[1]+p[2])/8)
        +.2*math.cos(2*math.pi*(p[0]-p[1]+p[2])/8) for p in points for b in range(2)))
    mesh = dict(grid=8,bands=2,fractional_coordinates=points,energies_ry=values)
    rows = []
    for order in (2, 4):
        d = root/str(order); d.mkdir()
        src = d/'bridge.f90'; src.write_text(sources[order])
        command = [shutil.which('gfortran'),'-O2','-ffp-contract=off','-fcheck=all',
                   '-ffree-line-length-none',str(src),'-o',str(d/'bridge.x')]
        (d/'build-command.json').write_text(json.dumps(command)+'\n')
        build = subprocess.run(command,cwd=d,capture_output=True,text=True,check=True)
        (d/'build.log').write_text(build.stdout+build.stderr)
        (d/'derivative-control.in').write_text('native-derivative-v1\n8 2\n.31 -.7 .23\n')
        (d/'derivative-energy.bin').write_bytes(values.tobytes())
        done = subprocess.run([str(d/'bridge.x')],cwd=d,capture_output=True,text=True,check=True)
        (d/'console.log').write_text(done.stdout+done.stderr)
        native = array.array('d'); native.frombytes((d/'derivative-native.bin').read_bytes())
        if len(native)!=3072 or done.stdout.count('NATIVE_DERIVATIVE_COMPLETE; no gap or response')!=1:
            raise ValueError('Incomplete native fixture')
        errors = [0.,0.,0.]
        for i,p in enumerate(points):
            for band in range(2):
                v,c = directional(mesh,indices,p,band,q,order); j=2*i+band
                for k,expected in enumerate((v,c,values[j]+c)):
                    errors[k]=max(errors[k],abs(expected-native[k*1024+j]))
        if max(errors)>1e-12:
            raise ValueError('Native stencil fixture differs')
        rows.append(dict(order=order,states=1024,max_errors_ry=errors,tolerance_ry=1e-12))
    result=dict(cases=rows,material_run=False,physical_response_verified=False)
    (root/'fixture-result.json').write_text(json.dumps(result,indent=2)+'\n')
    return result


if __name__=='__main__':
    print(json.dumps(run(*sys.argv[1:])))
