# energija_veze.py qp=1
# energija veze po nukleonu, vrh Ni-62 Fe-56
# fuzija uzbrdo do vrha, fisija nizbrdo sa urana
import json
import hashlib

# ime, maseni broj, MeV po nukleonu
PODACI = [
    ("H-1", 1, 0.0),
    ("H-2 deuterij", 2, 1.112),
    ("H-3 tricij", 3, 2.827),
    ("He-3", 3, 2.573),
    ("He-4", 4, 7.074),
    ("Li-6", 6, 5.332),
    ("Li-7", 7, 5.606),
    ("Be-9", 9, 6.463),
    ("B-11", 11, 6.928),
    ("C-12", 12, 7.680),
    ("N-14", 14, 7.476),
    ("O-16", 16, 7.976),
    ("Ne-20", 20, 8.032),
    ("Mg-24", 24, 8.261),
    ("Si-28", 28, 8.448),
    ("S-32", 32, 8.493),
    ("Ca-40", 40, 8.551),
    ("Ti-48", 48, 8.723),
    ("Cr-52", 52, 8.776),
    ("Fe-54", 54, 8.736),
    ("Fe-56", 56, 8.790),
    ("Fe-58", 58, 8.792),
    ("Ni-58", 58, 8.732),
    ("Ni-60", 60, 8.781),
    ("Ni-62", 62, 8.795),
    ("Cu-63", 63, 8.752),
    ("Zn-64", 64, 8.736),
    ("Kr-84", 84, 8.717),
    ("Mo-98", 98, 8.634),
    ("Sn-120", 120, 8.505),
    ("Xe-132", 132, 8.431),
    ("Ba-138", 138, 8.393),
    ("Ce-140", 140, 8.376),
    ("Pb-208", 208, 7.867),
    ("U-235", 235, 7.591),
    ("U-238", 238, 7.570),
]

def ukupna(maseni, po_nukleonu):
    return maseni * po_nukleonu

def main():
    print("ENERGIJA VEZE qp=1")
    print("jezgara", len(PODACI))
    for ime, maseni, po in PODACI:
        print(ime, "maseni", maseni, "MeV po nukleonu", po,
              "ukupna MeV", round(ukupna(maseni, po), 2))
    vrh = max(PODACI, key=lambda x: x[2])
    print("VRH", vrh[0], vrh[2], "MeV po nukleonu")
    sortirano = sorted(PODACI, key=lambda x: x[2], reverse=True)
    print("PRVIH 5")
    for ime, maseni, po in sortirano[:5]:
        print("vrh red", ime, po)
    rjecnik = {ime: (maseni, po) for ime, maseni, po in PODACI}
    print("FUZIJA D T U He-4")
    prije = ukupna(2, rjecnik["H-2 deuterij"][1]) + ukupna(3, rjecnik["H-3 tricij"][1])
    poslije = ukupna(4, rjecnik["He-4"][1])
    print("prije MeV", round(prije, 2), "poslije MeV", round(poslije, 2),
          "oslobadja MeV", round(poslije - prije, 2))
    print("zvijezda H u He-4 po nukleonu 0 u 7.074")
    print("FISija U-235 u sredinu krive")
    u235 = ukupna(235, rjecnik["U-235"][1])
    sredina_po = 8.4
    sredina = 235 * sredina_po
    print("U-235 ukupna MeV", round(u235, 2),
          "fragmenti oko", round(sredina, 2),
          "oslobadja oko MeV", round(sredina - u235, 2))
    print("ZELJEZO KRAJ ZVIJEZDE")
    print("Fe-56", rjecnik["Fe-56"][1],
          "fuzija dalje trosi energiju, ne daje")
    print("supernova pravi teze od zeljeza")
    zapis = {"qp": 1,
             "podaci": [{"ime": i, "maseni": m, "mev_po_nukleonu": p}
                        for i, m, p in PODACI],
             "vrh": {"ime": vrh[0], "mev_po_nukleonu": vrh[2]},
             "fuzija_dt_mev": round(poslije - prije, 2),
             "fisija_u235_mev_okvirno": round(sredina - u235, 2),
             "fali_jos": ["antimaterija i kvarkovi",
                          "stanja svih 118",
                          "lanci raspada U-238 do Pb-206",
                          "masa defekt E mc2 racun"]}
    tekst = json.dumps(zapis, ensure_ascii=False, sort_keys=True)
    zapis["sha256"] = hashlib.sha256(tekst.encode("utf-8")).hexdigest()
    with open("energija_veze.json", "w", encoding="utf-8") as f:
        json.dump(zapis, f, ensure_ascii=False, indent=1, sort_keys=True)
    print("snimljeno energija_veze.json sha256", zapis["sha256"])
    print("fali jos", zapis["fali_jos"])
    print("bez IBM posla, bez RU")
    print("SUM zbir naspram SUMA sustanje, kvacica se ne brise")
    print("qp = 1")

if __name__ == "__main__":
    main()