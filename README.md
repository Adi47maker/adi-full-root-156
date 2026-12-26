# ADI FULL ROOT 156

FULL ROOT 0101/1010 — balanced two-branch states measured on real IBM Quantum hardware.
Python + Qiskit | ibm_kingston / ibm_fez (Heron r2, 156 qubits) | seed 418 | qp = 1

## Method

- Tree grown on real heavy-hex coupling edges only, CX on real edges, zero SWAP
- Center chosen by calibration measurement, not hardcoded
- Branches 0101... and 1010... with exactly half ones, balance checked A against B
- XY4 dynamical decoupling, gate and measurement twirling, transpiler optimization level 3
- Every run recorded: Job ID, raw counts JSON, CSV summary, SHA-256 checksums, backup
- Token is never in code; it is entered locally only

## Measured, not claimed

Full curve, ibm_kingston, pen=0.020 tree, shots 4096, Job `dcn5jn9kg2os73eqbqjg`:

| N | Branch population |
|---|-------------------|
| 8 | 84.4971% |
| 16 | 66.7969% |
| 24 | 47.6562% |
| 32 | 36.0352% |
| 48 | 19.6777% |
| 64 | 10.5469% |
| 80 | 4.0771% |
| 96 | 1.6846% |
| 112 | 0.3906% |
| 128 | 0.3906% |
| 156 | 0.0000% |

Tree shape law, proved by interleaved repeats at N=64:
at large N a shallow tree beats node quality. Penalty sweep
0.000 / 0.002 / 0.010 / 0.020 / 0.040 found the optimum at pen=0.020.
N64 rose from 7.7050% to 10.2824% by tree shape alone, same chip, same center.
Jobs `dcn5ckhkg2os73eqbi10`, `dcn5fk4s3rfc73bg81r0`.

Tail witness, Z+X basis, shots 20000, Job `dcn516sf4m3s73ck7m9g`,
fidelity witness F = (population + parity) / 2:

| N | Population | Parity | F |
|---|------------|--------|---|
| 64 | 10.8700% | 0.091200 | 0.099950 |
| 96 | 2.1250% | 0.012700 | 0.016975 |
| 112 | 0.5900% | 0.005000 | 0.005450 |
| 128 | 0.2450% (49/20000) | -0.006600 | -0.002075 |
| 156 | 0.0000% (0/20000) | -0.004500 | -0.002250 |

- ibm_kingston stronger than ibm_fez at every measured N, same method
- Branch balance holds across the curve: A and B counts stay close
- Repeatability spread under 1.8% at measured points
- Run costs measured in resource units: curve 0.24 RU,
  penalty test 0.37 RU, tail at 20000 shots 0.93 RU

## Honest limits

- Fidelity witness F is below 0.5 at all measured N.
  Multipartite entanglement is NOT claimed as proven.
- N156 branch population is 0 of 20000 with the current method and hardware.
- N128 population lives, but X-basis parity is within noise.
- Results are calibration-dependent; center and tree are re-chosen per run.

## Record

- Author: Adi Karić 418, Sarajevo, Bosnia and Herzegovina
- 137+ workloads on IBM Quantum Open plan, all completed
- ROOT = 10^12, response 418 (110100010), qp = 1

Observe, measure, calculate, fix, verify. qp = 1
## ibm_fez BFS scaling, measured 2026-12-26

BFS tree, SWAP 0, DD XY4 + twirling, 20000 shots.

| Qubits | Best pen | Population | Mean Hamming | Edge correlation |
| --- | --- | --- | --- | --- |
| 64 | 0.020 | 4.8200% | - | - |
| 112 | 0.025 | 0.1700% | 21.72 | 91.9% |
| 128 | 0.030 | 0.0750% | 26.92 | 91.46% |
| 144 | 0.025 | 0.0300% | 32.47 | 90.06% |
| 156 | 0.025 | 0.0000% | 39.80 | - |

Exact-target boundary between 144 and 156 qubits.
Job 144: dcnpbe4f4m3s73cl05rg
SHA-256: 43e2ab33169cfea695a740c35e49a687613650f47f0d254449bfed814add89e8

qp = 1 
## Depth law, measured locally 2026-12-26

Local analysis of existing counts, zero quota spent:
qubit error grows about 1.1 percent per branch from the tree center.
112 qubits: 6.88% at depth 0, 24.12% at depth 14.
144 qubits: 9.16% at depth 0, 28.83% at depth 18.
156 qubits: 11.26% at depth 0, 36.91% at depth 19.
Dead qubits are the exception: qubit 72 shows 50.03% at depth 2.

Next script full_root_bfs_penalty_v2.py prices every branch:
cost = depth x 1.1 + weak qubit penalty + weak edge penalty
     + calibration error in percent.
Prepared test: 144 qubits, pen 0.025, 20000 shots,
against previous Hamming mean 32.47. Waiting for new quota.
qp = 1
## V2 V3 V4 measured same day 2026-12-26

144 qubits, pen 0.025, 20000 shots, center 58.
V2 strong penalties: depth 22, population 0.0100%, hamming 35.41.
V3 vaga center 0, penalties half: depth 19, population 0.0050%, hamming 35.91.
V4 control, penalties zero: depth 19, population 0.0150%, hamming 35.42.
Conclusion: penalties are not the cause. ibm_fez calibration
is heavier today than at hamming 32.47. BFS side is unchanged,
Fez side moved. Next: measure Fez side from new counts, BFS vs Fez.
qp = 1

[Conclusion v18 - center 78 mean 39.71 qp = 1](CONCLUSION_V18.md)
[Conclusion v21 - center 78 mean 36.97 qp = 1](CONCLUSION_V21.md)
[Conclusion v21 - center 78 mean 36.97 qp = 1](CONCLUSION_V21.md)
