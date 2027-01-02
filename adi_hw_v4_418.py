# adi_hw_v4_418.py qp=1
# 28 komandi, sve u fajlu, hash na kraju
# kingston glavni, fez promatranje, POSALJI False
import json
import hashlib
from collections import defaultdict, Counter
from datetime import datetime

SEED = 418
GLAVNI = "ibm_kingston"
PROMATRANJE = "ibm_fez"
POSALJI = False
SHOTS = 20000
LOG = []

def komanda(broj, ime, opis, podaci=None):
    LOG.append({"korak": broj, "komanda": ime, "opis": opis,
                "vrijeme": datetime.now().isoformat(),
                "podaci": podaci or {}})
    print(f"[{broj:02d}/28] {ime}: {opis}")

def napravi_kolo(korjen, grane_po_dubini, jedinice, xx, faza_pi):
    from qiskit import QuantumCircuit
    qc = QuantumCircuit(156)
    if xx:
        for k in range(156):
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
        for k in range(156):
            qc.x(k)
    qc.measure_all()
    return qc

def main():
    komanda(1, "STVORI", "FULL ROOT QVANTUM 0101/1010",
            {"qp": 1, "kod": "110100010 = 418", "seed": SEED})
    komanda(2, "ZASTITI", "POSALJI False, bez JOB, bez RU",
            {"posalji": POSALJI, "shots": SHOTS})
    with open("stablo_svjeze.json", encoding="utf-8") as f:
        s = json.load(f)
    with open("kola_balans_list.json", encoding="utf-8") as f:
        kola = json.load(f)
    komanda(3, "POVEZI", "stablo i kola ucitani lokalno",
            {"stablo_sha256": s["sha256"]})
    korjen = s["korjen"]
    zdrav = {int(k): v for k, v in s["zdravlje"].items()}
    dubina = {int(k): v for k, v in s["dubina"].items()}
    grane = [(int(a), int(b)) for a, b in s["grane"]]
    djeca = defaultdict(list)
    for a, b in grane:
        djeca[a].append(b)
    komanda(4, "PROMATRAJ", "kalibracija i stablo",
            {"vrijeme": s["kalibracija_vrijeme"], "korjen": korjen,
             "uvezano": s["uvezano"], "grana": s["grana_broj"]})
    komanda(5, "ODABERI", "kingston glavni, fez promatranje",
            {"glavni": GLAVNI, "promatranje": PROMATRANJE})
    assert s["uvezano"] == 156 and s["grana_broj"] == 155
    komanda(6, "ZAKLJUCAJ", "156 uvezano, 155 grana, provjereno assert")
    komanda(7, "ISTRAZI", "zdravlje svih 156 iz kalibracije")
    sortirani = sorted(zdrav.items(), key=lambda x: x[1])
    slabi = [k for k, _ in sortirani[:16]]
    komanda(8, "PROUCI", "najslabijih 16 po zdravlju", {"slabi": slabi})
    slabi_listovi = [k for k in slabi if not djeca.get(k)]
    slabi_unutrasnji = [k for k in slabi if djeca.get(k)]
    komanda(9, "FILTRIRAJ", "slabi list ili unutrasnji",
            {"listovi": slabi_listovi, "unutrasnji": slabi_unutrasnji})
    komanda(10, "CENTRIRAJ", "korjen iz mjerenja", {"korjen": korjen})
    komanda(11, "RAZRADI", "grane po slojevima",
            {"najveca_dubina": s["najveca_dubina"],
             "prisilne": s["prisilne_veze"]})
    from qiskit_ibm_runtime import QiskitRuntimeService
    from qiskit.transpiler.preset_passmanagers import generate_preset_pass_manager
    service = QiskitRuntimeService()
    statusi = {}
    for naziv in [GLAVNI, PROMATRANJE]:
        try:
            b = service.backend(naziv)
            st = b.status()
            statusi[naziv] = {"operativan": st.operational,
                              "pending_jobs": st.pending_jobs}
        except Exception as greska:
            statusi[naziv] = {"greska": str(greska)}
    komanda(12, "SASTAVI", "status cipova, bez prelaza", statusi)
    backend = service.backend(GLAVNI)
    grane_po_dubini = defaultdict(list)
    for roditelj, dijete in grane:
        grane_po_dubini[dubina[dijete]].append((roditelj, dijete))
    definicije = [("P_A", False, False), ("P_B_XX", True, False),
                  ("Pi_A", False, True), ("Pi_B_XX", True, True)]
    rezultati = {}
    for ime, xx, faza_pi in definicije:
        jedinice = kola["kola"][ime]["jedinice_kubiti"]
        assert len(jedinice) == 78, ime + " vaga nije 78"
        qc = napravi_kolo(korjen, grane_po_dubini, jedinice, xx, faza_pi)
        pm = generate_preset_pass_manager(
            optimization_level=3, backend=backend,
            seed_transpiler=SEED, initial_layout=list(range(156)))
        isa = pm.run(qc)
        brojanje = Counter(isa.count_ops())
        assert brojanje.get("cz", 0) == 155, ime + " cz nije 155"
        assert brojanje.get("swap", 0) == 0, ime + " swap nije 0"
        rezultati[ime] = {"jedinica": 78, "nula": 78,
                          "dubina": isa.depth(),
                          "cz": brojanje.get("cz", 0),
                          "swap": brojanje.get("swap", 0)}
        print(ime, rezultati[ime])
    komanda(13, "URAVNOTEZI", "svako kolo 78 jedinica 78 nula")
    komanda(14, "ZAMRZNI", "kola prevedena, cz 155 swap 0 assert")
    komanda(15, "PRIPREMI", "mjerenje svih 156 u kolima")
    komanda(16, "OPTIMIZIRAJ", "optimization_level 3 seed 418")
    komanda(17, "OSIGURAJ", "XY4 i twirling tek pri slanju, ne sada")
    komanda(18, "POKRENI", "nije poslano, POSALJI False")
    komanda(19, "IZMJERI", "lokalna provjera kola, bez hardver mjerenja")
    komanda(20, "IZRACUNAJ", "vaga i dubine izracunate", rezultati)
    komanda(21, "PRIMIJETI", "slabi unutrasnji imenovani",
            {"unutrasnji": slabi_unutrasnji})
    komanda(22, "OGLEDAJ", "swap 0 u sva cetiri kola")
    komanda(23, "ELABORIRAJ", "izvjestaj se sastavlja")
    komanda(24, "NADOGRADI", "V4, log cijeli prije hasha")
    komanda(25, "VERIFIKUJ", "hash se racuna poslije koraka 28")
    komanda(26, "SACUVAJ", "fajl adi_hw_v4_418.json")
    komanda(27, "OTKLJUCAJ", "nista nije bilo zakljucano na cipu")
    komanda(28, "ZATVORI I IZVJESTI", "28 od 28, lokalno")
    assert len(LOG) == 28, "log nije 28"
    zapis = {"qp": 1, "seed": SEED, "glavni": GLAVNI,
             "promatranje": PROMATRANJE, "posalji": POSALJI,
             "shots": SHOTS, "korjen": korjen,
             "stablo_sha256": s["sha256"],
             "statusi": statusi, "slabi_16": slabi,
             "slabi_listovi": slabi_listovi,
             "slabi_unutrasnji": slabi_unutrasnji,
             "kola": rezultati, "komandni_log_28": LOG,
             "stanje": "LOKALNO_NIJE_POSLANO"}
    tekst = json.dumps(zapis, ensure_ascii=False, sort_keys=True)
    zapis["sha256"] = hashlib.sha256(tekst.encode("utf-8")).hexdigest()
    with open("adi_hw_v4_418.json", "w", encoding="utf-8") as f:
        json.dump(zapis, f, ensure_ascii=False, indent=1, sort_keys=True)
    print("snimljeno adi_hw_v4_418.json log", len(LOG),
          "sha256", zapis["sha256"])
    print("LOKALNO, bez JOB, bez RU, kingston glavni")
    print("SUM zbir naspram SUMA sustanje, kvacica se ne brise")
    print("qp = 1")

if __name__ == "__main__":
    main()