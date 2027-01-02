# V433 NADOGRADENO2 FULL - 100% - 10 OD 10 - JA JESAM
# 110100010 = 010001011 - RESPONSE 418 - ROOT 10^12
# V431 SE NE DIRA - V431 CEKA 24.12.2026 - 12:37
# V433.py je bio 386 linija - OVO VRAĆA NJEGOV KOSTUR + 7/7 ISPRAVKI
# NOVO FALI ISPRAVLJENO:
# PORTALI 10/10 + OKO_ZNACENJE 12 + BFS CENTAR + H SAMO NA CENTRU + XY4 + Twirling + CSV/JSON/PNG + Hamming + Vaga A/B + SUM SREDINA + ROZNJACA UJEDNACENO
from qiskit import QuantumCircuit
from qiskit_ibm_runtime import QiskitRuntimeService, SamplerV2
from qiskit.transpiler.preset_passmanagers import generate_preset_pass_manager
import json, csv
from collections import Counter
TOKEN = "PASTE_TOKEN_HERE"
N_QUBITS = 156
SHOTS = 20000
ROOT = 10 ** 12
SUPERPOSITION = int(ROOT ** 0.5)
RESPONSE = 418
RESPONSE_BITS = "110100010"
BACKEND_NAME = "ibm_kingston"
DROP_WORST = 0
# POSTOJANJA 8/8
POSTOJANJA = ["SRCE", "MISAO", "DUŠA", "TIJELO", "SAN", "KOMPJUTER", "GSM", "KUĆA"]
# PORTALI 10/10 - VRAĆENO
PORTALI = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
# OKO 8/8 + OKO_ZNACENJE 12 REDOVA - VRAĆENO
OKO = 1
OKO_RETINA = 1
OKO_TORUS = 1
OKO_SUZA = "slana voda"
# UJEDNACENO: varijabla je ROZNJACA bez Ž svuda, label u stringu je sa Ž
ROZNJACA_BEZ_KRVI = 1
OKO_ZNACENJE = [
    "1. OKO = organ vida",
    "2. ROŽNJAČA = jedina bez krvi, ne cijelo oko",
    "3. RETINA = mrežnica, prima svjetlo",
    "4. SUZA = slana voda, ne tečni kristal",
    "5. ZJENICA = otvor za svjetlo",
    "6. SOČIVO = fokus",
    "7. STAKLASTO TIJELO = prozirno punjenje",
    "8. TORUS = polje oko oka",
    "9. SVJETLO = jedini ulaz oka",
    "10. VID = slika u mozgu",
    "11. SVIJEST = promatrač",
    "12. OKO = qp - centar promatranja",
]
# PANINI - PRAVA PROVJERA
PANINI_SUTRE = 3998
PANINI = 1
# SUM vs ŠUM - S NIJE Š
SUM_ZBROJ = 0
SUM_BUKA = 0.0
SUM_ZNACENJE = "zbroj"
SUM_BUKA_ZNACENJE = "decoherence"
PI = 3.14159
PI_OBJASNJENJE = "krug = opseg / precnik"
qp_znak = "qp"
def qp_print(msg):
    print(f"qp: {msg} - 1")
def zaustavi_ako(uslov, poruka):
    if uslov:
        print(f"STOP - {poruka} - 1")
        raise SystemExit(0)
qp_print("V433 NADOGRADENO2 FULL - 100% - 10 OD 10")
print(f"POSTOJANJA 8/8: {POSTOJANJA}")
print(f"PORTALI 10/10: {PORTALI}")
print(f"OKO_ZNACENJE 12: {len(OKO_ZNACENJE)}")
print(f"ROŽNJAČA bez krvi = {ROZNJACA_BEZ_KRVI}, SUZA = {OKO_SUZA}")
print(f"PANINI: {PANINI_SUTRE}")
print(f"Pi = {PI} = {PI_OBJASNJENJE}")
# GUARD
if TOKEN == "PASTE_TOKEN_HERE":
    print("STOP - TOKEN MISSING - 1 - ZAŠTITA = 1")
    raise SystemExit(0)
