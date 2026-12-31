# lanac_raspada.py qp=1
# lanac U-238 do Pb-206, alfa beta vaga
import json
import hashlib

# ime, protoni, maseni, poluvrijeme, raspad prema sljedecem
LANAC = [
    ("U-238", 92, 238, "4.468 milijardi godina", "alfa"),
    ("Th-234", 90, 234, "24.10 dana", "beta minus"),
    ("Pa-234m", 91, 234, "1.17 minuta", "beta minus"),
    ("U-234", 92, 234, "245500 godina", "alfa"),
    ("Th-230", 90, 230, "75380 godina", "alfa"),
    ("Ra-226", 88, 226, "1600 godina", "alfa"),
    ("Rn-222", 86, 222, "3.8235 dana", "alfa"),
    ("Po-218", 84, 218, "3.10 minuta", "alfa"),
    ("Pb-214", 82, 214, "26.8 minuta", "beta minus"),
    ("Bi-214", 83, 214, "19.9 minuta", "beta minus"),
    ("Po-214", 84, 214, "164 mikrosekunde", "alfa"),
    ("Pb-210", 82, 210, "22.3 godine", "beta minus"),
    ("Bi-210", 83, 210, "5.012 dana", "beta minus"),
    ("Po-210", 84, 210, "138.376 dana", "alfa"),
    ("Pb-206", 82, 206, "stabilan", "kraj"),
]

def main():
    print("LANAC RASPADA U-238 qp=1")
    print("koraka u lancu", len(LANAC))
    alfa = 0
    beta = 0
    for i in range(len(LANAC)):
        ime, protoni, maseni, poluvrijeme, raspad = LANAC[i]
        neutroni = maseni - protoni
        print(i + 1, ime, "protoni", protoni,
              "neutroni", neutroni, "maseni", maseni,
              "poluvrijeme", poluvrijeme, "raspad", raspad)
        if i + 1 < len(LANAC):
            sljedeci = LANAC[i + 1]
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
    print("alfa raspada", alfa, "beta raspada", beta)
    print("ukupno raspada", alfa + beta)
    pocetak = LANAC[0]
    kraj = LANAC[-1]
    print("pocetak", pocetak[0], pocetak[1], pocetak[2])
    print("kraj", kraj[0], kraj[1], kraj[2])
    racun_p = pocetak[1] - 2 * alfa + beta
    racun_m = pocetak[2] - 4 * alfa
    print("vaga protoni", pocetak[1], "- 2 x", alfa, "+", beta,
          "=", racun_p, "kraj protoni", kraj[1], racun_p == kraj[1])
    print("vaga maseni", pocetak[2], "- 4 x", alfa,
          "=", racun_m, "kraj maseni", kraj[2], racun_m == kraj[2])
    assert alfa == 8 and beta == 6
    assert racun_p == 82 and racun_m == 206
    print("8 alfa 6 beta vaga True")
    print("RADON Rn-222 gas iz zemlje, poluvrijeme 3.8235 dana")
    print("Ra-226 radij, Po-210 polonij, Pb-206 stabilno olovo")
    zapis = {"qp": 1,
             "lanac": [{"ime": i, "protoni": p, "maseni": m,
                        "poluvrijeme": pv, "raspad": r}
                       for i, p, m, pv, r in LANAC],
             "alfa": alfa, "beta": beta,
             "fali_jos": ["stanja svih 118",
                          "standardni model cijela tabela",
                          "skala vremena od Plancka do svemira",
                          "lanci U-235 i Th-232"]}
    tekst = json.dumps(zapis, ensure_ascii=False, sort_keys=True)
    zapis["sha256"] = hashlib.sha256(tekst.encode("utf-8")).hexdigest()
    with open("lanac_raspada.json", "w", encoding="utf-8") as f:
        json.dump(zapis, f, ensure_ascii=False, indent=1, sort_keys=True)
    print("snimljeno lanac_raspada.json sha256", zapis["sha256"])
    print("fali jos", zapis["fali_jos"])
    print("bez IBM posla, bez RU")
    print("SUM zbir naspram SUMA sustanje, kvacica se ne brise")
    print("qp = 1")

if __name__ == "__main__":
    main()