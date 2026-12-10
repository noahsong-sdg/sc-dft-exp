"""Inject a mandatory velocity-only input into pinned unshifted geometry.

Both direct calc_d_xi_q and compute_dosk use the same replacement. Coarse
energies, curvature and all quadrature construction remain unchanged.
"""
from current_moment_geometry import extract


def generate(data):
    text = extract(data, unshifted=True, fourth_order=True)
    start = text.index('SUBROUTINE calc_d_xi_q()')
    end = text.index('END SUBROUTINE calc_d_xi_q', start)
    routine = text[start:end]
    anchor = '  USE kinds, ONLY : dp\n'
    finish = '  DEALLOCATE(et0)'
    if routine.count(anchor)!=1 or routine.count(finish)!=1:
        raise ValueError('Changed native velocity insertion boundary')
    changed = routine.replace(anchor,anchor+'  USE nested_velocity_input, ONLY : apply_nested_velocity\n')
    changed = changed.replace(finish,'  IF(nk1/=nk2.or.nk1/=nk3.or.nks/=nk1**3) ERROR STOP \"Nested velocity needs cubic grid\"\n'
                              +'  CALL apply_nested_velocity(nk1,nbnd,q_fflo,d_et)\n'+finish)
    return text[:start]+changed+text[end:]
