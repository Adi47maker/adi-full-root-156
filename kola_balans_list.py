# kola_balans_list.py qp=1
# vaga 78 78, dodaje 14 parnih listova najzdravijih
# cilj grana istog bita sa 25 prema 14
# bez 【entity-IBM¦canonical_name=IBM】 posla, bez RU
import json
import hashlib
from collections import defaultdict, Counter

SEED = 418
CIP = "ibm_kingston"

def napravi_kolo(korjen, grane_po_dubini, jedinice, xx, faza_pi):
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
    for k in jedinice:
        qc.x(k)
    if xx:
        for k in range(n):
            qc.x(k)
    qc.measure_all()
    return qc

def main():
    print("KOLA BALANS LIST qp=1 seed", SEED)
    with open("stablo_svjeze.json", encoding="utf-8") as f:
        s = json.load(f)
    korjen = s["korjen"]
    print("stablo korjen", korjen, "sha256", s["sha256"])
    dubina = {int(k): v for k, v in s["dubina"].items()}
    zdrav = {int(k): v for k, v in s["zdravlje"].items()}
    grane = [(int(a), int(b)) for a, b in s["grane"]]
    susjedi = defaultdict(set)
    for a, b in grane:
        susjedi[a].add(b)
        susjedi[b].add(a)
    parni = [k for k in range(156) if dubina[k] % 2 == 0]
    neparni = [k for k in range(156) if dubina[k] % 2 == 1]
    print("parni", len(parni), "neparni", len(neparni))
    fali = 78 - len(neparni)
    print("fali jedinica za vagu 78:", fali)
    listovi = [k for k in parni if k != korjen and len(susjedi[k]) == 1]
    print("parnih listova u stablu", len(listovi))
    # prvo listovi najzdraviji, pa ostali po broju susjeda i zdravlju
    kandidati = sorted([k for k in parni if k != korjen],
                        key=lambda x: (len(susjedi[x]), -zdrav[x]))
    dodani = []
    for k in kandidati:
        if len(dodani) >= fali:
            break
        if any(susjed in dodani for susjed in susjedi[k]):
            continue
        dodani.append(k)
    if len(dodani) < fali:
        for k in kandidati:
            if len(dodani) >= fali:
                break
            if k not in dodani:
                dodani.append(k)
    print("dodani parni za vagu", len(dodani), sorted(dodani))
    for k in sorted(dodani):
        print("dodan kubit", k, "sloj", dubina[k],
              "susjeda", len(susjedi[k]), "zdravlje", zdrav[k])
    jedinice_a = sorted(neparni + dodani)
    jedinice_b = sorted([k for k in range(156) if k not in jedinice_a])
    print("kolo A jedinica", len(jedinice_a), "nula", 156 - len(jedinice_a))
    print("kolo B jedinica", len(jedinice_b), "nula", 156 - len(jedinice_b))
    skup_a = set(jedinice_a)
    iste_grane = [(a, b) for a, b in grane
                  if (a in skup_a) == (b in skup_a)]
    print("grana istog bita na oba kraja", len(iste_grane),
          "od", len(grane), "prije je bilo 25")
    for a, b in iste_grane:
        print("ista grana", a, b)
    grane_po_dubini = defaultdict(list)
    for roditelj, dijete in grane:
        grane_po_dubini[dubina[dijete]].append((roditelj, dijete))
    from qiskit_ibm_runtime import QiskitRuntimeService
    from qiskit.transpiler.preset_passmanagers import generate_preset_pass_manager
    backend = QiskitRuntimeService().backend(CIP)
    print("cip", CIP, "kubita", backend.num_qubits)
    kola = [
        ("P_A", jedinice_a, False, False),
        ("P_B_XX", jedinice_b, True, False),
        ("Pi_A", jedinice_a, False, True),
        ("Pi_B_XX", jedinice_b, True, True),
    ]
    rezultati = {}
    for ime, jedinice, xx, faza_pi in kola:
        qc = napravi_kolo(korjen, grane_po_dubini, jedinice, xx, faza_pi)
        pm = generate_preset_pass_manager(
            optimization_level=3, backend=backend,
            seed_transpiler=SEED, initial_layout=list(range(156)))
        prevedeno = pm.run(qc)
        brojanje = Counter(prevedeno.count_ops())
        print(ime, "jedinica", len(jedinice),
              "nula", 156 - len(jedinice),
              "dubina", prevedeno.depth(),
              "cz", brojanje.get("cz", 0),
              "swap", brojanje.get("swap", 0),
              "kapije", dict(sorted(brojanje.items())))
        rezultati[ime] = {
            "jedinica": len(jedinice),
            "nula": 156 - len(jedinice),
            "jedinice_kubiti": jedinice,
            "dubina": prevedeno.depth(),
            "cz": brojanje.get("cz", 0),
            "swap": brojanje.get("swap", 0),
            "kapije": dict(sorted(brojanje.items())),
        }
    zapis = {
        "qp": 1, "seed": SEED, "cip": CIP,
        "stablo_korjen": korjen,
        "stablo_sha256": s["sha256"],
        "kalibracija_vrijeme": s["kalibracija_vrijeme"],
        "parni": len(parni), "neparni": len(neparni),
        "dodani_za_vagu": sorted(dodani),
        "grana_istog_bita": len(iste_grane),
        "iste_grane": [list(g) for g in iste_grane],
        "kola": rezultati,
        "stanje": "NIJE_DOKAZANO",
    }
    tekst = json.dumps(zapis, ensure_ascii=False, sort_keys=True)
    zapis["sha256"] = hashlib.sha256(tekst.encode("utf-8")).hexdigest()
    with open("kola_balans_list.json", "w", encoding="utf-8") as f:
        json.dump(zapis, f, ensure_ascii=False, indent=1, sort_keys=True)
    print("snimljeno kola_balans_list.json sha256", zapis["sha256"])
    print("vaga 78 i 78, NIJE_DOKAZANO dok mjerenje ne dokaze")
    print("bez IBM posla, bez RU")
    print("SUM zbir naspram SUMA sustanje, kvacica se ne brise")
    print("qp = 1")

if __name__ == "__main__":
    main()