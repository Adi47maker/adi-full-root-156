# skala_brzine.py qp=1
# skala brzine m/s logaritam, svjetlost granica
import json
import hashlib
import math

C = 299792458

BRZINE = [
    ("kontinent ploca", 3e-10),
    ("kosa raste", 4e-9),
    ("puz", 0.001),
    ("covjek hod", 1.4),
    ("covjek trk sprint", 10.44),
    ("auto autoput", 36),
    ("gepard", 29),
    ("avion putnicki", 250),
    ("zvuk u zraku", 343),
    ("metak puska", 900),
    ("zvuk u vodi", 1480),
    ("Zemlja rotacija ekvator", 465),
    ("stanica svemirska orbita", 7660),
    ("bijeg sa Zemlje", 11186),
    ("Zemlja oko Sunca", 29780),
    ("Sunce oko galaksije", 230000),
    ("galaksija prema Andromedi", 110000),
    ("elektron u atomu okvirno", 2187691),
    ("svjetlost u vodi", 225000000),
    ("svjetlost u vakuumu c", C),
    ("gravitacijski valovi", C),
]

def main():
    print("SKALA BRZINE qp=1")
    print("tacaka", len(BRZINE))
    print("c m/s", C)
    sortirano = sorted(BRZINE, key=lambda x: x[1])
    rezultati = []
    for ime, brzina in sortirano:
        log = math.log10(brzina)
        udio_c = brzina / C
        kmh = brzina * 3.6
        print(ime, "m/s", brzina, "km/h", round(kmh, 4),
              "log10", round(log, 2), "udio c", udio_c)
        rezultati.append({"ime": ime, "m_s": brzina,
                          "km_h": kmh, "log10": log,
                          "udio_c": udio_c})
    raspon = math.log10(sortirano[-1][1] / sortirano[0][1])
    print("raspon redova", round(raspon, 2))
    print("zvuk prema svjetlosti puta sporije",
          round(C / 343))
    print("Zemlja oko Sunca udio c posto",
          29780 / C * 100)
    print("svjetlost oko Zemlje u sekundi puta",
          round(C / 40075000, 2))
    print("ZASTO NE BRZE OD c")
    print("masa raste energija raste bez granice pri c")
    print("foton masa 0 zato ide c")
    print("vrijeme se usporava blizu c, dilatacija")
    print("duzina se skracuje blizu c, kontrakcija")
    for udio in [0.5, 0.9, 0.99, 0.999]:
        gama = 1 / math.sqrt(1 - udio * udio)
        print("brzina udio c", udio, "gama", round(gama, 3))
    zapis = {"qp": 1, "c": C, "brzine": rezultati,
             "raspon_redova": raspon,
             "fali_jos": ["stanja svih 118",
                          "crne rupe horizont i Hawking",
                          "evolucija covjeka linija",
                          "relativnost E mc2 gama racun"]}
    tekst = json.dumps(zapis, ensure_ascii=False, sort_keys=True)
    zapis["sha256"] = hashlib.sha256(tekst.encode("utf-8")).hexdigest()
    with open("skala_brzine.json", "w", encoding="utf-8") as f:
        json.dump(zapis, f, ensure_ascii=False, indent=1, sort_keys=True)
    print("snimljeno skala_brzine.json sha256", zapis["sha256"])
    print("fali jos", zapis["fali_jos"])
    print("bez posla, bez RU")
    print("SUM zbir naspram SUMA sustanje, kvacica se ne brise")
    print("qp = 1")

if __name__ == "__main__":
    main()