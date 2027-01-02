# skala_temperature.py qp=1
# skala temperature kelvin logaritam
import json
import hashlib
import math

TEMPERATURE = [
    ("najhladnije laboratorija okvirno", 3.8e-11),
    ("kubit hladnjak okvirno", 0.015),
    ("tecni helijum kljucanje", 4.2),
    ("svemirska pozadina CMB", 2.725),
    ("tecni azot kljucanje", 77.36),
    ("suvi led", 194.65),
    ("najhladnije Zemlja Vostok", 184.15),
    ("led topljenje", 273.15),
    ("tijelo covjeka", 310.15),
    ("voda kljucanje", 373.15),
    ("pec rerna", 523.15),
    ("olovo topljenje", 600.61),
    ("aluminij topljenje", 933.47),
    ("lava", 1473.15),
    ("zeljezo topljenje", 1811),
    ("volfram topljenje", 3695),
    ("Sunce povrsina", 5772),
    ("munja kanal", 30000),
    ("fuzija plazma tokamak", 150000000),
    ("Sunce jezgro", 15700000),
    ("supernova jezgro okvirno", 1e11),
    ("neutronska zvijezda mlada", 1e12),
    ("kvark gluon plazma LHC", 5.5e12),
    ("elektroslaba era svemira", 1e15),
    ("Planckova temperatura", 1.416784e32),
]

def main():
    print("SKALA TEMPERATURE qp=1")
    print("tacaka", len(TEMPERATURE))
    print("apsolutna nula 0 K minus 273.15 C, ne dostize se")
    sortirano = sorted(TEMPERATURE, key=lambda x: x[1])
    rezultati = []
    for ime, kelvin in sortirano:
        log = math.log10(kelvin)
        celzijus = kelvin - 273.15
        print(ime, "K", kelvin, "C", round(celzijus, 2),
              "log10", round(log, 2))
        rezultati.append({"ime": ime, "kelvin": kelvin,
                          "celzijus": celzijus, "log10": log})
    raspon = math.log10(sortirano[-1][1] / sortirano[0][1])
    print("raspon redova", round(raspon, 2))
    print("kubit prema CMB puta hladnije",
          round(2.725 / 0.015, 2))
    print("tijelo prema CMB puta toplije",
          round(310.15 / 2.725, 2))
    print("Sunce jezgro prema povrsini puta",
          round(15700000 / 5772, 2))
    print("tokamak prema Sunce jezgro puta",
          round(150000000 / 15700000, 2))
    zapis = {"qp": 1, "temperature": rezultati,
             "raspon_redova": raspon,
             "fali_jos": ["stanja svih 118",
                          "veliki prasak vremenska linija",
                          "skala pritiska i gustine",
                          "zivot zvijezde od oblaka do ostatka"]}
    tekst = json.dumps(zapis, ensure_ascii=False, sort_keys=True)
    zapis["sha256"] = hashlib.sha256(tekst.encode("utf-8")).hexdigest()
    with open("skala_temperature.json", "w", encoding="utf-8") as f:
        json.dump(zapis, f, ensure_ascii=False, indent=1, sort_keys=True)
    print("snimljeno skala_temperature.json sha256", zapis["sha256"])
    print("fali jos", zapis["fali_jos"])
    print("bez posla, bez RU")
    print("SUM zbir naspram SUMA sustanje, kvacica se ne brise")
    print("qp = 1")

if __name__ == "__main__":
    main()