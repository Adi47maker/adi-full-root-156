# stanja_118.py qp=1
# stanja svih 118 na 25 C, gas tecnost cvrsto
import json
import hashlib

SIMBOLI = ("H He Li Be B C N O F Ne Na Mg Al Si P S Cl Ar "
           "K Ca Sc Ti V Cr Mn Fe Co Ni Cu Zn Ga Ge As Se Br Kr "
           "Rb Sr Y Zr Nb Mo Tc Ru Rh Pd Ag Cd In Sn Sb Te I Xe "
           "Cs Ba La Ce Pr Nd Pm Sm Eu Gd Tb Dy Ho Er Tm Yb Lu "
           "Hf Ta W Re Os Ir Pt Au Hg Tl Pb Bi Po At Rn "
           "Fr Ra Ac Th Pa U Np Pu Am Cm Bk Cf Es Fm Md No Lr "
           "Rf Db Sg Bh Hs Mt Ds Rg Cn Nh Fl Mc Lv Ts Og").split()

GAS = ["H", "He", "N", "O", "F", "Ne", "Cl", "Ar", "Kr", "Xe", "Rn"]
TECNOST = ["Br", "Hg"]

# simbol, topljenje C, kljucanje C
TACKE = [
    ("He", -272.2, -268.9),
    ("H", -259.2, -252.9),
    ("N", -210.0, -195.8),
    ("O", -218.8, -183.0),
    ("Hg", -38.83, 356.7),
    ("Br", -7.2, 58.8),
    ("Cs", 28.4, 671),
    ("Ga", 29.8, 2204),
    ("Na", 97.8, 883),
    ("S", 115.2, 444.6),
    ("I", 113.7, 184.3),
    ("Pb", 327.5, 1749),
    ("Al", 660.3, 2519),
    ("Ag", 961.8, 2162),
    ("Au", 1064.2, 2856),
    ("Cu", 1084.6, 2562),
    ("Fe", 1538, 2861),
    ("Si", 1414, 3265),
    ("W", 3422, 5555),
    ("C", 3550, 4027),
]

def stanje(simbol):
    if simbol in GAS:
        return "gas"
    if simbol in TECNOST:
        return "tecnost"
    return "cvrsto"

def main():
    print("STANJA 118 qp=1")
    print("elemenata", len(SIMBOLI))
    assert len(SIMBOLI) == 118
    assert len(set(SIMBOLI)) == 118
    brojanje = {"gas": 0, "tecnost": 0, "cvrsto": 0}
    rezultati = []
    for broj, simbol in enumerate(SIMBOLI, start=1):
        s = stanje(simbol)
        brojanje[s] += 1
        rezultati.append({"broj": broj, "simbol": simbol,
                          "stanje_25C": s})
    print("gas", brojanje["gas"], GAS)
    print("tecnost", brojanje["tecnost"], TECNOST)
    print("cvrsto", brojanje["cvrsto"])
    print("zbir", sum(brojanje.values()))
    assert brojanje == {"gas": 11, "tecnost": 2, "cvrsto": 105}
    print("TACKE TOPLJENJE KLJUCANJE C")
    for simbol, topljenje, kljucanje in TACKE:
        raspon = kljucanje - topljenje
        print(simbol, "topljenje", topljenje,
              "kljucanje", kljucanje,
              "tecni raspon", round(raspon, 1),
              "stanje 25C", stanje(simbol))
    print("ZASTO SAMO DVA TECNA")
    print("Hg slaba veza medju atomima, relativnost 6s elektroni")
    print("Br molekula Br2 slabe sile medju molekulama")
    print("Cs topi 28.4 i Ga 29.8, skoro tecni u ruci")
    print("W najvise topljenje metala 3422 C")
    print("C sublimira, grafit dijamant visoko")
    print("gasovi slabe sile, atomi ili male molekule")
    print("plemeniti gasovi puna ljuska, ne veze se")
    zapis = {"qp": 1, "brojanje": brojanje,
             "elementi": rezultati,
             "tacke": [{"simbol": s, "topljenje_c": t,
                        "kljucanje_c": k} for s, t, k in TACKE],
             "fali_jos": ["DNK kod i proteini",
                          "entropija i strelica vremena"]}
    tekst = json.dumps(zapis, ensure_ascii=False, sort_keys=True)
    zapis["sha256"] = hashlib.sha256(tekst.encode("utf-8")).hexdigest()
    with open("stanja_118.json", "w", encoding="utf-8") as f:
        json.dump(zapis, f, ensure_ascii=False, indent=1, sort_keys=True)
    print("snimljeno stanja_118.json sha256", zapis["sha256"])
    print("fali jos", zapis["fali_jos"])
    print("bez posla, bez RU")
    print("SUM zbir naspram SUMA sustanje, kvacica se ne brise")
    print("qp = 1")

if __name__ == "__main__":
    main()