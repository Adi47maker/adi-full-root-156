# FULL ROOT QVANTUM 0101/1010 - 156 QUBITS

Author: Adi Karić 418 | GitHub: Adi47maker
qp = 1 | 110100010 = 418 | 78 = 78

Progressive Multi-Vector Perturbation and Scale Balance Test
on IBM Quantum ibm_fez (Heron r2), 156 qubits, 20000 shots.

## Results

| Test | Tree | Depth | Hamming mean | Job |
|---|---|---|---|---|
| scale v1 | BFS | 21 | 40.50 | dcnvaoe3bgfs73dvdsc0 |
| scale v2 | HYBRID start branches | 22 | 37.85 | dcnvda4s3rfc73bh7nb0 |
| scale v3 | HYBRID all center neighbors | 28 | 41.97 | dcnvh7m3bgfs73dve3qg |
| super v5 base | HYBRID | 32 | 41.65 | dcnvvesf4m3s73cl7nng |

## Perturbation v5

| Circuit | Hamming mean |
|---|---|
| base | 41.65 |
| rx02 | 42.46 |
| rx04 | 44.54 |
| rx08 | 52.19 |
| delay500 | 43.10 |
| delay2000 | 45.82 |
| xtalk10 | 42.09 |
| xtalk20 | 42.32 |
| multi | 45.47 |

## Conclusion

Hybrid start-branch weighting improved hamming from 40.50 to 37.85.
Forcing all center neighbors made it worse (41.97): a weak start
branch carries the whole subtree. RX perturbation is the strongest
vector, delay is medium, crosstalk is weakest. Center qubit moves
with daily calibration (58, later 14).

qp = 1
