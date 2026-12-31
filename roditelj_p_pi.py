# roditelj_p_pi.py qp=1
# jak i zdrav kubit na roditelju, P i Pi odvojeno, F tek od oboje
# lokalno, bez IBM posla, bez RU

SEED = 418

def steta_roditelja(grana, cekanje, t2_pad, cz_greska, blizina_frekvencija):
    # veca grana, duze cekanje, veci T2 pad, veca cz greska,
    # blize frekvencije susjeda = veca steta roditelja
    return grana * cekanje * t2_pad * cz_greska * blizina_frekvencija

def rangiraj_roditelje(kandidati):
    # kandidati: lista rjecnika kubit, grana, cekanje, t2_pad,
    # cz_greska, blizina_frekvencija, t1, t2, readout
    # manja steta = bolji roditelj, jaci i zdraviji
    for k in kandidati:
        k["steta"] = steta_roditelja(
            k["grana"], k["cekanje"], k["t2_pad"],
            k["cz_greska"], k["blizina_frekvencija"])
    return sorted(kandidati, key=lambda k: k["steta"])

def p_iz_brojanja(brojanje, uzorak_a, uzorak_b):
    # P populacija, Z baza: koliko je mjerenje u dva uzorka vage
    ukupno = sum(brojanje.values())
    if ukupno == 0:
        return 0.0
    return (brojanje.get(uzorak_a, 0) + brojanje.get(uzorak_b, 0)) / ukupno

def pi_iz_pariteta(brojanje_x):
    # Pi paritet faza, X baza: parno minus neparno kroz ukupno
    ukupno = sum(brojanje_x.values())
    if ukupno == 0:
        return 0.0
    parno = sum(v for k, v in brojanje_x.items() if k.count("1") % 2 == 0)
    neparno = ukupno - parno
    return abs(parno - neparno) / ukupno

def f_dokaz(p, pi):
    # F = (P + Pi) / 2, iznad 0.5 dokaz, 0.5 i ispod NIJE_DOKAZANO
    f = (p + pi) / 2
    status = "DOKAZANO" if f > 0.5 else "NIJE_DOKAZANO"
    return f, status

def main():
    print("RODITELJ P PI qp=1 seed", SEED)
    print("SUM zbir naspram SUMA sustanje, kvacica se ne brise")
    # primjer kandidata, pravi brojevi dolaze iz kalibracije ibm_kingston
    kandidati = [
        {"kubit": 23, "grana": 40, "cekanje": 10, "t2_pad": 0.02,
         "cz_greska": 0.005, "blizina_frekvencija": 1.0,
         "t1": 300, "t2": 200, "readout": 0.01},
        {"kubit": 37, "grana": 80, "cekanje": 20, "t2_pad": 0.05,
         "cz_greska": 0.01, "blizina_frekvencija": 2.0,
         "t1": 200, "t2": 120, "readout": 0.02},
        {"kubit": 38, "grana": 60, "cekanje": 15, "t2_pad": 0.03,
         "cz_greska": 0.008, "blizina_frekvencija": 1.5,
         "t1": 250, "t2": 160, "readout": 0.015},
    ]
    for k in rangiraj_roditelje(kandidati):
        print("roditelj kubit", k["kubit"], "steta", round(k["steta"], 6),
              "grana", k["grana"], "t2", k["t2"], "readout", k["readout"])
    # primjer brojanja, pravi brojevi dolaze iz Job JSON kad RU dodju
    uzorak_a = "0101" * 39
    uzorak_b = "1010" * 39
    brojanje_z = {uzorak_a: 4000, uzorak_b: 3800, "0" * 156: 1200}
    brojanje_x = {"0" * 156: 4500, "1" + "0" * 155: 500}
    p = p_iz_brojanja(brojanje_z, uzorak_a, uzorak_b)
    pi = pi_iz_pariteta(brojanje_x)
    f, status = f_dokaz(p, pi)
    print("P populacija", round(p, 6))
    print("Pi paritet faza", round(pi, 6))
    print("F", round(f, 6), status)
    print("balans sam ne dokazuje, faza dokazuje")
    print("qp = 1")

if __name__ == "__main__":
    main()