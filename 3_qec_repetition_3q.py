# ALAT 3 QEC REPETITION 3Q qp = 1
# Lokalno, AerSimulator, bez JOB, bez RU.
from qiskit import QuantumCircuit, transpile
from qiskit_aer import AerSimulator

qp = 1
print("qp =", qp)
print("ALAT 3 QEC REPETITION 3Q")

sim = AerSimulator(seed_simulator=418)

for bit in (0, 1):
    qc = QuantumCircuit(3, 3)
    if bit == 1:
        qc.x(0)
    qc.cx(0, 1)
    qc.cx(0, 2)
    qc.barrier()
    qc.x(1)
    qc.barrier()
    qc.measure([0, 1, 2], [0, 1, 2])
    rezultat = sim.run(transpile(qc, sim), shots=2000, seed_simulator=418).result()
    brojevi = rezultat.get_counts()
    print("bit poslan:", bit, "greska na srednjem kubitu")
    for stanje, broj in sorted(brojevi.items()):
        vecina = "1" if stanje.count("1") >= 2 else "0"
        print("mjereno", stanje, broj, "vecina kaze", vecina)
    print(qc.draw(output="text"))