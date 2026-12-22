
# ADI FULL ROOT 156

156-qubit FULL ROOT circuit for IBM Quantum ibm_kingston.
Qiskit, BFS center, balanced 0101/1010. qp = 1

## Design
- BFS tree from the minimum-eccentricity center qubit
- CX gates only on real coupling-map edges, zero SWAP overhead
- Balanced 0101 / 1010 preparation, ROOT = 10^12, response 418 (110100010)
- XY4 dynamical decoupling, gate and measurement twirling, seed 418
- Transpiler optimization level 3

## Run
Set your IBM Quantum token in the environment, never in code:

    set IBM_QUANTUM_TOKEN=your_token_here
    py adi_v195_FULL_ROOT.py

## Record
- Backend: ibm_kingston, 156 qubits
- Job ID: dclb6tcs3rfc73bdeakg
- Submitted: December 2026
- Author: Adi Karic, Sarajevo, Bosnia and Herzegovina

Observe, measure, calculate, fix, verify. qp = 1
