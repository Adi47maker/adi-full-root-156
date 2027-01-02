# stablo_svjeze.py qp=1
# mrtve grane se rezu iznad praga 0.05
# odsjecene grupe se vracaju najmanje losom prisilnom granom
# korjen po danasnjem zdravlju, bez 【entity-IBM¦canonical_name=IBM】 posla, bez RU
import json
import heapq
import hashlib
from collections import defaultdict

SEED = 418
CIP = "ibm_kingston"
PRAG_CZ = 0.05

def zdravlje(z):
    t2 = min(z.get("t2") or 0, 300) / 300
    t1 = min(z.get("t1") or 0, 300) / 300
    readout = 1 - min((z.get("readout") or 0) * 5, 1)
    return round(0.4 * t2 + 0.2 * t1 + 0.4 * readout, 4)

def komponente(susjedi, n):
    vidjeni = set()
    grupe = []
    for pocetak in range(n):
        if pocetak in vidjeni:
            continue
        grupa = []
        red = [pocetak]
        vidjeni.add(pocetak)
        while red:
            cvor = red.pop()
            grupa.append(cvor)
            for s in susjedi[cvor]:
                if s not in vidjeni:
                    vidjeni.add(s)
                    red.append(s)
        grupe.append(sorted(grupa))
    return grupe

def napravi_stablo(korjen, susjedi, cz, zdrav):
    cijena = {korjen: 0.0}
    roditelj = {korjen: None}
    dubina = {korjen: 0}
    hrpa = [(0.0, korjen)]
    posjeceni = set()
    while hrpa:
        c, cvor = heapq.heappop(hrpa)
        if cvor in posjeceni:
            continue
        posjeceni.add(cvor)
        for s in susjedi[cvor]:
            if s in posjeceni:
                continue
            greska = cz.get((cvor, s), 0.01)
            nova = c + 1 + greska * 50 + (1 - zdrav[s]) * 2
            if s not in cijena or nova < cijena[s]:
                cijena[s] = nova
                roditelj[s] = cvor
                dubina[s] = dubina[cvor] + 1
                heapq.heappush(hrpa, (nova, s))
    grane = [(roditelj[k], k) for k in roditelj if roditelj[k] is not None]
    greske = [cz.get((a, b), 0.01) for a, b in grane]
    bolesne = [(a, b) for a, b in grane
               if cz.get((a, b), 0) > 0.01 or zdrav[a] < 0.5 or zdrav[b] < 0.5]
    prisilne = [(a, b) for a, b in grane if cz.get((a, b), 0) > PRAG_CZ]
    return {
        "korjen": korjen,
        "zdravlje_korjena": zdrav[korjen],
        "uvezano": len(roditelj),
        "grana": len(grane),
        "dubina": max(dubina.values()) if dubina else 0,
        "prosjecna": sum(dubina.values()) / len(dubina) if dubina else 0,
        "cz_zbir": sum(greske),
        "cz_najveca": max(greske) if greske else 0,
        "bolesne": len(bolesne),
        "prisilne": prisilne,
        "roditelj": roditelj,
        "dubina_svi": dubina,
        "grane": grane,
        "bolesne_grane": bolesne,
    }

