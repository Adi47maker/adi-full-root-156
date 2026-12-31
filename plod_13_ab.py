# plod_13_ab.py qp=1
# FULL ROOT PLOD 13 A B P PI F RED KOMANDI
# KVANTNA SUPERPOZICIJA KUBIT 0101 1010
import json
import hashlib
import time

N = 156

def main():
    print("FULL ROOT PLOD 13 A B P PI F RED KOMANDI")
    print("KVANTNA SUPERPOZICIJA KUBIT 0101 1010")
    print("PLOD 13 AB qp=1")
    pocetak_vrijeme = time.time()
    with open("plod_13_komande.json", encoding="utf-8") as f:
        plod = json.load(f)
    maska_list = plod["maska"]
    iste = plod["iste_veze"]
    kola = plod["kola"]
    print("maska broj", plod["maska_broj"],
          "nula", maska_list.count(0),
          "jedan", maska_list.count(1))
    redovi = {}
    for kolo in kola:
        red = []
        for sloj in kolo["slojevi"]:
            for v in sloj:
                red.append(v)
        ime = "A" if kolo["kolo"] == 0 else "B"
        redovi[ime] = red
        print("SEGMENT", ime,
              "kolo", kolo["kolo"],
              "jak kubit", kolo["jak_kubit"],
              "bit jakog", kolo["bit_jakog"],
              "kubita", len(red),
              "razlicitih", len(set(red)),
              "slojeva", len(kolo["slojevi"]))
        print("SEGMENT", ime, "red prvih 20", red[:20])
        print("SEGMENT", ime, "red zadnjih 20", red[-20:])
    print("SEGMENT P prelazak grla")
    for a, b in iste:
        print("P grlo veza", [a, b],
              "bit", maska_list[a], maska_list[b])
    red_pi_a = list(reversed(redovi["A"]))
    red_pi_b = list(reversed(redovi["B"]))
    print("SEGMENT Pi A obrnuto prvih 20", red_pi_a[:20])
    print("SEGMENT Pi B obrnuto prvih 20", red_pi_b[:20])
    red_f = redovi["A"] + redovi["B"]
    print("SEGMENT F puno kolo kubita", len(red_f),
          "razlicitih", len(set(red_f)),
          "fali", sorted(set(range(N)) - set(red_f)),
          "visak", len(red_f) - len(set(red_f)))
    nula_f = 0
    jedan_f = 0
    for v in red_f:
        if maska_list[v] == 0:
            nula_f = nula_f + 1
        else:
            jedan_f = jedan_f + 1
    print("SEGMENT F vaga nula", nula_f, "jedan", jedan_f)
    print("ukupno sekundi",
          round(time.time() - pocetak_vrijeme, 1))
    zapis = {"qp": 1, "maska_broj": plod["maska_broj"],
             "red_A": redovi["A"],
             "red_B": redovi["B"],
             "red_Pi_A": red_pi_a,
             "red_Pi_B": red_pi_b,
             "iste_veze_P": iste,
             "red_F": red_f,
             "vaga_F": [nula_f, jedan_f],
             "fali_jos": ["USB ili drugi disk",
                          "RU dolazak", "A B dokaz",
                          "P Pi prije F",
                          "kubit 146 po mjerenju tog dana",
                          "svjeza kalibracija na dan slanja"]}
    tekst = json.dumps(zapis, ensure_ascii=False, sort_keys=True)
    zapis["sha256"] = hashlib.sha256(tekst.encode("utf-8")).hexdigest()
    with open("plod_13_ab.json", "w", encoding="utf-8") as f:
        json.dump(zapis, f, ensure_ascii=False,
                  indent=1, sort_keys=True)
    print("snimljeno plod_13_ab.json sha256", zapis["sha256"])
    print("fali jos", zapis["fali_jos"])
    print("bez posla, bez RU")
    print("SUM zbir naspram SUMA sustanje, kvacica se ne brise")
    print("qp = 1")

if __name__ == "__main__":
    main()