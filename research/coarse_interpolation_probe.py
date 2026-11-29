"""Generate pinned native interpolation and compare exact coarse coefficients."""
import hashlib
import re

from shifted_kernel_geometry import SHA256, STORAGE

TETRA_SHA256='3268aa8bd3a182b4cede3cf345845557e1f9e0c71fe2372cfb0a73246398946b'
HEADER='coarse-interpolation-coefficients-v1; exact normalized integer coefficients'


def routine(text,name):
    found=re.findall(r'(?ims)^SUBROUTINE '+name+r'\(.*?^END SUBROUTINE '+name+r'\s*$',text)
    if len(found)!=1:raise ValueError('Unique native routine required: '+name)
    return found[0]


def source(rotation,tetra,driver):
    if hashlib.sha256(rotation).hexdigest()!=SHA256 or hashlib.sha256(tetra).hexdigest()!=TETRA_SHA256:
        raise ValueError('Pinned interpolation sources differ')
    r=rotation.decode();t=tetra.decode()
    notice=r.split('MODULE sctk_rotate_kernel')[0]
    return (notice+STORAGE+'module io_global\n integer,parameter :: stdout=6\nend module\n'
            +'module sctk_tetra\ncontains\n'+routine(t,'interpol_indx')+'\nend module\n'
            +'module native_interpolation\ncontains\n'
            +'\n'.join(routine(r,n) for n in ('k_kplusq_sym','k_kplusq_sym_f','interpol_g_v'))
            +'\nend module\n'+driver)


def read_result(path):
    lines=path.read_text().splitlines()
    if len(lines)!=513 or lines[0]!=HEADER:raise ValueError('Complete512-node coefficient control required')
    rows=[list(map(int,line.split())) for line in lines[1:]]
    if any(len(x)!=9 or x[0]!=i or min(x[1:3])<=0 or x[3]!=0 or min(x[4:])<=0
           or x[4]>x[5] or x[6]>x[7] or x[1]<512 or x[2]<512 for i,x in enumerate(rows,1)):
        raise ValueError('Coarse normalized coefficient reproduction failed')
    return dict(nodes=512,partners_per_node=512,coefficient_slots_per_pair=512*26,
                coefficient_cross_product_max_error=max(x[3] for x in rows),
                direct_assignments=sum(x[1] for x in rows),interpolated_nonzero_assignments=sum(x[2] for x in rows),
                direct_normalizer_min=min(x[4] for x in rows),direct_normalizer_max=max(x[5] for x in rows),
                interpolation_normalizer_min=min(x[6] for x in rows),interpolation_normalizer_max=max(x[7] for x in rows),
                coefficients_normalized_exact=True,interaction_payload_loaded=False)
