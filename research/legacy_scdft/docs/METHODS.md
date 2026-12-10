> **Checkpoint 002 — 30 November:** nonlinear bare-Nb screening profiles converge; refined fixed-Qs field 1.37934 Bc(0) = 1.44161 Bc(T), consistent with the reference's plotted scale. No independently qualified instability threshold yet. Reuse audit found no ready-to-run Mac clean-substrate stability solver. Twelve solves: 124.454 s; conservatively charged 132 s; retained allowance now 91.0361753772 s. Details: research/srf/MEISSNER_002.md.

> **Executed 30 November:** [transport qualification 001](research/srf/TRANSPORT_QUALIFICATION_001.md) passes the tested independent controls. Five-run pilot: 64.512 s, 1.734 MiB maximum numerical-process RSS, zero swaps. Continue to nonlinear bare-Nb reproduction; no stability or coating result yet. Conservatively charged 70 s; retained allowance now 223.0361753772 s.

> **Direction updated 30 November 2026.** The active project is the low-temperature Nb3Sn–insulator–clean-Nb coupled magnetic-stability calculation. See [the canonical plan](research/SRF_RESEARCH_PLAN.md) and current campaign state. The earlier material below is historical evidence, not an instruction to resume the parked SCDFT campaign.

# Registered methods

## Scientific question

The primary question is how specified superconducting approximations change the
continuous conventional pairing-onset temperature, and what additional public
interaction information is required for an isotropic Migdal–Eliashberg model to
agree with SCTK.

The study separates three claim levels:

1. implementation and numerical validation;
2. agreement between specified models;
3. predictive accuracy against experiment.

Passing one level does not establish the next.

## Cohort

The frozen cohort is Nb, Al, Ta, SOC-Pb, beta-Sn, and V3Si, using their released
bulk structures and public inputs. V3Si is retained as a resource and structure
stress case rather than silently excluded if capacity fails.

## Nb interaction bridge

The Nb factorial keeps electron–phonon pairing and renormalization in every arm:

| Arm | Spin fluctuations | Electronic Coulomb Z | Pairing coefficients | Electronic Z coefficients |
|---|---|---|---|---|
| A | on | on | C+S | S-C |
| B | off | on | C | -C |
| C | on | off | C+S | S |
| D | off | off | C | omitted |

Each arm and temperature requires its own initialization, Z, and context.

## Scalar panel

For every material, the scalar diagnostic evaluates bare `mu` values 0.20,
0.30, and 0.40 at 7000 and 9000 meV cutoffs. The electronic scale is 10000 meV
and the electronic density of states is constant. These are sensitivity arms,
not fitted ab-initio Coulomb inputs.

## Acceptance rules

The observable is the continuous conventional pairing instability at Q=0,
defined by the largest eligible algebraic eigenvalue crossing one.

Accepted native endpoints require:

- full residual no greater than `1e-10`;
- consecutive eligible eigenvalue change no greater than `1e-8`;
- distance from one greater than `1e-8`;
- registered phase, sign, node, and higher-mode checks;
- a fresh complete native operator action;
- independent full-space reconstruction and uncached sums.

Failures and ambiguous channels are never classified as normal-state points.

For a paired comparison, define

`d = max(0.20 K, 0.10 * T_ref)`.

Each transition bracket and numerical-control endpoint shift must be no wider
than `min(0.10 K, d / 5)`.

## Resource boundary

Runs use bounded process groups, normal host-memory pressure, fixed free-disk
floors, supervised stages, immutable output namespaces, and explicit accounting.
Resource-held, censored, failed, and unrun cases are reported as such and never
converted into physical scores.

