# lanci_235_232.py qp=1
# lanci U-235 do Pb-207 i Th-232 do Pb-208
import json
import hashlib

LANAC_235 = [
    ("U-235", 92, 235, "704 miliona godina", "alfa"),
    ("Th-231", 90, 231, "25.52 sata", "beta minus"),
    ("Pa-231", 91, 231, "32760 godina", "alfa"),
    ("Ac-227", 89, 227, "21.772 godine", "beta minus"),
    ("Th-227", 90, 227, "18.68 dana", "alfa"),
    ("Ra-223", 88, 223, "11.43 dana", "alfa"),
    ("Rn-219", 86, 219, "3.96 sekundi", "alfa"),
    ("Po-215", 84, 215, "1.78 milisekundi", "alfa"),
    ("Pb-211", 82, 211, "36.1 minuta", "beta minus"),
    ("Bi-211", 83, 211, "2.14 minuta", "alfa"),
    ("Tl-207", 81, 207, "4.77 minuta", "beta minus"),
    ("Pb-207", 82, 207, "stabilan", "kraj"),
]

LANAC_232 = [
    ("Th-232", 90, 232, "14.05 milijardi godina", "alfa"),
    ("Ra-228", 88, 228, "5.75 godina", "beta minus"),
    ("Ac-228", 89, 228, "6.15 sati", "beta minus"),
    ("Th-228", 90, 228, "1.9116 godina", "alfa"),
    ("Ra-224", 88, 224, "3.6319 dana", "alfa"),
    ("Rn-220", 86, 220, "55.6 sekundi", "alfa"),
    ("Po-216", 84, 216, "0.145 sekundi", "alfa"),
    ("Pb-212", 82, 212, "10.64 sati", "beta minus"),
    ("Bi-212", 83, 212, "60.55 minuta", "beta minus"),
    ("Po-212", 84, 212, "299 nanosekundi", "alfa"),
    ("Pb-208", 82, 208, "stabilan", "kraj"),
]

def provjeri_lanac(ime_lanca, lanac):
    print("LANAC", ime_lanca, "koraka", len(lanac))
    alfa = 0
    beta = 0
    for i in range(len(lanac)):
        ime, protoni, maseni, poluvrijeme, raspad = lanac[i]
        print(i + 1, ime, "protoni", protoni,
              "neutroni", maseni - protoni, "maseni", maseni,
              "poluvrijeme", poluvrijeme, "raspad", raspad)
        if i + 1 < len(lanac):
            sljedeci = lanac[i + 1]
            razlika_p = sljedeci[1] - protoni
            razlika_m = sljedeci[2] - maseni
            if raspad == "alfa":
                alfa += 1
                assert razlika_p == -2 and razlika_m == -4, ime
            elif raspad == "beta minus":
                beta += 1
                assert razlika_p == 1 and razlika_m == 0, ime
            print("  prema", sljedeci[0],
                  "protoni razlika", razlika_p,
                  "maseni razlika", razlika_m)
    pocetak = lanac[0]
    kraj = lanac[-1]
    racun_p = pocetak[1] - 2 * alfa + beta
    racun_m = pocetak[2] - 4 * alfa
    print(ime_lanca, "alfa", alfa, "beta", beta,
          "ukupno", alfa + beta)
    print("vaga protoni", pocetak[1], "- 2 x", alfa, "+", beta,
          "=", racun_p, "kraj", kraj[1], racun_p == kraj[1])
    print("vaga maseni", pocetak[2], "- 4 x", alfa,
          "=", racun_m, "kraj", kraj[2], racun_m == kraj[2])
    assert racun_p == kraj[1] and racun_m == kraj[2]
    return {"alfa": alfa, "beta": beta,
            "pocetak": pocetak[0], "kraj": kraj[0]}

def main():
    print("LANCI 235 232 qp=1")
    r235 = provjeri_lanac("U-235 do Pb-207", LANAC_235)
    assert r235["alfa"] == 7 and r235["beta"] == 4
    print("U-235 7 alfa 4 beta vaga True")
    r232 = provjeri_lanac("Th-232 do Pb-208", LANAC_232)
    assert r232["alfa"] == 6 and r232["beta"] == 4
    print("Th-232 6 alfa 4 beta vaga True")
    print("TRI PRIRODNA LANCA")
    print("U-238 8 alfa 6 beta do Pb-206")
    print("U-235 7 alfa 4 beta do Pb-207")
    print("Th-232 6 alfa 4 beta do Pb-208")
    print("sva tri kraja olovo protoni 82 stabilan")
    zapis = {"qp": 1,
             "lanac_235": [{"ime": i, "protoni": p, "maseni": m,
                            "poluvrijeme": pv, "raspad": r}
                           for i, p, m, pv, r in LANAC_235],
             "lanac_232": [{"ime": i, "protoni": p, "maseni": m,
                            "poluvrijeme": pv, "raspad": r}
                           for i, p, m, pv, r in LANAC_232],
             "rezultat_235": r235, "rezultat_232": r232,
             "fali_jos": ["stanja svih 118",
                          "standardni model cijela tabela",
                          "skala vremena od Plancka do svemira",
                          "skala duzine od Plancka do svemira"]}
    tekst = json.dumps(zapis, ensure_ascii=False, sort_keys=True)
    zapis["sha256"] = hashlib.sha256(tekst.encode("utf-8")).hexdigest()
    with open("lanci_235_232.json", "w", encoding="utf-8") as f:
        json.dump(zapis, f, ensure_ascii=False, indent=1, sort_keys=True)
    print("snimljeno lanci_235_232.json sha256", zapis["sha256"])
    print("fali jos", zapis["fali_jos"])
    print("bez IBM posla, bez RU")
    print("SUM zbir naspram SUMA sustanje, kvacica se ne brise")
    print("qp = 1")

if __name__ == "__main__":
    main()