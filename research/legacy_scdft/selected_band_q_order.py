"""Bind geometry columns to native numeric file IDs, never directory sort order."""
import re
from pathlib import Path


def numeric_geometry(text, headers):
    lines=text.splitlines()
    if len(lines)!=5 or lines[0]!='shifted-kernel-geometry-v1':
        raise ValueError('Registered geometry schema required')
    dimensions=lines[1].split()
    if dimensions!=['8','26','48','F']:
        raise ValueError('Registered geometry dimensions required')
    ids=[]
    for path in headers:
        match=re.fullmatch(r'pwscf\.elph([1-9][0-9]*)',Path(path).name)
        if not match:raise ValueError('Explicit native q file ID required')
        ids.append(int(match[1]))
    if sorted(ids)!=list(range(1,27)):
        raise ValueError('Unique complete native q IDs required')
    coordinates=lines[4].split()
    if len(coordinates)!=78:raise ValueError('Complete q columns required')
    columns={i:coordinates[3*j:3*j+3] for j,i in enumerate(ids)}
    return '\n'.join([*lines[:4],' '.join(x for i in range(1,27) for x in columns[i])])+'\n'
