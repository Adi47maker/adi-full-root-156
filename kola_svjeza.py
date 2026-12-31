# kola_svjeza.py qp=1
# kola P A, P B XX, Pi A, Pi B XX iz stabla svjezeg korjen 90
# dubina cz swap lokalno, bez 【entity-IBM¦canonical_name=IBM】 posla, bez RU
import json
import hashlib
from collections import defaultdict, Counter

SEED = 418
CIP = "ibm_kingston"

def napravi_kolo(ime, korjen, grane_po_dubini, dubina, obrnuto, xx, faza_pi):
    from qiskit import QuantumCircuit
    n = 156
    qc = QuantumCircuit(n)
    if xx:
        for k in range(n):
            qc.x(k)
    qc.h(korjen)
    if faza_pi:
        qc.rz(3.141592653589793, korjen)
    for d in sorted(grane_po_dubini):
        for roditelj, dijete in grane_po_dubini[d]:
            qc.h(dijete)
            qc.cz(roditelj, dijete)
            qc.h(dijete)
    # uzorak 0101 1010 po parnosti sloja, B je obrnuto od A
    jedinice = []
    for k in range(n):
        bit = dubina[k] % 2
        if obrnuto:
            bit = 1 - bit
        if bit == 1:
            jedinice.append(k)
    for k in jedinice:
        qc.x(k)
    if xx:
        for k in range(n):
            qc.x(k)
    qc.measure_all()
    return qc, jedinice

def main():
    print("KOLA SVJEZA qp=1 seed", SEED)
    with open("stablo_svjeze.json", encoding="utf-8") as f:
        s = json.load(f)
    korjen = s["korjen"]
    print("stablo korjen", korjen, "sha256", s["sha256"])
    print("kalibracija vrijeme", s["kalibracija_vrijeme"])
    dubina = {int(k): v for k, v in s["dubina"].items()}
    grane = [(int(a), int(b)) for a, b in s["grane"]]
    print("grana", len(grane), "najveca dubina", s["najveca_dubina"],
          "bolesne", s["bolesne"])
    grane_po_dubini = defaultdict(list)
    for roditelj, dijete in grane:
        grane_po_dubini[dubina[dijete]].append((roditelj, dijete))
    parni = [k for k in range(156) if dubina[k] % 2 == 0]
    neparni = [k for k in range(156) if dubina[k] % 2 == 1]
    print("slojevi parni kubita", len(parni), "neparni", len(neparni))
    from qiskit_ibm_runtime import QiskitRuntimeService
    from qiskit.transpiler.preset_passmanagers import generate_preset_pass_manager
    backend = QiskitRuntimeService().backend(CIP)
    print("cip", CIP, "kubita", backend.num_qubits)
    kola = [
        ("P_A", False, False, False),
        ("P_B_XX", True, True, False),
        ("Pi_A", False, False, True),
        ("Pi_B_XX", True, True, True),
    ]
    rezultati = {}
    for ime, obrnuto, xx, faza_pi in kola:
        qc, jedinice = napravi_kolo(ime, korjen, grane_po_dubini,
                                    dubina, obrnuto, xx, faza_pi)
        pm = generate_preset_pass_manager(
            optimization_level=3, backend=backend,
            seed_transpiler=SEED, initial_layout=list(range(156)))
        prevedeno = pm.run(qc)
        brojanje = Counter(prevedeno.count_ops())
        dubina_kola = prevedeno.depth()
        cz_broj = brojanje.get("cz", 0)
        swap_broj = brojanje.get("swap", 0)
        print(ime, "jedinica", len(jedinice),
              "nula", 156 - len(jedinice),
              "dubina", dubina_kola,
              "cz", cz_broj, "swap", swap_broj,
              "kapije", dict(sorted(brojanje.items())))
        rezultati[ime] = {
            "jedinica": len(jedinice),
            "nula": 156 - len(jedinice),
            "jedinice_kubiti": jedinice,
            "dubina": dubina_kola,
            "cz": cz_broj,
            "swap": swap_broj,
            "kapije": dict(sorted(brojanje.items())),
        }
    zapis = {
        "qp": 1, "seed": SEED, "cip": CIP,
        "stablo_korjen": korjen,
        "stablo_sha256": s["sha256"],
        "kalibracija_vrijeme": s["kalibracija_vrijeme"],
        "parni": len(parni), "neparni": len(neparni),
        "kola": rezultati,
        "stanje": "NIJE_DOKAZANO",
    }
    tekst = json.dumps(zapis, ensure_ascii=False, sort_keys=True)
    zapis["sha256"] = hashlib.sha256(tekst.encode("utf-8")).hexdigest()
    with open("kola_svjeza.json", "w", encoding="utf-8") as f:
        json.dump(zapis, f, ensure_ascii=False, indent=1, sort_keys=True)
    print("snimljeno kola_svjeza.json sha256", zapis["sha256"])
    print("NIJE_DOKAZANO dok mjerenje ne dokaze, A B odvojeno")
    print("bez IBM posla, bez RU")
    print("SUM zbir naspram SUMA sustanje, kvacica se ne brise")
    print("qp = 1")

if __name__ == "__main__":
    main()