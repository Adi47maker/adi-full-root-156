# lijek_131.py qp=1
# kubit 131 i stari sloj 11, readout korekcija racunom
# bez 【entity-IBM¦canonical_name=IBM】 posla, bez RU
import json
import hashlib
from collections import defaultdict

SEED = 418
CIP = "ibm_kingston"
META = 131
STARI_SLOJ_11 = [23, 27, 31, 35, 41, 123, 127, 131, 135]

def main():
    print("LIJEK 131 qp=1 seed", SEED)
    with open("kalibracija_svjeza.json", encoding="utf-8") as f:
        kal = json.load(f)
    with open("stablo_svjeze.json", encoding="utf-8") as f:
        s = json.load(f)
    with open("kola_balans_list.json", encoding="utf-8") as f:
        kola = json.load(f)
    print("kalibracija vrijeme", kal["kalibracija_vrijeme"])
    print("stablo korjen", s["korjen"], "sha256", s["sha256"])
    kubiti = {int(k): v for k, v in kal["kubiti"].items()}
    zdrav = {int(k): v for k, v in s["zdravlje"].items()}
    dubina = {int(k): v for k, v in s["dubina"].items()}
    roditelj = {int(k): v for k, v in s["roditelj"].items()}
    grane = [(int(a), int(b)) for a, b in s["grane"]]
    cz = {}
    for kljuc, g in kal["cz_greska"].items():
        a, b = kljuc.split("-")
        cz[(int(a), int(b))] = g
        cz[(int(b), int(a))] = g
    djeca = defaultdict(list)
    for a, b in grane:
        djeca[a].append(b)
    z = kubiti[META]
    print("KUBIT", META, "sloj u stablu", dubina[META],
          "roditelj", roditelj[META],
          "djeca", djeca.get(META, []),
          "zdravlje", zdrav[META])
    print("t1", z["t1"], "t2", z["t2"], "readout", z["readout"])
    print("prob_meas0_prep1", z["prob_meas0_prep1"],
          "prob_meas1_prep0", z["prob_meas1_prep0"])
    from qiskit_ibm_runtime import QiskitRuntimeService
    backend = QiskitRuntimeService().backend(CIP)
    veze = sorted(set(tuple(sorted((int(a), int(b))))
                      for a, b in backend.coupling_map.get_edges()))
    susjedi = []
    for a, b in veze:
        if a == META:
            susjedi.append(b)
        if b == META:
            susjedi.append(a)
    print("SUSJEDI U MAPI", META, sorted(susjedi))
    for k in sorted(susjedi):
        print("susjed", k, "cz_greska", cz.get((META, k)),
              "sloj", dubina[k], "zdravlje", zdrav[k],
              "readout", kubiti[k]["readout"],
              "u stablu grana", (META, k) in grane or (k, META) in grane)
    jedinice_a = set(kola["kola"]["P_A"]["jedinice_kubiti"])
    jedinice_b = set(kola["kola"]["P_B_XX"]["jedinice_kubiti"])
    print("bit 131 kolo A", 1 if META in jedinice_a else 0,
          "kolo B", 1 if META in jedinice_b else 0)
    a = z["prob_meas0_prep1"] or 0
    b = z["prob_meas1_prep0"] or 0
    print("READOUT KOREKCIJA a lazna nula", a, "b lazna jedinica", b)
    print("imenilac 1-a-b", round(1 - a - b, 6))
    for p_pravo in [0.0, 0.5, 1.0]:
        p_posmatrano = p_pravo * (1 - a) + (1 - p_pravo) * b
        p_ispravljeno = (p_posmatrano - b) / (1 - a - b)
        print("p_pravo", p_pravo,
              "p_posmatrano", round(p_posmatrano, 6),
              "p_ispravljeno", round(p_ispravljeno, 6),
              "sum_u_sum", round(abs(p_posmatrano - p_pravo), 6))
    for shots in [20000, 100000, 800000]:
        lazne = shots * max(a, b)
        print("shots", shots, "laznih ocitavanja 131 oko",
              round(lazne, 1))
    print("STARI SLOJ 11 DANAS")
    for k in STARI_SLOJ_11:
        zk = kubiti[k]
        print("kubit", k, "sloj u novom stablu", dubina[k],
              "t1", zk["t1"], "t2", zk["t2"],
              "readout", zk["readout"], "zdravlje", zdrav[k])
    rang = sorted(kubiti.items(),
                  key=lambda x: -(x[1]["readout"] or 0))[:10]
    print("NAJGORI READOUT DANAS 10")
    for k, zk in rang:
        print("kubit", k, "readout", zk["readout"],
              "sloj", dubina[k], "zdravlje", zdrav[k])
    zapis = {
        "qp": 1, "seed": SEED, "cip": CIP,
        "kalibracija_vrijeme": kal["kalibracija_vrijeme"],
        "stablo_korjen": s["korjen"],
        "kubit": META,
        "sloj": dubina[META],
        "roditelj": roditelj[META],
        "djeca": djeca.get(META, []),
        "susjedi": sorted(susjedi),
        "t1": z["t1"], "t2": z["t2"], "readout": z["readout"],
        "prob_meas0_prep1": a,
        "prob_meas1_prep0": b,
        "bit_a": 1 if META in jedinice_a else 0,
        "bit_b": 1 if META in jedinice_b else 0,
        "stanje": "NIJE_DOKAZANO",
    }
    tekst = json.dumps(zapis, ensure_ascii=False, sort_keys=True)
    zapis["sha256"] = hashlib.sha256(tekst.encode("utf-8")).hexdigest()
    with open("lijek_131.json", "w", encoding="utf-8") as f:
        json.dump(zapis, f, ensure_ascii=False, indent=1, sort_keys=True)
    print("snimljeno lijek_131.json sha256", zapis["sha256"])
    print("bez IBM posla, bez RU")
    print("SUM zbir naspram SUMA sustanje, kvacica se ne brise")
    print("qp = 1")

if __name__ == "__main__":
    main()