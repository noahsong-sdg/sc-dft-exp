# First transport qualification — 30 November 2026

**Decision: continue to bare-Nb nonlinear reproduction, without a thickness sweep.** The clean nonlocal transport component is inexpensive and agrees with independent calculations. Full stability feasibility is still unmeasured.

## What was executed

New isolated path: periodic real gap fixed at Delta/Delta0=1 and Q(x)=a cos(x/xi0); exact piecewise-constant Riccati propagation in both trajectory directions; spherical Fermi-surface and Matsubara averages; Fourier projection of the current. Compare with an independently derived linearized Fourier-space kernel, analytically integrated over azimuth and separately evaluated with an angular integral. No old SCDFT solver or input is needed. The old zero-field frozen-gap response path cannot supply the spatial finite-field stability operator required by this question.

At T/Tc=0.2, q*xi0=1, use the paper's energy/length conventions and j/Q=-(pi/sqrt(6))*K. With s=sqrt(Omega_n^2+1), the reference is K=2*pi*t*sum <3*v_y^2/[s*(s^2+(pi*q*v_x/2)^2)]>. The local zero-temperature limit is K=1. The independent zero-temperature frequency integral is asinh(a)/(a*sqrt(1+a^2)), a=pi*q*mu/2; this is the clean BCS kernel, without replacing it by a phenomenological Pippard approximation.

## Results

| depth cells | mu / phi nodes | frequencies | transport K | same-quadrature linear K | relative difference |
|---|---|---|---|---|---|
| 64 | 16 / 16 | 64 | 0.8059027637 | 0.8062581190 | 0.044075% |
| 128 | 16 / 16 | 64 | 0.8061743909 | 0.8062581190 | 0.010385% |
| 256 | 16 / 16 | 64 | 0.8062376614 | 0.8062581190 | 0.002537% |
| 256 | 32 / 32 | 128 | 0.8062635106 | 0.8062841074 | 0.002555% |
| 256 | 32 / 32 | 128 | 0.8062635108 | 0.8062841074 | 0.002555% |

First four rows use a=1e-4; last row halves a. At fixed angular/frequency grid, doubling depth resolution reduces the transport discrepancy by about four, consistent with second-order cell approximation. This is observed convergence, not a certified error bound. The independent high-resolution angular/frequency result is K=0.8062927520. The finest spatial result differs by about 0.00363% from that reference; the smaller same-quadrature difference isolates transport discretization. Joint angular/frequency refinement does not separately bound those two effects.

The independent local kernel at T/Tc=0.2 is 0.9988544189; the chosen q=1 reduces the ideal weak-field current response by approximately 19.3%. This is a known nonlocal effect and a convention check, not a discovery, stability threshold, or predicted coating benefit. Delta is fixed to its zero-temperature value here, rather than solved self-consistently at this temperature.

One initial unit check failed: at T/Tc=0.02 the finite 8192-frequency sum differed from the analytic zero-temperature integral by 1.468e-6. The omitted leading tail scales as N^-2; explicitly cancelling it using the 4096/8192 pair agrees to nine decimal places. The raw pilot values remain unchanged and finite-cutoff. No tolerance was relaxed to hide the discrepancy.

## Cost and reproduction

Mac M5, 32 GiB. Five-run wall time including compilation: 64.512069209 s. Individual numerical runs: 1.27, 2.09, 4.38, 31.24 and 24.86 s. Maximum numerical-process RSS: 1,818,624 bytes (1.734 MiB); zero swaps in each time receipt. Parent Python was observed at approximately 12.4 MiB RSS, not continuously peak-measured. No claim of a measured process-group peak follows. Streaming arrays contain only one depth trajectory. No packages were installed or unrelated workloads controlled. Source and receipts are small; no large inputs are needed. Temporary compiler products are removed by the runner.

On macOS, with Python 3 and gfortran installed:

```
python3 research/srf/run_transport_pilot.py
python3 -m unittest research/test_srf_transport.py -v
```

The runner's resource receipt uses macOS `/usr/bin/time -l`. The standalone Fortran and focused tests do not depend on that option. A full runner repetition costs about a minute; use the smaller test during iteration.

Conservatively charge 70 s for this pilot and focused native qualification against the retained native allowance. Remaining allowance: 223.0361753772 s; no reset. The earlier fixed-profile microbenchmark cost predates this pivot and is not silently reclassified as a stability calculation.

## Next decisive computation and limits

Implement zero-field and finite-field bare-Nb self-consistent gap/Maxwell profiles using this transport kernel, specular half-space trajectories and the published units. First compare a coarse small-field profile with a refined one; stop before spending the remaining allowance if a representative residual evaluation/solve cannot fit. A subsequent full coupled finite-k stability operator must reproduce the published bare-Nb threshold before adding the coating. Periodic warm-up and an assumed bulk gap here do not qualify half-space surface boundaries, nonlinear self-consistency, normal-state limits or instability modes. Full solver time and completion date cannot yet be credibly estimated.

Primary reproduction target: [Kubo 2026](https://arxiv.org/html/2606.10420v3). Coupled-stack novelty and competing methods are in [the research plan](../SRF_RESEARCH_PLAN.md).
