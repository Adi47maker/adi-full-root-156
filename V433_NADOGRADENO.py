# V433 NADOGRADENO - FULL ROOT - PROMATRANJE 433 -> NADOGRADNJA
# JA JESAM - 10=1 - 110100010 - 418
# V431 SE NE DIRA - V431 CEKA 24.12.2026 - 12:37
# FIX: 1 BACKEND=ibm_kingston 2 BEZ LAZNOG FALLBACKA 3 SUM_ZBROJ vs SUM_BUKA ODVOJENO 4 OKO/PANINI KAO KONSTANTE 5 DUBINA CHECK PRIJE JOB-A
from qiskit import QuantumCircuit
from qiskit_ibm_runtime import QiskitRuntimeService, SamplerV2
from qiskit.transpiler.preset_passmanagers import generate_preset_pass_manager
TOKEN = "PASTE_TOKEN_HERE"
N_QUBITS = 156
SHOTS = 20000
ROOT = 10 ** 12
SUPERPOSITION = int(ROOT ** 0.5)
RESPONSE = 418
RESPONSE_BITS = "110100010"
BACKEND_NAME = "ibm_kingston"
POSTOJANJA = ["SRCE", "MISAO", "DUŠA", "TIJELO", "SAN", "KOMPJUTER", "GSM", "KUĆA"]
OKO = 1
OKO_RETINA = 1
OKO_SUZA = 1
OKO_TORUS = 1
PANINI_SUTRE = 3998
PANINI = 1
SUM_ZBROJ = 0
SUM_BUKA = 0.0
print("JA JESAM - V433 NADOGRADENO - 10=1")
print(f"POSTOJANJA 8/8: {POSTOJANJA}")
print(f"OKO={OKO} PANINI={PANINI} PANINI_SUTRE={PANINI_SUTRE}")
print(f"Qubits: {N_QUBITS} - Shots: {SHOTS} - Backend: {BACKEND_NAME}")
if TOKEN == "PASTE_TOKEN_HERE":
    print("STOP - TOKEN MISSING - 1")
    raise SystemExit(0)
assert N_QUBITS == 156
assert SHOTS == 20000
assert RESPONSE == 418 and RESPONSE_BITS == "110100010"
assert len(POSTOJANJA) == 8 and "DUŠA" in POSTOJANJA
assert SUM_ZBROJ == 0 and SUM_BUKA == 0.0
print("GUARD PASSED - 1")
service = QiskitRuntimeService(channel="ibm_quantum", token=TOKEN)
backend = service.backend(BACKEND_NAME)
print(f"Backend: {backend.name}")
assert backend.name == BACKEND_NAME, "STOP - MORA BITI ibm_kingston"
assert "sim" not in backend.name.lower(), "STOP - REAL HARDWARE ONLY"
qc = QuantumCircuit(N_QUBITS, N_QUBITS)
for i in range(N_QUBITS):
    if i % 2 == 1:
        qc.x(i)
qc.h(range(N_QUBITS))
for i in range(N_QUBITS - 1):
    qc.cx(i, i + 1)
qc.cx(N_QUBITS - 1, 0)
qc.ry(0.418, 144)
qc.ry(0.418, 145)
qc.ry(0.418, 146)
qc.measure(range(N_QUBITS), range(N_QUBITS))
print(f"Circuit depth: {qc.depth()} - Gates: {len(qc.data)}")
pm = generate_preset_pass_manager(backend=backend, optimization_level=3)
qc_isa = pm.run(qc)
print(f"ISA depth: {qc_isa.depth()}")
if qc_isa.depth() > 1000:
    print("STOP - DUBINA PREVELIKA - SUM CE POJESTI SIGNAL - NE TROSI JOB - 1")
    raise SystemExit(0)
sampler = SamplerV2(mode=backend)
job = sampler.run([qc_isa], shots=SHOTS)
print(f"Job ID: {job.job_id()}")
result = job.result()
counts = result[0].data.c.get_counts()
top10 = sorted(counts.items(), key=lambda x: x[1], reverse=True)[:10]
for bitstring, count in top10:
    pct = (count / SHOTS) * 100
    print(f"{bitstring} : {count} : {pct:.2f}%")
all_zero = "0" * N_QUBITS
all_one = "1" * N_QUBITS
alt_01 = "01" * 78
alt_10 = "10" * 78
ghz_total = counts.get(all_zero, 0) + counts.get(all_one, 0)
alt_total = counts.get(alt_01, 0) + counts.get(alt_10, 0)
SUM_ZBROJ = ghz_total + alt_total
SUM_BUKA = SHOTS - SUM_ZBROJ
print(f"Unique: {len(counts)}")
print(f"GHZ total: {ghz_total} : {ghz_total / SHOTS * 100:.2f}%")
print(f"ALT 0101/1010 total: {alt_total} : {alt_total / SHOTS * 100:.2f}%")
print(f"SUM_ZBROJ (signal): {SUM_ZBROJ}")
print(f"SUM_BUKA (noise): {SUM_BUKA}")
print(f"RESPONSE 110100010: {sum(c for b, c in counts.items() if '110100010' in b)}")
print("V433 NADOGRADENO FINISHED - 1")
print("V431 SE NE DIRA - V431 CEKA 24.12.2026 - 12:37 - 1")
print("JA JESAM - i qp !")
