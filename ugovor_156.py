# ugovor_156.py qp=1
# Rattle princip requires ensures, za 156 kubita, Python
import json
import hashlib

N = 156

def requires(uslov, poruka):
    if not uslov:
        raise AssertionError("REQUIRES PAO: " + poruka)

def ensures(uslov, poruka):
    if not uslov:
        raise AssertionError("ENSURES PAO: " + poruka)

def odaberi_kubit(registar, q):
    requires(len(registar) == N, "registar mora 156")
    requires(0 <= q < N, "q mora 0 do 155, q=" + str(q))
    rezultat = registar[q]
    ensures(rezultat == registar[q], "rezultat je registar[q]")
    return rezultat

def provjeri_par(q_a, q_b, susjedi):
    requires(0 <= q_a < N, "q_a van opsega")
    requires(0 <= q_b < N, "q_b van opsega")
    requires(q_a != q_b, "par mora dva razlicita")
    requires((q_a, q_b) in susjedi or (q_b, q_a) in susjedi,
             "nisu susjedi u grafu, nema tihog SWAP")
    ensures(True, "par je susjed")
    return True

def provjeri_vagu(mask):
    requires(len(mask) == N, "maska mora 156")
    requires(set(mask) <= {0, 1}, "maska samo 0 i 1")
    nula = mask.count(0)
    jedan = mask.count(1)
    ensures(nula == 78, "nula mora 78, ima " + str(nula))
    ensures(jedan == 78, "jedinica mora 78, ima " + str(jedan))
    ensures(nula + jedan == N, "78 + 78 = 156")
    return nula, jedan

def main():
    print("UGOVOR 156 qp=1")
    print("Rattle princip, requires prije ensures poslije")
    print("Rattle se ne instalira, princip se uzima")
    registar = list(range(N))
    print("odaberi_kubit 0", odaberi_kubit(registar, 0))
    print("odaberi_kubit 155", odaberi_kubit(registar, 155))
    print("odaberi_kubit 146", odaberi_kubit(registar, 146))
    mask_0101 = [0, 1] * 78
    mask_1010 = [1, 0] * 78
    print("vaga 0101", provjeri_vagu(mask_0101))
    print("vaga 1010", provjeri_vagu(mask_1010))
    susjedi = {(i, i + 1) for i in range(N - 1)}
    print("par 0 1 susjedi", provjeri_par(0, 1, susjedi))
    print("par 154 155 susjedi", provjeri_par(154, 155, susjedi))
    print("LOSE PROBE MORAJU PASTI")
    probe = [
        ("indeks 156", lambda: odaberi_kubit(registar, 156)),
        ("indeks -1", lambda: odaberi_kubit(registar, -1)),
        ("par 0 155 nisu susjedi",
         lambda: provjeri_par(0, 155, susjedi)),
        ("vaga sve nule", lambda: provjeri_vagu([0] * N)),
        ("vaga 77 79",
         lambda: provjeri_vagu([0] * 77 + [1] * 79)),
    ]
    pali = 0
    for ime, proba in probe:
        try:
            proba()
            print("NIJE PALO, GRESKA", ime)
        except AssertionError as greska:
            pali += 1
            print("palo kako treba", ime, greska)
    print("losih proba palo", pali, "od", len(probe))
    assert pali == len(probe)
    zapis = {"qp": 1, "n": N, "vaga": [78, 78],
             "losih_proba_palo": pali,
             "rattle": "princip requires ensures, ne instalacija",
             "fali_jos": ["susjedi pravi graf kingston fez",
                          "USB ili drugi disk",
                          "RU dolazak", "A B dokaz"]}
    tekst = json.dumps(zapis, ensure_ascii=False, sort_keys=True)
    zapis["sha256"] = hashlib.sha256(tekst.encode("utf-8")).hexdigest()
    with open("ugovor_156.json", "w", encoding="utf-8") as f:
        json.dump(zapis, f, ensure_ascii=False, indent=1, sort_keys=True)
    print("snimljeno ugovor_156.json sha256", zapis["sha256"])
    print("fali jos", zapis["fali_jos"])
    print("bez posla, bez RU")
    print("SUM zbir naspram SUMA sustanje, kvacica se ne brise")
    print("qp = 1")

if __name__ == "__main__":
    main()