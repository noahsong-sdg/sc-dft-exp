"""Complete-angular fixed-energy reconstruction comparison, not a response bound."""
from itertools import product
import math

from anisotropic_moment_analysis import coefficients


def stencil(point,side):
    if type(point) is not int or not 0<=point<32**3 or side not in (0,1):
        raise ValueError('Original32 node and native response side required')
    xyz=[point//1024,point//32%32,point%32]
    x=[v/4-side*.5 for v in xyz];base=[math.floor(v) for v in x]
    fractions=[a-b for a,b in zip(x,base)];result=[]
    for bits in product((0,1),repeat=3):
        v=[(b+bit)%8 for b,bit in zip(base,bits)]
        weight=math.prod(f if bit else 1-f for f,bit in zip(fractions,bits))
        result.append((v[2]+8*v[1]+64*v[0],weight))
    return result


def contract(weights,gaps,xi,beta):
    if (len(weights)!=32768 or len(gaps)!=2 or any(len(g)!=512 for g in gaps)
            or not all(math.isfinite(x) for x in weights)
            or not all(math.isfinite(x) for g in gaps for x in g)):
        raise ValueError('Complete finite signed fine weights and nodal gap fields required')
    result=[]
    for side in (0,1):
        node_coefficients=[coefficients(xi,d,beta)[0] for d in gaps[side]]
        linear=[];nonlinear=[]
        for point,weight in enumerate(weights):
            if weight==0:continue
            nodes=stencil(point,side)
            d=math.fsum(w*gaps[side][cell] for cell,w in nodes)
            c=math.fsum(w*node_coefficients[cell] for cell,w in nodes)
            linear.append(weight*c)
            nonlinear.append(weight*coefficients(xi,d,beta)[0])
        result.append(dict(coefficient_interpolation=math.fsum(linear),
                           gap_interpolation=math.fsum(nonlinear),
                           coefficient_absolute_sum=math.fsum(map(abs,linear)),
                           gap_absolute_sum=math.fsum(map(abs,nonlinear)),
                           nonzero_weight_points=len(linear)))
    return result


def compare_reference(got,reference,absolute_sum):
    bound=128*math.ulp(1.)*absolute_sum
    error=abs(got-reference)
    if not all(map(math.isfinite,(got,reference,absolute_sum))) or absolute_sum<0 or error>bound:
        raise ValueError('Saved angular slice reproduction failed')
    return dict(error=error,bound=bound)
