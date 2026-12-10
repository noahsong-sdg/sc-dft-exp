"""Frozen coarse-row reproduction checks; no conditioning or response certificate."""
import math


def rows_readback(text,registered):
    expected={(tr,arm,row) for tr in (1,2) for arm in (1,2) for row in range(1,5)}
    seen=set();results=[]
    if len(registered)!=4:raise ValueError('Exactly four registered controls required')
    for line in text.splitlines():
        parts=line.split()
        if len(parts)!=6:raise ValueError('Native field row schema')
        key=tuple(map(int,parts[:3]));values=list(map(float,parts[3:]))
        if key not in expected or key in seen or not all(map(math.isfinite,values)):
            raise ValueError('Incomplete, duplicate or invalid native field row')
        seen.add(key);ref=registered[key[2]-1]
        references=[ref['Z'],ref['unnormalized_map'],ref['normalized_map_ry']]
        bounds=[2e-13+2e-12*abs(v) for v in references]
        errors=[abs(a-b) for a,b in zip(values,references)]
        if any(e>b for e,b in zip(errors,bounds)):raise ValueError('Native field saved-row reproduction failed')
        if 1+values[0]<=0 or abs(values[2]+values[1]/(1+values[0]))>2e-18+2e-13*abs(values[2]):
            raise ValueError('Native field row normalization failed')
        results.append(dict(time_reversal=key[0]==2,interpolated=key[1]==2,
                            registered_row=key[2],values=values,absolute_errors=errors,bounds=bounds))
    if seen!=expected:raise ValueError('Complete four-row/both-arm/both-TR coverage required')
    return results


def expansion_readback(text):
    seen=set();results=[]
    for line in text.splitlines():
        parts=line.split()
        if len(parts)!=8:raise ValueError('Field expansion schema')
        key=tuple(map(int,parts[:2]));values=list(map(float,parts[2:]))
        if key not in {(1,1),(1,512),(2,1),(2,512)} or key in seen:
            raise ValueError('Duplicate or stale field expansion')
        if any(not math.isfinite(v) or v<0 for v in values):raise ValueError('Invalid expansion evidence')
        bounds=[2e-13+2e-12*x for x in values[3:]]
        if any(e>b for e,b in zip(values[:3],bounds)):raise ValueError('Floating interaction expansion differs')
        seen.add(key);results.append(dict(time_reversal=key[0]==2,cell=key[1],
                                         absolute_errors=values[:3],scales=values[3:],bounds=bounds))
    if len(seen)!=4:raise ValueError('Complete material expansion coverage required')
    return results
