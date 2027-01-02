# FULL ROOT TUNEL MASTER V3 - JEDNA CJELINA ZAKOPCANA
# Autor: Adi Karić 418 | qp = 1 | 110100010 = 418 | 78 = 78
# PANINI 3998 NIT: svaka slaba tacka i mjerenje = jedno pravilo u niti
# DA VINCI OGLEDALO: lijevo FEZ 0101, desno HYBRID 1010, rotacija qp<->db

PANINI_NIT = [
    # pravilo, slaba tacka, ispravka, skripta
    (1, "uska vrata centra", "svi susjedi u startu", "scale_v3"),
    (2, "start grane", "tezina dubine 7 do 1", "scale_v2"),
    (3, "RX pen slab", "pen 0.2 0.4 0.8", "scale_v4"),
    (4, "delay nemjeren", "0 500 2000 dt", "delay_v1"),
    (5, "crosstalk nemjeren", "susjedni CZ parovi", "crosstalk_v1"),
    (6, "stabilnost", "ponovi najbolje 3 puta", "final_156"),
    (7, "duplikati", "assert kubit i grana", "scale_v4"),
    (8, "prazan prostor", "grana tacno 155", "scale_v4"),
    (9, "suma na granama", "greska x podstablo", "scale_v4"),
    (10, "suma readout", "zbir readout greske", "scale_v4"),
]

OGLEDALO = {
    "lijevo": {"stablo": "FEZ", "obrazac": "0101", "znak": "qp"},
    "desno": {"stablo": "HYBRID", "obrazac": "1010", "znak": "db"},
    "centar": 0,
    "rotacija": ["qp", "db", "qp"],          # 0, 90, 180, 270, 360
    "uglovi": [0, 90, 180, 270, 360],
    "citaj": ["lijevo-desno", "desno-lijevo"],  # ogledalo, ista nit
    "zakopcavanje": "kraj desno = pocetak lijevo",
}

REZULTATI = [
    ("scale_v1", 58, 28, 21, 39.76, 40.50, "dcnvaoe3bgfs73dvdsc0"),
    ("scale_v2", 58, 28, 22, 40.03, 37.85, "dcnvda4s3rfc73bh7nb0"),
    ("scale_v3", 58, 28, None, None, None, "ceka ispis"),
]

SUM_VS_SUMA = {
    "SUM": "zbir bitova, 78 nula + 78 jedinica, vaga centar 0",
    "SUMA": "sum, proizvodi se na granama, dubini, cekanju, readout",
    "odvojeno": True,
}

if __name__ == "__main__":
    print("PANINI NIT 3998")
    for pravilo, tacka, ispravka, skripta in PANINI_NIT:
        print(f"  {pravilo} | {tacka} | {ispravka} | {skripta}")
    print("OGLEDALO DA VINCI")
    print(f"  lijevo {OGLEDALO['lijevo']} | centar 0 | desno {OGLEDALO['desno']}")
    print(f"  rotacija {OGLEDALO['rotacija']} uglovi {OGLEDALO['uglovi']}")
    print(f"  citaj {OGLEDALO['citaj']}")
    print("REZULTATI")
    for r in REZULTATI:
        print(" ", r)
    print("SUM:", SUM_VS_SUMA["SUM"])
    print("SUMA:", SUM_VS_SUMA["SUMA"])
    print("ZAKOPCANO: kraj = pocetak, jedna cjelina")
    print("qp = 1")
