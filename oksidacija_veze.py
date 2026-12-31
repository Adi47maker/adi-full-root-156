# oksidacija_veze.py qp=1
# oksidacijska stanja, vrste veza, vaga naboja 0
# ispravka ATP ugljik prosjecno +1
import json
import hashlib

STANJA = {
"H": [-1, 1], "Li": [1], "Be": [2], "B": [3],
"C": [-4, -2, 0, 1, 2, 4], "N": [-3, -2, -1, 0, 1, 2, 3, 4, 5],
"O": [-2, -1, 0, 2], "F": [-1], "Na": [1], "Mg": [2],
"Al": [3], "Si": [-4, 4], "P": [-3, 3, 5],
"S": [-2, 0, 2, 4, 6], "Cl": [-1, 1, 3, 5, 7],
"K": [1], "Ca": [2], "Cr": [2, 3, 6], "Mn": [2, 4, 7],
"Fe": [2, 3, 6], "Co": [2, 3], "Ni": [2, 3],
"Cu": [1, 2], "Zn": [2], "Br": [-1, 1, 5],
"Ag": [1], "I": [-1, 1, 5, 7], "Ba": [2],
"Au": [1, 3], "Hg": [1, 2], "Pb": [2, 4],
"U": [3, 4, 5, 6],
}

VEZE = {
"ionska": "metal daje elektron, nemetal prima, NaCl CaCl2",
"kovalentna": "dijele elektrone, H2O CO2 CH4",
"polarna kovalentna": "dijele nejednako, O vuce jace, H2O",
"metalna": "more elektrona, Fe Cu Au",
"vodikova": "H uz O N F privlaci susjeda, voda led DNK",
"van der Waals": "slabo privlacenje, plemeniti gasovi",
}

MOLEKULE = [
    ("H2O voda", [("H", 1, 2), ("O", -2, 1)]),
    ("CO2", [("C", 4, 1), ("O", -2, 2)]),
    ("CH4 metan", [("C", -4, 1), ("H", 1, 4)]),
    ("NH3 amonijak", [("N", -3, 1), ("H", 1, 3)]),
    ("NaCl so", [("Na", 1, 1), ("Cl", -1, 1)]),
    ("CaCl2", [("Ca", 2, 1), ("Cl", -1, 2)]),
    ("Fe2O3 hrdja", [("Fe", 3, 2), ("O", -2, 3)]),
    ("FeO", [("Fe", 2, 1), ("O", -2, 1)]),
    ("CuSO4", [("Cu", 2, 1), ("S", 6, 1), ("O", -2, 4)]),
    ("H2SO4", [("H", 1, 2), ("S", 6, 1), ("O", -2, 4)]),
    ("HNO3", [("H", 1, 1), ("N", 5, 1), ("O", -2, 3)]),
    ("glukoza C6H12O6", [("C", 0, 6), ("H", 1, 12), ("O", -2, 6)]),
    ("ATP C10H16N5O13P3", [("C", 1, 10), ("H", 1, 16),
     ("N", -3, 5), ("O", -2, 13), ("P", 5, 3)]),
]

def main():
    print("OKSIDACIJA VEZE qp=1")
    print("elemenata sa stanjima", len(STANJA))
    for simbol in ["H","C","N","O","Na","Mg","P","S","Cl",
                   "Ca","Fe","Cu","Zn","Au","U"]:
        print(simbol, "stanja", STANJA[simbol])
    print("VRSTE VEZA", len(VEZE))
    for ime, opis in VEZE.items():
        print("veza", ime, opis)
    print("MOLEKULE VAGA NABOJA")
    rezultati = {}
    for ime, dijelovi in MOLEKULE:
        zbir = sum(stanje * broj for _, stanje, broj in dijelovi)
        for simbol, stanje, broj in dijelovi:
            assert stanje in STANJA[simbol], ime + " stanje ne postoji"
        print(ime, "zbir naboja", zbir, "vaga 0", zbir == 0)
        assert zbir == 0, ime + " vaga nije 0"
        rezultati[ime] = {"dijelovi": dijelovi, "zbir": zbir}
    print("sve molekule vaga 0 True", len(rezultati))
    zapis = {"qp": 1, "stanja": STANJA, "veze": VEZE,
             "molekule": rezultati,
             "fali_jos": ["izotopi i poluvrijeme raspada",
                          "energija veze po nukleonu",
                          "antimaterija i kvarkovi",
                          "stanja svih 118"]}
    tekst = json.dumps(zapis, ensure_ascii=False, sort_keys=True)
    zapis["sha256"] = hashlib.sha256(tekst.encode("utf-8")).hexdigest()
    with open("oksidacija_veze.json", "w", encoding="utf-8") as f:
        json.dump(zapis, f, ensure_ascii=False, indent=1, sort_keys=True)
    print("snimljeno oksidacija_veze.json sha256", zapis["sha256"])
    print("fali jos", zapis["fali_jos"])
    print("bez IBM posla, bez RU")
    print("SUM zbir naspram SUMA sustanje, kvacica se ne brise")
    print("qp = 1")

if __name__ == "__main__":
    main()