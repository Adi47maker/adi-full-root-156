# periodni_sistem.py qp=1
# svih 118 elemenata, subatomske cestice proton neutron elektron
# fuzija i fisija, racun, bez 【entity-IBM¦canonical_name=IBM】 posla
import json
import hashlib

SEED = 418

# simbol i maseni broj A priblizno najcesci izotop
ELEMENTI = (
    "H1 He4 Li7 Be9 B11 C12 N14 O16 F19 Ne20 Na23 Mg24 Al27 Si28 P31 S32 "
    "Cl35 Ar40 K39 Ca40 Sc45 Ti48 V51 Cr52 Mn55 Fe56 Co59 Ni58 Cu63 Zn64 "
    "Ga69 Ge74 As75 Se80 Br79 Kr84 Rb85 Sr88 Y89 Zr90 Nb93 Mo96 Tc98 Ru102 "
    "Rh103 Pd106 Ag107 Cd114 In115 Sn120 Sb121 Te130 I127 Xe132 Cs133 Ba138 "
    "La139 Ce140 Pr141 Nd144 Pm145 Sm150 Eu153 Gd158 Tb159 Dy164 Ho165 "
    "Er166 Tm169 Yb174 Lu175 Hf178 Ta181 W184 Re187 Os192 Ir193 Pt195 Au197 "
    "Hg202 Tl205 Pb208 Bi209 Po209 At210 Rn222 Fr223 Ra226 Ac227 Th232 "
    "Pa231 U238 Np237 Pu244 Am243 Cm247 Bk247 Cf251 Es252 Fm257 Md258 "
    "No259 Lr266 Rf267 Db268 Sg269 Bh270 Hs277 Mt278 Ds281 Rg282 Cn285 "
    "Nh286 Fl289 Mc290 Lv293 Ts294 Og294"
).split()

def main():
    print("PERIODNI SISTEM qp=1 seed", SEED)
    print("elemenata", len(ELEMENTI))
    zapis_elem = []
    for i, stavka in enumerate(ELEMENTI, 1):
        simbol = "".join(s for s in stavka if s.isalpha())
        maseni = int("".join(s for s in stavka if s.isdigit()))
        protoni = i
        elektroni = i
        neutroni = maseni - protoni
        zapis_elem.append({
            "z": i, "simbol": simbol, "maseni_broj": maseni,
            "protoni": protoni, "neutroni": neutroni,
            "elektroni": elektroni,
        })
    print("PRVIH 10")
    for e in zapis_elem[:10]:
        print(e["z"], e["simbol"], "protoni", e["protoni"],
              "neutroni", e["neutroni"], "elektroni", e["elektroni"])
    print("NASI ELEMENTI")
    for simbol in ["H", "C", "N", "O", "Fe", "Ca", "Mg", "U"]:
        e = [x for x in zapis_elem if x["simbol"] == simbol][0]
        print(e["z"], e["simbol"], "protoni", e["protoni"],
              "neutroni", e["neutroni"], "elektroni", e["elektroni"],
              "maseni broj", e["maseni_broj"])
    print("ZADNJIH 5")
    for e in zapis_elem[-5:]:
        print(e["z"], e["simbol"], "protoni", e["protoni"],
              "neutroni", e["neutroni"], "elektroni", e["elektroni"])
    ukupno_protona = sum(e["protoni"] for e in zapis_elem)
    ukupno_neutrona = sum(e["neutroni"] for e in zapis_elem)
    print("zbir protona svih 118", ukupno_protona,
          "zbir neutrona", ukupno_neutrona)
    print("FUZIJA laka jezgra se spajaju")
    print("D H-2 protoni 1 neutroni 1")
    print("T H-3 protoni 1 neutroni 2")
    print("D + T -> He-4 + neutron, energija MeV 17.6")
    print("protoni prije", 1 + 1, "poslije", 2 + 0,
          "neutroni prije", 1 + 2, "poslije", 2 + 1,
          "vaga sacuvana", True)
    print("FISIJA tesko jezgro se cijepa")
    print("U-235 + neutron -> Ba-141 + Kr-92 + 3 neutrona")
    print("energija oko MeV 200")
    print("protoni prije", 92, "poslije", 56 + 36,
          "vaga protona sacuvana", 92 == 56 + 36)
    print("maseni prije", 235 + 1, "poslije", 141 + 92 + 3,
          "vaga mase sacuvana", 235 + 1 == 141 + 92 + 3)
    print("STA JOS FALI")
    fali = [
        "izotopi svakog elementa posebno",
        "elektronske ljuske i orbitale",
        "oksidacijska stanja i veze",
        "poluvrijeme raspada radioaktivnih",
        "energija veze po nukleonu kriva",
        "antimaterija i ostale subatomske cestice kvarkovi",
    ]
    for stavka in fali:
        print("fali", stavka)
    zapis = {
        "qp": 1, "seed": SEED,
        "elemenata": len(zapis_elem),
        "elementi": zapis_elem,
        "fuzija": "D + T -> He-4 + neutron 17.6 MeV",
        "fisija": "U-235 + neutron -> Ba-141 + Kr-92 + 3 neutrona 200 MeV",
        "fali": fali,
        "stanje": "RACUN",
    }
    tekst = json.dumps(zapis, ensure_ascii=False, sort_keys=True)
    zapis["sha256"] = hashlib.sha256(tekst.encode("utf-8")).hexdigest()
    with open("periodni_sistem.json", "w", encoding="utf-8") as f:
        json.dump(zapis, f, ensure_ascii=False, indent=1, sort_keys=True)
    print("snimljeno periodni_sistem.json sha256", zapis["sha256"])
    print("bez IBM posla, bez RU")
    print("SUM zbir naspram SUMA sustanje, kvacica se ne brise")
    print("qp = 1")

if __name__ == "__main__":
    main()