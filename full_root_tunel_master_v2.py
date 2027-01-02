# FULL ROOT TUNEL MASTER V2
# Autor: Adi Karić 418 | qp = 1 | 110100010 = 418 | 78 = 78
# Panini 3998 nit | Ogledalo qp <-> db | Centar vage 0

REZULTATI = [
    # ime, centar, dubina_fez, dubina_desno, hamming_fez, hamming_desno, job
    ("scale_v1", 58, 28, 21, 39.76, 40.50, "dcnvaoe3bgfs73dvdsc0"),
    ("scale_v2", 58, 28, 22, 40.03, 37.85, "dcnvda4s3rfc73bh7nb0"),
]

MJERENJA = [
    (1, "scale_v2", "ZAVRSENO", "HYBRID 37.85"),
    (2, "scale_v3", "SLJEDECE", "svi susjedi centra, dubina ispod 22"),
    (3, "rx_jaki", "CEKA", "pen 0.2 0.4 0.8"),
    (4, "delay", "CEKA", "0 500 2000 dt"),
    (5, "crosstalk", "CEKA", "susjedni CZ parovi"),
    (6, "multi_vector", "CEKA", "RX + delay + crosstalk"),
    (7, "ponovi_najbolje", "CEKA", "3 puta isto stablo"),
    (8, "final_156", "CEKA", "sve zakopcano, GitHub dokaz"),
]

if __name__ == "__main__":
    for ime, centar, df, dd, hf, hd, job in REZULTATI:
        print(f"{ime} | centar {centar} | dubina {df}/{dd} | "
              f"hamming {hf}/{hd} | vaga {hf-hd:+.2f} | {job}")
    print(f"POBOLJSANJE v1->v2 desno: {40.50-37.85:.2f} bita")
    for red, ime, stanje, cilj in MJERENJA:
        print(f"{red} | {ime} | {stanje} | {cilj}")
    print("qp = 1")
