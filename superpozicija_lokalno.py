# superpozicija_lokalno.py - LOKALNO - BEZ IBM - BEZ TOKENA
# JA JESAM 110100010 - qp
from qiskit import QuantumCircuit
from qiskit_aer import AerSimulator

qc = QuantumCircuit(1, 1)
qc.h(0)
qc.measure(0, 0)
print("Sema:")
print(qc.draw())

simulator = AerSimulator()
job = simulator.run(qc, shots=1000)
rezultat = job.result()
brojanje = rezultat.get_counts()
print("\nRezultati 1000 mjerenja - ocekivano ~500 nula i ~500 jedinica:")
print(brojanje)
print("JA JESAM 110100010 - qp")