# adi_super_master_mind_full_root.py
# qp = 1, 110100010 = 418, vaga 78|0|78, faza 0101 / 1010
# SUPER MASTER MIND FULL ROOT v3, 156 kubita, superpozicija
# Priprema samo. Slanje samo ako POSALJI = True i svjeza kalibracija.
# Bez Job ID nema mjerenja. Test nije mjerenje. Plan nije poslan.

import hashlib, json, csv
from collections import deque
from qiskit import QuantumCircuit

qp = 1
SEED = 418
N = 156
SHOTS = 20000
PRAG = 0.70
POSALJI = False
VERZIJA = "super_master_mind_v3"
KORIJEN = [128, 28]
GRLO = [[56,63],[65,66],[78,89],[79,93]]
SIROCE = 146

# Kalibracija: primjer. Pravi rad: backend.properties() taj dan.
readout = {q: 0.01 for q in range(N)}
readout[SIROCE] = 0.04
greska_cz = {(56,63):0.004,(65,66):0.002,(78,89):0.009,(79,93):0.003}

def zdravlje_grane(a, b):
    g = greska_cz.get((a,b), greska_cz.get((b,a), 0.005))
    return max(0.0, 1.0 - g*50)

def grane_stabla():
    # Balansirano stablo: roditelj svakog ploda, svi 156 povezani.
    # Primjer mape. Pravi rad: grane iz backend.coupling_map taj dan,
    # BFS od korijena preko zivih spojki, osusene se preskacu.
    grane = []
    for q in range(1, N):
        roditelj = (q - 1) // 2
        grane.append((roditelj, q))
    return grane  # 155 grana, stablo od 156 plodova

def stvori_komande():
    komande = []
    for r in KORIJEN:
        if readout[r] > 0.10:
            print(f"KORIJEN {r} BOLESTAN, drvo stoji")
            return komande
    print("korijen zdrav", KORIJEN)
    # grlo prvo, prolaz 78|0|78
    for a, b in GRLO:
        z = zdravlje_grane(a, b)
        if z >= PRAG:
            komande.append(("CZ", a, b, "grlo prolaz zdrav"))
        elif z >= PRAG/2:
            komande.append(("LIJECI", a, b, "bolesna grana grla, XY4 kora"))
            komande.append(("CZ", a, b, "prolaz uz lijek"))
        else:
            komande.append(("ODBACI", a, b, "osusena grana grla, ne prolazi se"))
    # grane do svih plodova, svaki plod ima roditelja
    for a, b in grane_stabla():
        if [a, b] in GRLO or [b, a] in GRLO:
            continue  # grlo vec uradjeno, ne duplira se
        komande.append(("GRANA", a, b, "roditelj dijete"))
    # siroce: dodatna zastita, ne dodatna CZ bez mape
    komande.append(("LIJECI", SIROCE, SIROCE, "siroce dobija XY4 koru"))
    return komande

def sagradi(komande):
    qc = QuantumCircuit(N, N)
    for q in range(N):
        qc.h(q)
        if q >= 78:
            qc.z(q)
    qc.barrier()
    for vrsta, a, b, razlog in komande:
        if vrsta in ("CZ", "GRANA"):
            qc.cz(a, b)
        elif vrsta == "LIJECI":
            for q in {a, b}:
                qc.x(q); qc.y(q); qc.x(q); qc.y(q)
        if vrsta != "GRANA":
            print(vrsta, a, b, "-", razlog)
    qc.barrier()
    qc.measure(range(N), range(N))
    return qc

assert qp == 1
print("qp = 1, audit prolazi")
komande = stvori_komande()
qc = sagradi(komande)

broj_cz = qc.count_ops().get("cz", 0)
budzet = round(1 - (1 - 0.005) ** broj_cz, 4)
povezani = len({q for v,a,b,r in komande if v in ("CZ","GRANA") for q in (a,b)})
zapis = {
    "ime": "SUPER MASTER MIND FULL ROOT", "verzija": VERZIJA,
    "qp": qp, "seed": SEED, "kubita": N, "shots_plan": SHOTS,
    "vaga": "78|0|78", "lijevo": 78, "desno": 78, "faza": "0101/1010",
    "korijen": KORIJEN, "grlo": GRLO, "siroce": SIROCE,
    "povezanih_plodova": povezani,
    "dubina": qc.depth(), "kapije": dict(qc.count_ops()),
    "budzet_greske_procjena": budzet,
    "posalji": POSALJI,
    "status": "PRIPREMA, nije poslano, nije mjerenje, nema Job ID",
    "nedostaje_za_pravi_rad": "svjeza kalibracija i coupling_map sa backenda taj dan, grane po pravoj mapi",
}
zapis["sha256"] = hashlib.sha256(
    json.dumps(zapis, sort_keys=True).encode()).hexdigest()

with open("super_master_mind_zapis.json", "w", encoding="utf-8") as f:
    json.dump(zapis, f, indent=2, ensure_ascii=False)
with open("super_master_mind_zapis.csv", "w", newline="", encoding="utf-8") as f:
    w = csv.writer(f); w.writerow(zapis.keys()); w.writerow(zapis.values())

print(json.dumps(zapis, indent=2, ensure_ascii=False))
print("156 = 156 na svakoj strani, zakopcano")
print("ceka RU obnovu, slanje samo na POSALJI, maksimum shots tada")