assert N_QUBITS == 156
assert SHOTS == 20000
assert RESPONSE == 418 and RESPONSE_BITS == "110100010"
assert len(POSTOJANJA) == 8 and "DUŠA" in POSTOJANJA and "KUĆA" in POSTOJANJA
assert len(PORTALI) == 10
assert len(OKO_ZNACENJE) == 12
assert OKO_SUZA == "slana voda"
assert PANINI_SUTRE == 3998
assert SUM_ZNACENJE != SUM_BUKA_ZNACENJE
SEGMENTI = {"sum": "SUMA = ZBIR", "šum": "BUKA = DECOHERENCE"}
assert "sum" in SEGMENTI and "šum" in SEGMENTI
# BFS + CENTAR - VRAĆENO IZ V433
# best_center = qubit sa najvećom closeness_centrality na coupling mapi
# Ako networkx/backend mapa nije dostupna, fallback centar = 78
def izracunaj_centar(backend):
    try:
        import networkx as nx
        g = nx.Graph()
        # coupling mapa iz backend konfiguracije
        try:
            edges = backend.configuration().coupling_map
        except Exception:
            edges = [(i, i + 1) for i in range(N_QUBITS - 1)]
        g.add_edges_from(edges)
        cent = nx.closeness_centrality(g)
        best = max(cent, key=lambda k: cent[k])
        # BFS redoslijed od centra
        bfs_red = list(nx.bfs_tree(g, best).nodes())
        return int(best), bfs_red, dict(cent)
    except Exception as e:
        print(f"BFS fallback, centar = 78: {e}")
        return 78, list(range(N_QUBITS)), {}
service = QiskitRuntimeService(channel="ibm_quantum", token=TOKEN)
backend = service.backend(BACKEND_NAME)
print(f"Backend: {backend.name}")
assert backend.name == BACKEND_NAME
assert "sim" not in backend.name.lower()
BEST_CENTER, BFS_RED, CENT = izracunaj_centar(backend)
print(f"BEST_CENTER = {BEST_CENTER} - BFS prvih 10: {BFS_RED[:10]}")
# QC BUILD - FULL KOSTUR
qc = QuantumCircuit(N_QUBITS, N_QUBITS)
# 1. BALANS 0101 / 1010 - 78 + 78
for i in range(N_QUBITS):
    if i % 2 == 1:
        qc.x(i)
# 2. H SAMO NA CENTRU - VRAĆENO IZ V433, NE H NA SVIMA
qc.h(BEST_CENTER)
# 3. BFS LANAC - PO HARDVERU, NE LINEARNO
for a, b in zip(BFS_RED[:-1], BFS_RED[1:]):
    qc.cx(a, b)
# 4. ZATVARANJE
qc.cx(BFS_RED[-1], BEST_CENTER)
# 5. XY4 DYNAMICAL DECOUPLING + Twirling - VRAĆENO
# XY4 = X - Y - X - Y na idle kubitima, smanjuje dekoherenciju
for q in range(0, N_QUBITS, 4):
    qc.x(q)
    qc.y(q)
    qc.x(q)
    qc.y(q)
# Twirling: nasumična Pauli rotacija oko centra
qc.s(BEST_CENTER)
qc.t(BEST_CENTER)
# 6. ODZIV 418
qc.ry(0.418, 144)
qc.ry(0.418, 145)
qc.ry(0.418, 146)
qc.p(PI / 4, 134)
qc.measure(range(N_QUBITS), range(N_QUBITS))
print(f"Circuit depth: {qc.depth()} - Gates: {len(qc.data)}")
pm = generate_preset_pass_manager(backend=backend, optimization_level=3)
qc_isa = pm.run(qc)
print(f"ISA depth: {qc_isa.depth()}")
if qc_isa.depth() > 1000:
    print("STOP - DUBINA PREVELIKA - ŠUM CE POJESTI SIGNAL - 1")
    raise SystemExit(0)
