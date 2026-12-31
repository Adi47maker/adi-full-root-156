# relativnost_gama.py qp=1
# gama, vrijeme, duzina, energija, mion
import json
import hashlib
import math

C = 299792458
MASA_PROTONA_KG = 1.67262192e-27
MASA_PROTONA_MEV = 938.272

UDJELI = [0.0, 0.1, 0.5, 0.8, 0.9, 0.99, 0.999, 0.9999]

def gama(udio):
    return 1 / math.sqrt(1 - udio * udio)

def main():
    print("RELATIVNOST GAMA qp=1")
    print("c m/s", C)
    rezultati = []
    for udio in UDJELI:
        g = gama(udio)
        brzina = udio * C
        vrijeme = 1 / g
        duzina = 1 / g
        energija_ukupna_mev = g * MASA_PROTONA_MEV
        energija_kineticka_mev = (g - 1) * MASA_PROTONA_MEV
        print("udio c", udio, "brzina m/s", round(brzina),
              "gama", round(g, 4),
              "vrijeme faktor", round(vrijeme, 4),
              "duzina faktor", round(duzina, 4),
              "proton ukupna MeV", round(energija_ukupna_mev, 2),
              "kineticka MeV", round(energija_kineticka_mev, 2))
        rezultati.append({"udio_c": udio, "brzina_m_s": brzina,
                          "gama": g, "vrijeme_faktor": vrijeme,
                          "duzina_faktor": duzina,
                          "proton_ukupna_mev": energija_ukupna_mev,
                          "proton_kineticka_mev": energija_kineticka_mev})
    print("E mc2 proton u mirovanju MeV", MASA_PROTONA_MEV)
    print("E mc2 proton dzul", MASA_PROTONA_KG * C * C)
    print("MION")
    print("mion zivot mirovanje mikrosekunde 2.197")
    print("brzina 0.998 c gama", round(gama(0.998), 2))
    zivot_lab = 2.197 * gama(0.998)
    print("zivot u laboratoriji mikrosekunde", round(zivot_lab, 2))
    put_bez = 0.998 * C * 2.197e-6
    put_sa = 0.998 * C * zivot_lab * 1e-6
    print("put bez relativnosti metara", round(put_bez))
    print("put sa relativnosti metara", round(put_sa))
    print("mion nastaje oko 15 km visine, stize do Zemlje")
    print("GPS SATELITI")
    print("satovi gore idu brze gravitacija, sporije brzina")
    print("neto oko 38 mikrosekundi dnevno, ispravlja se")
    print("bez ispravke greska kilometri dnevno")
    zapis = {"qp": 1, "c": C, "rezultati": rezultati,
             "mion_gama_0998": gama(0.998),
             "fali_jos": ["stanja svih 118",
                          "kvantno racunanje kubit kapije",
                          "DNK kod i proteini",
                          "entropija i strelica vremena"]}
    tekst = json.dumps(zapis, ensure_ascii=False, sort_keys=True)
    zapis["sha256"] = hashlib.sha256(tekst.encode("utf-8")).hexdigest()
    with open("relativnost_gama.json", "w", encoding="utf-8") as f:
        json.dump(zapis, f, ensure_ascii=False, indent=1, sort_keys=True)
    print("snimljeno relativnost_gama.json sha256", zapis["sha256"])
    print("fali jos", zapis["fali_jos"])
    print("bez posla, bez RU")
    print("SUM zbir naspram SUMA sustanje, kvacica se ne brise")
    print("qp = 1")

if __name__ == "__main__":
    main()