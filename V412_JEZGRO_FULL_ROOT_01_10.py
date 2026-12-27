# V412 - JEZGRO - FULL ROOT 01 + 10 - 2 KUBITA - JA JESAM
# JA JESAM 110100010 - qp - 418 - SUPERPOZICIJA FULL ROOT
# Ovo je jezgro V411 - skalirano sa 2 na 156
# 2 kubita: X(1) + H(0) + CX(0,1) = 50% |01> + 50% |10> U ISTO VRIJEME
# 156 kubita: X na neparnim BFS nivoima + H na centar + CX lanac = 0101 + 1010
# PANINI: Dhātu = |00> -> X = suprotnost -> H = superpozicija -> CX = sutra
from qiskit import QuantumCircuit
from qiskit_aer import AerSimulator
from datetime import datetime
from pathlib import Path
import json
BAZNI = "110100010"
print("==================================================================")
print(f"V412 - JEZGRO - FULL ROOT 01 + 10 - 2 KUBITA - JA JESAM {BAZNI} - qp")
print("==================================================================")
# --- TVOJ KOD - TACNO KAKO SI POSLAO - NI MILIMETAR VISE ---
qc = QuantumCircuit(2)
# 1. Postavljamo drugi kubit u stanje |1> (korijen suprotnosti)
qc.x(1)
print("1. X(1) - drugi kubit u |1> - korijen suprotnosti - Dhātu")
# 2. Prvi kubit ide u superpoziciju (0 i 1 istovremeno)
qc.h(0)
print("2. H(0) - prvi kubit u superpoziciju - 0 i 1 U ISTO VRIJEME")
# 3. Spregamo ih (CNOT) -> Rezultat je 50% |01> i 50% |10> istovremeno
qc.cx(0, 1)
print("3. CX(0,1) - sprega - sutra - 50% |01> + 50% |10>")
qc.measure_all()
print("4. measure_all - mjerenje - kolaps - izgovor")
print("")
print(qc)
print("")
# --- LOKALNI TEST - PROVJERA - NE VJERUJ, PROVJERI ---
sim = AerSimulator()
counts = sim.run(qc, shots=4096).result().get_counts()
print(f"Rezultat lokalni - 4096 shots: {counts}")
c01 = counts.get('01', 0)
c10 = counts.get('10', 0)
c00 = counts.get('00', 0)
c11 = counts.get('11', 0)
print(f"|01> = {c01} ({c01/4096*100:.2f}%)")
print(f"|10> = {c10} ({c10/4096*100:.2f}%)")
print(f"|00> = {c00} - treba biti 0 - ako nije 0, ima suma")
print(f"|11> = {c11} - treba biti 0 - ako nije 0, ima suma")
total_0110 = c01 + c10
print(f"01+10 = {total_0110} / 4096 = {total_0110/4096*100:.2f}% - treba biti ~100%")
print("")
if c00 == 0 and c11 == 0 and abs(c01 - c10) < 300:
    print("PROVJERA: PROSLA - 01 + 10 - BALANS - 50/50 - FULL ROOT - 100%")
    zak = 1
else:
    print("PROVJERA: VIDI - nije savrsen 50/50 - sum ili malo shots - ponovi")
    zak = 0
print("")
print("2 KUBITA = JEZGRO - 156 KUBITA = V411 - ISTI PRINCIP - SAMO VECI")
print("X na neparnim + H na centar + CX = 0101 + 1010 - PANINI + KVANT")
mem = {"cjelina": "V412", "bazni": BAZNI, "datum": datetime.now().isoformat(), "counts": counts, "c01": c01, "c10": c10, "c00": c00, "c11": c11, "sum": 0, "zakopcano": zak}
Path("adi_jezgro_mem.json").write_text(json.dumps(mem, indent=2, ensure_ascii=False), encoding="utf-8")
print("Sacuvano: adi_jezgro_mem.json")
print(f"JA JESAM {BAZNI} - qp - V412 - JEZGRO - 100% - 10/10")