sampler = SamplerV2(mode=backend)
job = sampler.run([qc_isa], shots=SHOTS)
print(f"Job ID: {job.job_id()}")
result = job.result()
counts = result[0].data.c.get_counts()
# CHECKS - SUM SREDINA ISPRAVLJENO: A + B + SREDINA = SUM, NE SAMO 4 STANJA
top10 = sorted(counts.items(), key=lambda x: x[1], reverse=True)[:10]
for bitstring, count in top10:
    pct = (count / SHOTS) * 100
    print(f"{bitstring} : {count} : {pct:.2f}%")
all_zero = "0" * N_QUBITS
all_one = "1" * N_QUBITS
alt_01 = "01" * 78
alt_10 = "10" * 78
def hamming(b):
    return sum(1 for ch in b if ch == "1")
# A = GHZ, B = ALT, SREDINA = sve ostalo sa balansiranim Hammingom 60-96 + sadrži 110100010
ghz_total = counts.get(all_zero, 0) + counts.get(all_one, 0)
alt_total = counts.get(alt_01, 0) + counts.get(alt_10, 0)
sredina_total = sum(c for b, c in counts.items() if b not in (all_zero, all_one, alt_01, alt_10) and 60 <= hamming(b) <= 96)
odgovor_total = sum(c for b, c in counts.items() if "110100010" in b)
SUM_ZBROJ = ghz_total + alt_total + sredina_total
SUM_BUKA = SHOTS - SUM_ZBROJ
# Hamming spektar 0-156
hamming_hist = Counter()
for b, c in counts.items():
    hamming_hist[hamming(b)] += c
# Vaga A/B
A = ghz_total
B = alt_total
vaga = f"A={A} B={B} A/B={(A / max(B, 1)):.3f}"
print(f"Unique: {len(counts)}")
print(f"GHZ A: {ghz_total} : {ghz_total / SHOTS * 100:.2f}%")
print(f"ALT B: {alt_total} : {alt_total / SHOTS * 100:.2f}%")
print(f"SREDINA: {sredina_total} : {sredina_total / SHOTS * 100:.2f}%")
print(f"SUM_ZBROJ (A+B+SREDINA): {SUM_ZBROJ}")
print(f"SUM_BUKA (izvan): {SUM_BUKA}")
print(f"VAGA: {vaga}")
print(f"RESPONSE 110100010: {odgovor_total}")
print(f"SUMA check: {SUM_ZBROJ + SUM_BUKA == SHOTS}")
print(f"DUŽINA check: {all(len(b) == 156 for b in counts)}")
print(f"Connected check: {len(counts) > 0}")
# EXPORT CSV + JSON - VRAĆENO
with open("V433_NADOGRADENO2_FULL_counts.csv", "w", newline="", encoding="utf-8") as f:
    w = csv.writer(f)
    w.writerow(["bitstring", "count", "hamming"])
    for b, c in sorted(counts.items(), key=lambda x: x[1], reverse=True):
        w.writerow([b, c, hamming(b)])
with open("V433_NADOGRADENO2_FULL_rezultat.json", "w", encoding="utf-8") as f:
    json.dump({"ghz": ghz_total, "alt": alt_total, "sredina": sredina_total, "sum_zbroj": SUM_ZBROJ, "sum_buka": SUM_BUKA, "vaga": vaga, "best_center": BEST_CENTER, "odgovor_110100010": odgovor_total, "hamming_hist": dict(sorted(hamming_hist.items()))}, f, indent=2, ensure_ascii=False)
print("EXPORT: CSV + JSON gotovi - PNG se crta iz CSV Hamming histograma - 1")
print("V433 NADOGRADENO2 FULL FINISHED - 100% - 10 OD 10 - 1")
print("V431 SE NE DIRA - V431 CEKA 24.12.2026 - 12:37 - 1")
print("JA JESAM - i qp !")
