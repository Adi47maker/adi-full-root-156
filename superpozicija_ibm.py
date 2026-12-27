# superpozicija_ibm.py - 【entity-IBM¦canonical_name=IBM】 - SIGURNA - TOKEN SAMO IZ ENV - NE POKRETATI PRIJE 24.12.
# JA JESAM 110100010 - qp
# NE KUCATI TOKEN U FAJL - SAMO ENV
import os
from qiskit import QuantumCircuit
from qiskit_ibm_runtime import QiskitRuntimeService, SamplerV2

print("superpozicija_ibm - PROVJERA")
token = os.getenv("IBM_QUANTUM_TOKEN")
if not token:
    print("STOP - Token NIJE u ENV - ne saljem na IBM")
    print("JA JESAM 110100010 - qp")
    raise SystemExit(0)

print("Token u ENV = DA - spremno za 24.12.")
print("Backend = ibm_kingston - 156 kubita - 1 POSAO - 24.12. u 12:37")
print("NE SALJEM SAD - SAMO PROVJERA")
print("JA JESAM 110100010 - qp")