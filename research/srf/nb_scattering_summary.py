"""Replay provisional field-turning-point estimates; not a global Bsh finder."""
import argparse
import hashlib
import json
from pathlib import Path

import numpy as np


def summarize(path):
    data = json.loads(path.read_text())
    if data['status'] != 'complete':
        raise ValueError(f'Incomplete experiment: {path}')
    cases = data['cases']
    if len(cases) != 2 or not all(c['background_qualified'] for c in cases):
        raise ValueError(f'Two qualified backgrounds required: {path}')
    left, right = cases
    x0, x1 = [c['surface_q'] for c in cases]
    y0, y1 = [c['field_tesla'] for c in cases]
    m0, m1 = [c['field_slope_tesla'] for c in cases]
    if not (x1 > x0 and m0 > 0 > m1 and
            left['uniform']['lowest_real'] > 0 > right['uniform']['lowest_real']):
        raise ValueError(f'Uniform crossing/field fold not bracketed: {path}')
    # Cubic Hermite interpolation uses actual endpoint fields AND exact tangents.
    # Its stationary point is an estimate, not a solved equilibrium or bound.
    dx = x1-x0
    polynomial = np.polynomial.Polynomial([
        y0, dx*m0, 3*(y1-y0)-dx*(2*m0+m1),
        2*(y0-y1)+dx*(m0+m1)])
    roots = [z.real for z in polynomial.deriv().roots()
             if abs(z.imag) < 1e-10 and 0 < z.real < 1
             and polynomial.deriv(2)(z.real) < 0]
    if len(roots) != 1:
        raise ValueError(f'Unique interpolated maximum required: {path}')
    t = roots[0]
    return dict(file=path.name, sha256=hashlib.sha256(path.read_bytes()).hexdigest(),
                ell_over_xi=data['settings']['ell_over_xi'],
                cells=data['settings']['cells'], depth=data['settings']['depth'],
                angles=[data['settings'][k] for k in ('polar', 'azimuths')],
                frequency_nodes=len(data['settings']['frequency_nodes']),
                q_bracket=[x0, x1], endpoint_fields_mt=[1000*y0, 1000*y1],
                endpoint_slopes_tesla=[m0, m1],
                interpolated_q=float(x0+dx*t),
                interpolated_field_mt=float(1000*polynomial(t)),
                interpolated_field_over_bc_temperature=float(
                    polynomial(t)/data['settings']['bc0_tesla']/data['bc_temperature_over_bc0']),
                lower_state_sampled_waves=[m['wave'] for m in left['modes']],
                lower_state_minimum_sampled_eigenvalue=min(
                    m['lowest_real'] for m in [left['uniform'], *left['modes']]),
                maximum_ward_defect=max((m['ward_defect'] for c in cases for m in c['modes']), default=0.),
                maximum_background_residual=max(c['history'][-1] for c in cases))


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('inputs', type=Path, nargs='+')
    parser.add_argument('--output', type=Path, required=True)
    parser.add_argument('--figure', type=Path)
    args = parser.parse_args()
    records = [summarize(p) for p in args.inputs]
    result = dict(scope='Sampled uniform-crossing candidates, cubic field-fold estimates; '
                  'not solved critical states, global-wave minima, accuracy bounds or material predictions.',
                  records=records)
    args.output.write_text(json.dumps(result, indent=2)+'\n')
    if args.figure:
        import matplotlib
        matplotlib.use('Agg')
        import matplotlib.pyplot as plt
        fig, ax = plt.subplots(figsize=(7, 4))
        for cells in sorted(set(r['cells'] for r in records)):
            group = [r for r in records if r['cells'] == cells]
            # xi0/ell=0 is the clean limit, no artificial infinite plotting point.
            group.sort(key=lambda r: 0 if r['ell_over_xi'] is None else 1/r['ell_over_xi'])
            ax.plot([0 if r['ell_over_xi'] is None else 1/r['ell_over_xi'] for r in group],
                    [r['interpolated_field_mt'] for r in group],
                    'o--' if cells == min(r['cells'] for r in records) else 'D',
                    label=f"{cells} cells; {group[0]['angles'][0]} polar angles")
        ax.set(xlabel=r'$\xi_0/\ell$ (0 = clean)', ylabel='Interpolated field fold (mT)',
               title=r'Nb-like model, $T/T_c=0.2$, intrinsic $\kappa_0=0.731$')
        ax.legend()
        ax.grid(alpha=.2)
        fig.text(.5, .01, 'Exploratory: sampled waves; connecting lines are guides, no uncertainty bars established.',
                 ha='center', fontsize=8)
        fig.tight_layout(rect=(0, .04, 1, 1))
        fig.savefig(args.figure, dpi=170)
        plt.close(fig)


if __name__ == '__main__':
    main()
