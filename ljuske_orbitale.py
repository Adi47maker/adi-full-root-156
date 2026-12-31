# ljuske_orbitale.py qp=1
# elektronske ljuske i orbitale svih 118
# Aufbau red, Hund pravilo, izuzeci imenovani
import json
import hashlib

SIMBOLI = ["H","He","Li","Be","B","C","N","O","F","Ne",
"Na","Mg","Al","Si","P","S","Cl","Ar","K","Ca",
"Sc","Ti","V","Cr","Mn","Fe","Co","Ni","Cu","Zn",
"Ga","Ge","As","Se","Br","Kr","Rb","Sr","Y","Zr",
"Nb","Mo","Tc","Ru","Rh","Pd","Ag","Cd","In","Sn",
"Sb","Te","I","Xe","Cs","Ba","La","Ce","Pr","Nd",
"Pm","Sm","Eu","Gd","Tb","Dy","Ho","Er","Tm","Yb",
"Lu","Hf","Ta","W","Re","Os","Ir","Pt","Au","Hg",
"Tl","Pb","Bi","Po","At","Rn","Fr","Ra","Ac","Th",
"Pa","U","Np","Pu","Am","Cm","Bk","Cf","Es","Fm",
"Md","No","Lr","Rf","Db","Sg","Bh","Hs","Mt","Ds",
"Rg","Cn","Nh","Fl","Mc","Lv","Ts","Og"]

RED = [("1s",2),("2s",2),("2p",6),("3s",2),("3p",6),
("4s",2),("3d",10),("4p",6),("5s",2),("4d",10),
("5p",6),("6s",2),("4f",14),("5d",10),("6p",6),
("7s",2),("5f",14),("6d",10),("7p",6)]

IZUZECI = {
24: "Cr 4s1 3d5 umjesto 4s2 3d4",
29: "Cu 4s1 3d10 umjesto 4s2 3d9",
41: "Nb 5s1 4d4", 42: "Mo 5s1 4d5",
44: "Ru 5s1 4d7", 45: "Rh 5s1 4d8",
46: "Pd 4d10 bez 5s", 47: "Ag 5s1 4d10",
57: "La 5d1 bez 4f", 58: "Ce 4f1 5d1",
64: "Gd 4f7 5d1", 78: "Pt 6s1 5d9",
79: "Au 6s1 5d10", 89: "Ac 6d1 bez 5f",
90: "Th 6d2 bez 5f", 91: "Pa 5f2 6d1",
92: "U 5f3 6d1", 93: "Np 5f4 6d1",
96: "Cm 5f7 6d1",
}

def konfiguracija(z):
    ostalo = z
    dijelovi = []
    for orbitala, kapacitet in RED:
        if ostalo <= 0:
            break
        uzmi = min(kapacitet, ostalo)
        dijelovi.append((orbitala, uzmi))
        ostalo -= uzmi
    return dijelovi

def ljuske(dijelovi):
    zbir = {}
    for orbitala, broj in dijelovi:
        n = int(orbitala[0])
        zbir[n] = zbir.get(n, 0) + broj
    return [zbir.get(n, 0) for n in range(1, max(zbir) + 1)]

def nespareni(dijelovi):
    ukupno = 0
    for orbitala, broj in dijelovi:
        tip = orbitala[1]
        mjesta = {"s": 1, "p": 3, "d": 5, "f": 7}[tip]
        if broj <= mjesta:
            ukupno += broj
        else:
            ukupno += 2 * mjesta - broj
    return ukupno

def main():
    print("LJUSKE ORBITALE qp=1")
    print("elemenata", len(SIMBOLI))
    assert len(SIMBOLI) == 118
    elementi = {}
    for z, simbol in enumerate(SIMBOLI, start=1):
        dijelovi = konfiguracija(z)
        zbir = sum(b for _, b in dijelovi)
        assert zbir == z, simbol + " elektrona nije z"
        lj = ljuske(dijelovi)
        elementi[simbol] = {
            "z": z,
            "konfiguracija": " ".join(o + str(b) for o, b in dijelovi),
            "ljuske": lj,
            "valentni": lj[-1],
            "nespareni_hund": nespareni(dijelovi),
            "izuzetak": IZUZECI.get(z, ""),
        }
    for simbol in ["H","C","N","O","Na","Mg","P","S","Cl","K","Ca","Fe","Cu","Zn","I","Au","U","Og"]:
        e = elementi[simbol]
        print(simbol, "z", e["z"], e["konfiguracija"],
              "ljuske", e["ljuske"], "valentni", e["valentni"],
              "nespareni", e["nespareni_hund"], e["izuzetak"])
    print("IZUZECI OD AUFBAU REDA", len(IZUZECI))
    for z in sorted(IZUZECI):
        print("izuzetak", z, IZUZECI[z])
    plemeniti = ["He","Ne","Ar","Kr","Xe","Rn","Og"]
    for simbol in plemeniti:
        e = elementi[simbol]
        print("plemeniti", simbol, "ljuske", e["ljuske"],
              "valentni", e["valentni"])
    zapis = {"qp": 1, "elemenata": 118,
             "elementi": elementi,
             "izuzeci": {str(k): v for k, v in IZUZECI.items()},
             "fali_jos": ["oksidacijska stanja i veze",
                          "izotopi i poluvrijeme raspada",
                          "energija veze po nukleonu",
                          "antimaterija i kvarkovi"]}
    tekst = json.dumps(zapis, ensure_ascii=False, sort_keys=True)
    zapis["sha256"] = hashlib.sha256(tekst.encode("utf-8")).hexdigest()
    with open("ljuske_orbitale.json", "w", encoding="utf-8") as f:
        json.dump(zapis, f, ensure_ascii=False, indent=1, sort_keys=True)
    print("snimljeno ljuske_orbitale.json sha256", zapis["sha256"])
    print("fali jos", zapis["fali_jos"])
    print("bez IBM posla, bez RU")
    print("SUM zbir naspram SUMA sustanje, kvacica se ne brise")
    print("qp = 1")

if __name__ == "__main__":
    main()