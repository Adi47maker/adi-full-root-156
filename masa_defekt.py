# masa_defekt.py qp=1
# masa defekt, E mc2, He-4 Fe-56 U-238
import json
import hashlib

C = 299792458
U_KG = 1.66053906660e-27
U_MEV = 931.49410242
EV_DZUL = 1.602176634e-19

MASA = {
    "proton": 1.00727646688,
    "neutron": 1.00866491588,
    "elektron": 0.000548579909,
    "H-1 atom": 1.00782503223,
    "He-4 atom": 4.00260325413,
    "C-12 atom": 12.0,
    "Fe-56 atom": 55.93493633,
    "U-238 atom": 238.05078826,
}

JEZGRA = [
    ("He-4", 2, 2, "He-4 atom"),
    ("C-12", 6, 6, "C-12 atom"),
    ("Fe-56", 26, 30, "Fe-56 atom"),
    ("U-238", 92, 146, "U-238 atom"),
]

def main():
    print("MASA DEFEKT E mc2 qp=1")
    print("c m/s", C)
    print("1 u kg", U_KG, "1 u MeV", U_MEV)
    for ime, masa in MASA.items():
        print(ime, "masa u", masa)
    rezultati = {}
    for ime, protoni, neutroni, atom in JEZGRA:
        dijelovi = protoni * MASA["H-1 atom"] + neutroni * MASA["neutron"]
        stvarna = MASA[atom]
        defekt_u = dijelovi - stvarna
        defekt_mev = defekt_u * U_MEV
        po_nukleonu = defekt_mev / (protoni + neutroni)
        defekt_kg = defekt_u * U_KG
        energija_dzul = defekt_kg * C * C
        print(ime, "dijelovi u", round(dijelovi, 6),
              "stvarna u", stvarna,
              "defekt u", round(defekt_u, 6),
              "defekt MeV", round(defekt_mev, 2),
              "po nukleonu MeV", round(po_nukleonu, 3))
        print(ime, "defekt kg", defekt_kg,
              "energija dzul po jezgri", energija_dzul)
        rezultati[ime] = {
            "protoni": protoni, "neutroni": neutroni,
            "dijelovi_u": dijelovi, "stvarna_u": stvarna,
            "defekt_u": defekt_u, "defekt_mev": defekt_mev,
            "po_nukleonu_mev": po_nukleonu,
            "defekt_kg": defekt_kg,
            "energija_dzul": energija_dzul,
        }
    print("PROVJERA He-4 po nukleonu oko 7.074")
    assert abs(rezultati["He-4"]["po_nukleonu_mev"] - 7.074) < 0.01
    print("He-4 True")
    print("PROVJERA Fe-56 po nukleonu oko 8.790")
    assert abs(rezultati["Fe-56"]["po_nukleonu_mev"] - 8.790) < 0.01
    print("Fe-56 True")
    print("JEDAN GRAM MASE")
    energija_gram = 0.001 * C * C
    print("1 gram u dzulima", energija_gram)
    print("u kWh", energija_gram / 3600000)
    print("SUNCE")
    print("svake sekunde oko 4 miliona tona mase u svjetlost")
    zapis = {"qp": 1, "c": C, "u_kg": U_KG, "u_mev": U_MEV,
             "mase_u": MASA, "jezgra": rezultati,
             "gram_dzul": energija_gram,
             "fali_jos": ["stanja svih 118",
                          "lanci raspada U-238 do Pb-206",
                          "standardni model cijela tabela",
                          "skala vremena od Plancka do svemira"]}
    tekst = json.dumps(zapis, ensure_ascii=False, sort_keys=True)
    zapis["sha256"] = hashlib.sha256(tekst.encode("utf-8")).hexdigest()
    with open("masa_defekt.json", "w", encoding="utf-8") as f:
        json.dump(zapis, f, ensure_ascii=False, indent=1, sort_keys=True)
    print("snimljeno masa_defekt.json sha256", zapis["sha256"])
    print("fali jos", zapis["fali_jos"])
    print("bez IBM posla, bez RU")
    print("SUM zbir naspram SUMA sustanje, kvacica se ne brise")
    print("qp = 1")

if __name__ == "__main__":
    main()