def main():
    print("STABLO SVJEZE qp=1 seed", SEED, "prag cz", PRAG_CZ)
    with open("kalibracija_svjeza.json", encoding="utf-8") as f:
        kal = json.load(f)
    print("kalibracija vrijeme", kal["kalibracija_vrijeme"])
    print("kalibracija sha256", kal["sha256"])
    kubiti = {int(k): v for k, v in kal["kubiti"].items()}
    zdrav = {k: zdravlje(v) for k, v in kubiti.items()}
    cz = {}
    for kljuc, g in kal["cz_greska"].items():
        a, b = kljuc.split("-")
        cz[(int(a), int(b))] = g
        cz[(int(b), int(a))] = g
    from qiskit_ibm_runtime import QiskitRuntimeService
    backend = QiskitRuntimeService().backend(CIP)
    n = backend.num_qubits
    print("cip", CIP, "kubita", n)
    veze = sorted(set(tuple(sorted((int(a), int(b))))
                      for a, b in backend.coupling_map.get_edges()))
    susjedi = defaultdict(set)
    odrezane = []
    for a, b in veze:
        g = cz.get((a, b), 0.01)
        if g is not None and g > PRAG_CZ:
            odrezane.append((a, b, g))
            continue
        susjedi[a].add(b)
        susjedi[b].add(a)
    print("veza u mapi", len(veze), "odrezano iznad praga", len(odrezane))
    for a, b, g in sorted(odrezane, key=lambda x: -x[2]):
        print("odrezana grana", a, b, "cz_greska", g)
    grupe = komponente(susjedi, n)
    print("grupa poslije rezanja", len(grupe))
    for grupa in grupe:
        if len(grupa) < n:
            print("grupa velicina", len(grupa), grupa[:20])
    # prisilne grane: najmanje losa veza izmedju grupa, Kruskal
    roditelj_grupe = list(range(n))
    def nadji(x):
        while roditelj_grupe[x] != x:
            roditelj_grupe[x] = roditelj_grupe[roditelj_grupe[x]]
            x = roditelj_grupe[x]
        return x
    for a in range(n):
        for b in susjedi[a]:
            ra, rb = nadji(a), nadji(b)
            if ra != rb:
                roditelj_grupe[ra] = rb
    prisilne_veze = []
    for a, b, g in sorted(odrezane, key=lambda x: x[2]):
        ra, rb = nadji(a), nadji(b)
        if ra != rb:
            roditelj_grupe[ra] = rb
            prisilne_veze.append((a, b, g))
            susjedi[a].add(b)
            susjedi[b].add(a)
    print("PRISILNE GRANE vracaju odsjecene u stablo", len(prisilne_veze))
    for a, b, g in prisilne_veze:
        print("prisilna grana", a, b, "cz_greska", g)
    grupe2 = komponente(susjedi, n)
    print("grupa poslije prisilnih", len(grupe2),
          "najveca", max(len(g) for g in grupe2))
    rezultati = []
    for korjen in range(n):
        r = napravi_stablo(korjen, susjedi, cz, zdrav)
        if r["uvezano"] != n:
            continue
        r["cijena"] = (r["dubina"] * 10 + r["prosjecna"] * 2
                       + r["cz_zbir"] * 200 + r["bolesne"] * 2
                       - r["zdravlje_korjena"] * 30)
        rezultati.append(r)
    print("korjena koji uvezuju svih 156:", len(rezultati))
    rezultati.sort(key=lambda r: r["cijena"])
    print("NAJBOLJI KORJENI DANAS 10")
    for r in rezultati[:10]:
        print("korjen", r["korjen"], "cijena", round(r["cijena"], 2),
              "zdravlje", r["zdravlje_korjena"],
              "dubina", r["dubina"],
              "prosjecna", round(r["prosjecna"], 2),
              "cz_zbir", round(r["cz_zbir"], 4),
              "cz_najveca", round(r["cz_najveca"], 6),
              "bolesne", r["bolesne"], "prisilne", len(r["prisilne"]))
    print("KORJEN 78 DANAS ISTIM MJERILOM")
    for i, r in enumerate(rezultati):
        if r["korjen"] == 78:
            print("korjen", r["korjen"], "cijena", round(r["cijena"], 2),
                  "zdravlje", r["zdravlje_korjena"],
                  "dubina", r["dubina"],
                  "prosjecna", round(r["prosjecna"], 2),
                  "cz_zbir", round(r["cz_zbir"], 4),
                  "cz_najveca", round(r["cz_najveca"], 6),
                  "bolesne", r["bolesne"],
                  "mjesto", i + 1, "od", len(rezultati))
    najbolji = rezultati[0]
    print("NOVO SVJETLO korjen", najbolji["korjen"],
          "zdravlje", najbolji["zdravlje_korjena"],
          "uvezano", najbolji["uvezano"], "grana", najbolji["grana"],
          "dubina", najbolji["dubina"],
          "prosjecna", round(najbolji["prosjecna"], 2),
          "cz_zbir", round(najbolji["cz_zbir"], 4),
          "cz_najveca", round(najbolji["cz_najveca"], 6),
          "bolesne", najbolji["bolesne"],
          "prisilne", len(najbolji["prisilne"]))
    for a, b in najbolji["prisilne"]:
        print("prisilna u stablu", a, b, "cz_greska", cz.get((a, b)))
    dubina = najbolji["dubina_svi"]
    print("HOLOGRAM slojevi oko novog svjetla")
    slojevi = {}
    for d in range(max(dubina.values()) + 1):
        sloj = sorted([k for k in dubina if dubina[k] == d],
                      key=lambda x: -zdrav[x])
        slojevi[str(d)] = sloj
        jaki_sloj = [k for k in sloj if zdrav[k] >= 0.5]
        slabi_sloj = [k for k in sloj if zdrav[k] < 0.5]
        print("sloj", d, "kubita", len(sloj),
              "zdravih", len(jaki_sloj), "slabih", len(slabi_sloj))
        print("  zdravi", jaki_sloj)
        print("  slabi ", slabi_sloj)
    zapis = {
        "qp": 1, "seed": SEED, "cip": CIP, "prag_cz": PRAG_CZ,
        "kalibracija_vrijeme": kal["kalibracija_vrijeme"],
        "kalibracija_sha256": kal["sha256"],
        "korjen": najbolji["korjen"],
        "zdravlje_korjena": najbolji["zdravlje_korjena"],
        "uvezano": najbolji["uvezano"],
        "grana_broj": najbolji["grana"],
        "najveca_dubina": najbolji["dubina"],
        "prosjecna_dubina": round(najbolji["prosjecna"], 4),
        "cz_zbir": round(najbolji["cz_zbir"], 6),
        "cz_najveca": najbolji["cz_najveca"],
        "bolesne": najbolji["bolesne"],
        "odrezane": [list(x) for x in odrezane],
        "prisilne_veze": [list(x) for x in prisilne_veze],
        "roditelj": {str(k): v for k, v in sorted(najbolji["roditelj"].items())},
        "dubina": {str(k): v for k, v in sorted(dubina.items())},
        "grane": [list(g) for g in najbolji["grane"]],
        "bolesne_grane": [list(g) for g in najbolji["bolesne_grane"]],
        "slojevi": slojevi,
        "zdravlje": {str(k): v for k, v in sorted(zdrav.items())},
    }
    tekst = json.dumps(zapis, ensure_ascii=False, sort_keys=True)
    zapis["sha256"] = hashlib.sha256(tekst.encode("utf-8")).hexdigest()
    with open("stablo_svjeze.json", "w", encoding="utf-8") as f:
        json.dump(zapis, f, ensure_ascii=False, indent=1, sort_keys=True)
    print("snimljeno stablo_svjeze.json sha256", zapis["sha256"])
    print("nijedan kubit bacen, stoje sami 0, prisilne imenovane")
    print("bez IBM posla, bez RU")
    print("SUM zbir naspram SUMA sustanje, kvacica se ne brise")
    print("qp = 1")

if __name__ == "__main__":
    main()