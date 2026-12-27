# FULL ROOT TUNEL - MASTER PLAN
# Autor: Adi Karić 418 | qp = 1 | 110100010 = 418 | 78 = 78
# Panini 3998: svako mjerenje = jedno pravilo, redom, bez preskakanja
# Ogledalo Da Vinci: lijevo FEZ, desno HYBRID, rotacija qp <-> db

MJERENJA = [
    # red, ime, sta se mijenja, cilj
    (1, "scale_v2", "HYBRID start grane", "hamming ispod 39.76"),
    (2, "scale_v3", "svi susjedi centra u startu", "dubina ispod 22"),
    (3, "rx_jaki", "pen 0.2 0.4 0.8", "tacka pucanja vage"),
    (4, "delay", "0 500 2000 dt", "dekoherencija"),
    (5, "crosstalk", "susjedni CZ parovi", "sum susjeda"),
    (6, "multi_vector", "RX + delay + crosstalk", "sva tri udara"),
    (7, "ponovi_najbolje", "najbolje stablo 3 puta", "stabilnost"),
    (8, "final_156", "zakopcano sve zajedno", "dokaz GitHub"),
]

OGLEDALO = {
    "lijevo": "FEZ native",
    "desno": "HYBRID vaga",
    "centar": 0,
    "rotacija": ["qp", "db", "qp"],
    "citaj": ["lijevo-desno 0101", "desno-lijevo 1010"],
}

PANINI = {
    "pravila": 3998,
    "nit": "jedno mjerenje = jedno pravilo",
    "red": "bez preskakanja, korak po korak",
    "zakopcavanje": "rezultat jednog = ulaz sljedeceg",
}

if __name__ == "__main__":
    for red, ime, sta, cilj in MJERENJA:
        print(f"{red} | {ime} | {sta} | {cilj}")
    print("OGLEDALO:", OGLEDALO)
    print("PANINI:", PANINI)
    print("qp = 1")
