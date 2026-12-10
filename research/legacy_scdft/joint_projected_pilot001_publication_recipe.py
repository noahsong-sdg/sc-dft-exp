import json,math,sys
from fractions import Fraction as F
from pathlib import Path
R = Path(__file__).resolve().parent
P = Path(__file__).resolve().parents[2] if R.name == 'legacy_scdft' else Path(__file__).resolve().parents[1]
sys.path.insert(0, str(R))
from inverse_material_run import identity
from block_frobenius_enclosure import outward
r=json.loads((R/'joint_projected_pilot001_result.json').read_text());a=json.loads((R/'joint_projected_pilot001_terminal_accounting.json').read_text());m=r['measured'];root=P/'research/raw/joint-projected-pilot-001'
assert r['terminal_guard_pass'] and r['independent_persisted_recheck']
y=__import__('array').array('d');y.frombytes((root/'projected-columns.bin').read_bytes());assert len(y)==32768
width=max(F(hi)-F(lo) for lo,hi in zip(y[::2],y[1::2]));cov=m['covariance_intervals'];cw=max(F(hi)-F(lo) for row in cov for lo,hi in row)
tiles=[sum(row[k] for k in ('input_s','projection_s','reference_s','covariance_s')) for row in m['timing']]
recipe = Path(__file__).resolve()
v=dict(accepted_result=identity(R/'joint_projected_pilot001_result.json'),columns=512,rows=32,exact_controls=64,maximum_projected_entry_interval_width_upper=outward(width,True),maximum_covariance_entry_interval_width_upper=outward(cw,True),tile_wall_s=tiles,full_tile_count=528,linear_max_tile_forecast_s=max(tiles)*528,forecast_is_guarantee=False,selected_spectral_upper_exceeds_selected_trace_lower=m['projected_norms']['projected_spectral_square_upper']>m['projected_norms']['projected_frobenius_square_lower'],full_run_admitted=False,full_space_norm_certified=False,physical_response_verified=False,publication_recipe=identity(recipe))
(R/'joint_projected_pilot001_validation.json').write_text(json.dumps(v,indent=2)+'\n')
for kind,tmp in [('readback','readback'),('acceptance','accept')]:
 raw=root/('readback-recipe.py' if kind=='readback' else 'acceptance-recipe.py')
 (R/('joint_projected_pilot001_'+kind+'_execution.json')).write_text(json.dumps(dict(recipe=identity(raw),session=35445 if kind=='readback' else 37577,exit=0,outer_wall_s=72.27 if kind=='readback' else 74.98,peak_rss_bytes=96600064 if kind=='readback' else 93241344,log_name='/tmp/sc-dft-joint-projected-pilot001-'+tmp+'.log',additional_unguarded_cost=True),indent=2)+'\n')
text=f'''# Projected pilot001 — accepted arithmetic and resource result

Both input sides completed:512 saved columns,32 projected rows,64 independent exact entry controls. Guard PASS73.50856400001794s/180; individual peak107167744B (~102.20MiB), sampled group103841792B (~99.03MiB). Normal pressure gate passed. Zero new kernel calls. All owned processes exited; receipt charged publicly at341a242 before numerical acceptance.

First saved analysis session35445 exited0,72.27s outer/72.19348062528297s internal,96600064B peak. Separate persisted recheck session37577 exited0,74.98s outer/71.42302991682664s internal,93241344B peak; all512 records, selected covariance,64 exact controls and output identities agree. Standard accepted-parent check passed. These are additional unguarded costs. Staging71.92s/accounting0.16s are also additional; quiet waiting/model/publication remain additional, not zero.

Tile totals: {tiles!r}s. Engine5.89319770783186s, prepare0.617104500066489s. Actual3758-pin checks dominate the73.5s guard compared with selected arithmetic. Maximum saved Y interval width upper{v['maximum_projected_entry_interval_width_upper']!r}; covariance width upper{v['maximum_covariance_entry_interval_width_upper']!r}. Exact executed recipes are in JOINT_PROJECTED_PILOT_EXECUTION001.md; publication recipe and validation JSON accompany this result.

The conservative selected spectral-square upper0.42241791322743893 exceeds selected trace lower0.39683400695966653. Thus this spectral enclosure does not demonstrate even selected-subspace improvement. This does not prove the true spectrum is unfavorable: row-sum Gershgorin can be loose. The next useful slice is a rigorously tighter small saved-covariance spectral enclosure, tested independently before material adoption. The32-by32 covariance is small; no repeated kernels needed. Do not infer a complete norm by combining partial Y with complete Frobenius data.

A linear max-tile forecast for528 tiles is{v['linear_max_tile_forecast_s']!r}s before fixed costs and margin. It is a forecast from only two tiles, not a deadline guarantee or admission. Full pass needs measured-value justification, conservative whole-guard margin, qualified source/CI and a fresh public manifest/admission. No full pass, retry or cap increase is authorized by this pilot result.

New guarded38898.21034712298s/cap41000, remaining2101.7896528770216s. Historical11357.646588291973s separate; combined50255.85693541495s. Complete contraction bound, kernel construction, eta/root, physical current/functional, other temperatures/reference,1% uncertainty and rights-cleared public cold start remain open. Scientific campaign objective is not achieved.

Checks: exact driverc00737d publicCI46375400696 passed1037tests262.402s/moment; local1036full+final6focused,708Pythoncompile/moment/diff passed. No numerical source edits after qualification. Both actual saved analyses and standard accepted-parent validation passed. Final documentation diff check passed. No separately configured typecheck.
'''
(R/'JOINT_PROJECTED_PILOT_RESULT001.md').write_text(text)
s=P/'CAMPAIGN_STATE.md';t=s.read_text();start=t.index('Projected pilot001 guard PASS');end=t.index('\n## ',start) if '\n## ' in t[start:] else len(t);t=t[:start]+'''Projected pilot001 accepted after both saved analyses and standard parent check.
512 saved columns/32rows/64exact controls; guard73.508564s/~102.20MiB peak.
No owned job active. Partial spectral upper0.4224179132 exceeds trace lower
0.3968340070; current Gershgorin does not demonstrate improvement. Next qualify a
tighter small saved-covariance spectral enclosure before deciding full-pass value.
No full run admitted. See research/JOINT_PROJECTED_PILOT_RESULT001.md.
Complete norm, kernel construction, eta/root and physical goal remain open.
'''+t[end:];s.write_text(t)
with (P/'RESEARCH_LEDGER.md').open('a') as f:f.write('\n\n## Projected pilot001 accepted; spectral tightness remains the next gate\n\nBoth saved analyses terminal0:72.27s/~92.13MiB then74.98s/~88.92MiB;512records/64exact controls/covariance/identities agree, standard accepted-parent check passes. Guard73.508564s/~102.20MiB charged earlier; ledger38898.21034712298/cap41000 unchanged. Selected Gershgorin upper0.42241791322743893 >trace lower0.39683400695966653, so selected improvement not shown. Next qualify tighter small saved-covariance spectral enclosure; no full run admitted. Full scientific objective incomplete.\n')
print(json.dumps(v,indent=2))
