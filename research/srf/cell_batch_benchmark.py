"""Single-frequency resource pilot; not an end-to-end computation estimate."""
import hashlib
import json
import os
from pathlib import Path
import resource
import subprocess
import sys
import time
import numpy as np
from born_cell import frequency

ROOT = Path(__file__).parent


def main():
    if len(sys.argv) > 1:
        cells, batch = int(sys.argv[1]), int(sys.argv[2])
        start = time.monotonic()
        result = frequency(np.full(cells, .05489554915590976), np.zeros(cells),
                           np.full(cells, .125), 1.779291350558166, np.pi/2,
                           .2, 8, 16, None if batch == 0 else batch)
        print(json.dumps(dict(cells=cells, angular_batch=batch or None,
            seconds=time.monotonic()-start,
            peak_rss_bytes=resource.getrusage(resource.RUSAGE_SELF).ru_maxrss,
            born_residual=float(result['residual']), flux_jump=float(result['flux_jump']),
            response=result['response'].real.tolist())))
        return
    output = ROOT/'cell_batch_benchmark.json'
    if output.exists():
        raise FileExistsError(output)
    rows = []
    for cells, batch in [(64, 64), (64, 0), (128, 0)]:
        run = subprocess.run([sys.executable, str(Path(__file__)), str(cells), str(batch)],
            env=dict(os.environ, OPENBLAS_NUM_THREADS='1', OMP_NUM_THREADS='1', VECLIB_MAXIMUM_THREADS='1'),
            check=True, text=True, capture_output=True)
        rows.append(json.loads(run.stdout))
    difference = float(np.max(abs(np.array(rows[0]['response'])-np.array(rows[1]['response']))))
    if difference > 1e-10:
        raise RuntimeError('Batched representative response changed')
    for row in rows:
        del row['response']
    output.write_text(json.dumps(dict(scope=__doc__, protocol_python=Path(__file__).read_text(),
        source_sha256={p.name: hashlib.sha256(p.read_bytes()).hexdigest()
                       for p in [Path(__file__), ROOT/'born_cell.py']},
        status='complete', maximum_response_difference=difference, records=rows), indent=2)+'\n')


if __name__ == '__main__':
    main()
