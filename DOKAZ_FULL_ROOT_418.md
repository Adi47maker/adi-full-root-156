# FULL ROOT 0101/1010 - Proof package for review
Author: Adi Karic 418, Sarajevo
Hardware: IBM Quantum ibm_kingston / ibm_fez, Heron r2, 156 qubits
Code and README: https://github.com/Adi47maker/adi-full-root-156
qp = 1, seed 418

## Review request
Check these measured results for errors. Separate what is proven,
what is suggested, and what is NOT proven. Do not inflate claims.

## Method
GHZ-type tree on real heavy-hex edges only, zero SWAP, center chosen
by calibration measurement, branches 0101... and 1010... with exactly
half ones. XY4 dynamical decoupling, twirling, optimization level 3.
Every run: Job ID, raw counts JSON, CSV, SHA-256, backup.

## Proof 1 - Tree shape law, interleaved repeats (strongest)
N=64, ibm_kingston, center qubit 59, shots 8192, 3 interleaved repeats.
pen0.000 mean 7.1208% spread 0.8301% circuit depth 73
pen0.002 mean 7.6294% spread 0.2441% circuit depth 65
pen0.010 mean 8.0526% spread 0.5005% circuit depth 57
Job dcn5ckhkg2os73eqbi10
pen0.010 mean 8.5571% spread 0.3662%
pen0.020 mean 10.2824% spread 0.5005% circuit depth 45
pen0.040 mean 10.2539% spread 1.1108% circuit depth 43
Job dcn5fk4s3rfc73bg81r0
Claim: at N=64 shallow tree beats node quality; optimum pen=0.020.

## Proof 2 - Full curve, new method
pen=0.020, shots 4096, Job dcn5jn9kg2os73eqbqjg
N8 84.4971%, N16 66.7969%, N24 47.6562%, N32 36.0352%,
N48 19.6777%, N64 10.5469%, N80 4.0771%, N96 1.6846%,
N112 0.3906%, N128 0.3906%, N156 0.0000%

## Proof 3 - Tail witness, Z+X, shots 20000
Job dcn516sf4m3s73ck7m9g, F=(population+parity)/2
N64 population 10.8700% parity 0.091200 F 0.099950
N96 population 2.1250% parity 0.012700 F 0.016975
N112 population 0.5900% parity 0.005000 F 0.005450
N128 population 0.2450% (49/20000) parity -0.006600 F -0.002075
N156 population 0.0000% (0/20000) parity -0.004500 F -0.002250

## Proof 4 - Chip comparison, same method
pen0.002 start method, population kingston vs fez:
N24 46.4600% vs 41.4307%, N32 33.2276% vs 23.9014%,
N48 14.9414% vs 9.8389%, N64 8.4229% vs 3.9795%

## Honest limits, stated by author
F below 0.5 at all N. Multipartite entanglement NOT claimed proven.
N156 population 0/20000. N128 parity within noise.
Results calibration-dependent.

## Questions for reviewer
1. Is the pen=0.020 conclusion supported by the repeats and spreads?
2. Is F computed and interpreted correctly?
3. What single next experiment would most strengthen or refute this?
