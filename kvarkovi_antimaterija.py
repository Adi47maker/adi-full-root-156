# kvarkovi_antimaterija.py qp=1
# kvarkovi, leptoni, antimaterija, vaga naboja
import json
import hashlib
from fractions import Fraction

KVARKOVI = [
    ("u up", Fraction(2, 3), 2.2),
    ("d down", Fraction(-1, 3), 4.7),
    ("c charm", Fraction(2, 3), 1270),
    ("s strange", Fraction(-1, 3), 93),
    ("t top", Fraction(2, 3), 172760),
    ("b bottom", Fraction(-1, 3), 4180),
]

LEPTONI = [
    ("elektron", -1, 0.511),
    ("mion", -1, 105.66),
    ("tau", -1, 1776.86),
    ("elektronski neutrino", 0, 0.0),
    ("mionski neutrino", 0, 0.0),
    ("tau neutrino", 0, 0.0),
]

CESTICE = [
    ("proton uud", ["u", "u", "d"]),
    ("neutron udd", ["u", "d", "d"]),
    ("antiproton", ["anti-u", "anti-u", "anti-d"]),
    ("antineutron", ["anti-u", "anti-d", "anti-d"]),
    ("pion plus u anti-d", ["u", "anti-d"]),
    ("pion minus d anti-u", ["d", "anti-u"]),
    ("kaon plus u anti-s", ["u", "anti-s"]),
]

NABOJ = {
    "u": Fraction(2, 3), "d": Fraction(-1, 3),
    "c": Fraction(2, 3), "s": Fraction(-1, 3),
    "t": Fraction(2, 3), "b": Fraction(-1, 3),
    "anti-u": Fraction(-2, 3), "anti-d": Fraction(1, 3),
    "anti-s": Fraction(1, 3),
}

def main():
    print("KVARKOVI ANTIMATERIJA qp=1")
    print("kvarkova", len(KVARKOVI), "leptona", len(LEPTONI))
    for ime, naboj, masa in KVARKOVI:
        print("kvark", ime, "naboj", naboj, "masa MeV", masa)
    for ime, naboj, masa in LEPTONI:
        print("lepton", ime, "naboj", naboj, "masa MeV", masa)
    print("VAGA NABOJA CESTICA")
    rezultati = {}
    for ime, sastav in CESTICE:
        zbir = sum(NABOJ[k] for k in sastav)
        print(ime, sastav, "naboj", zbir, float(zbir))
        rezultati[ime] = {"sastav": sastav, "naboj": str(zbir)}
    assert sum(NABOJ[k] for k in ["u", "u", "d"]) == 1
    assert sum(NABOJ[k] for k in ["u", "d", "d"]) == 0
    print("proton +1 neutron 0 True")
    print("BETA RASPAD neutron u proton")
    print("d kvark -1/3 postaje u kvark +2/3")
    print("razlika naboja +1 ide elektronu -1 i antineutrinu 0")
    print("vaga 0 prije 0 poslije True")
    print("ANIHILACIJA elektron pozitron")
    masa_elektrona = 0.511
    print("elektron MeV", masa_elektrona,
          "pozitron MeV", masa_elektrona)
    print("dva fotona po keV", 511, "ukupno MeV", 2 * masa_elektrona)
    print("naboj -1 + 1 = 0, fotoni 0, vaga True")
    print("PET MEDICINA")
    print("pozitron se anihilira, dva fotona 511 keV suprotno")
    print("detektor vidi liniju, mjesto se racuna")
    print("ANTIVODIK")
    print("antiproton -1 plus pozitron +1 zbir 0")
    zapis = {"qp": 1,
             "kvarkovi": [{"ime": i, "naboj": str(n), "masa_mev": m}
                          for i, n, m in KVARKOVI],
             "leptoni": [{"ime": i, "naboj": n, "masa_mev": m}
                         for i, n, m in LEPTONI],
             "cestice": rezultati,
             "anihilacija_foton_kev": 511,
             "fali_jos": ["stanja svih 118",
                          "lanci raspada U-238 do Pb-206",
                          "masa defekt E mc2 racun",
                          "bozoni foton gluon W Z Higgs"]}
    tekst = json.dumps(zapis, ensure_ascii=False, sort_keys=True)
    zapis["sha256"] = hashlib.sha256(tekst.encode("utf-8")).hexdigest()
    with open("kvarkovi_antimaterija.json", "w", encoding="utf-8") as f:
        json.dump(zapis, f, ensure_ascii=False, indent=1, sort_keys=True)
    print("snimljeno kvarkovi_antimaterija.json sha256", zapis["sha256"])
    print("fali jos", zapis["fali_jos"])
    print("bez IBM posla, bez RU")
    print("SUM zbir naspram SUMA sustanje, kvacica se ne brise")
    print("qp = 1")

if __name__ == "__main__":
    main()