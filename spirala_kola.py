# spirala_kola.py qp=1
# FULL ROOT SPIRALA KOLA VIOLINSKI KLJUC CRTAN LINIJOM
# KVANTNA SUPERPOZICIJA KUBIT 0101 1010
import json
import hashlib
import math
import os
import time

def tacke_spirale(slojevi, pocetni_ugao, smjer):
    tacke = {}
    ukupno_slojeva = len(slojevi)
    for d in range(ukupno_slojeva):
        sloj = slojevi[d]
        poluprecnik = 1.0 - 0.85 * d / max(1, ukupno_slojeva - 1)
        for i in range(len(sloj)):
            v = sloj[i]
            ugao = pocetni_ugao + smjer * (
                d * 0.55 + i * 2 * math.pi / max(1, len(sloj)))
            x = poluprecnik * math.cos(ugao)
            y = poluprecnik * math.sin(ugao)
            tacke[v] = (x, y, d)
    return tacke

def crtaj_violinski_kljuc(fig):
    ax = fig.add_axes([0.465, 0.86, 0.07, 0.13])
    ax.set_facecolor("black")
    tacke = []
    for i in range(401):
        t = i / 400.0
        ugao = t * 4.2 * math.pi
        poluprecnik = 0.32 * (1.0 - 0.55 * t)
        x = 0.5 + poluprecnik * math.sin(ugao)
        y = 0.08 + 0.84 * t + 0.10 * math.cos(ugao) * (1.0 - t)
        tacke.append((x, y))
    xs = [p[0] for p in tacke]
    ys = [p[1] for p in tacke]
    ax.plot(xs, ys, color="gold", linewidth=2.6)
    krug_x = []
    krug_y = []
    for i in range(121):
        ugao = i / 120.0 * 2 * math.pi
        krug_x.append(0.5 + 0.30 * math.cos(ugao))
        krug_y.append(0.30 + 0.20 * math.sin(ugao))
    ax.plot(krug_x, krug_y, color="gold", linewidth=2.2)
    ax.plot([0.5, 0.5], [0.02, 0.98],
            color="gold", linewidth=2.0)
    ax.set_xlim(0, 1)
    ax.set_ylim(0, 1)
    ax.axis("off")
    print("SEGMENT VIOLINSKI KLJUC crtan linijom, bez fonta")

def crtaj_plod(ax, plod, naslov):
    iste = plod["iste_veze"]
    boje = ["gold", "cyan"]
    for kolo in plod["kola"]:
        redni = kolo["kolo"]
        pocetni_ugao = 0.0 if redni == 0 else math.pi
        smjer = 1 if redni == 0 else -1
        tacke = tacke_spirale(kolo["slojevi"],
                              pocetni_ugao, smjer)
        xs = []
        ys = []
        for v in sorted(tacke.keys(),
                        key=lambda v: tacke[v][2]):
            xs.append(tacke[v][0])
            ys.append(tacke[v][1])
        ax.plot(xs, ys, color=boje[redni % 2],
                linewidth=0.7, alpha=0.55)
        ax.scatter(xs, ys, s=14, color=boje[redni % 2])
        jak = kolo["jak_kubit"]
        if jak in tacke:
            ax.scatter([tacke[jak][0]], [tacke[jak][1]],
                       s=180, marker="*",
                       color="white", zorder=5)
            ax.text(tacke[jak][0], tacke[jak][1],
                    " " + str(jak), color="white",
                    fontsize=10)
        print("SEGMENT SPIRALA", naslov,
              "kolo", redni,
              "jak kubit", jak,
              "slojeva", len(kolo["slojevi"]),
              "kubita", kolo["velicina"])
    ax.scatter([0], [0], s=220, marker="o",
               color="magenta", zorder=6)
    ax.text(0, 0.06, "grlo " + str(iste),
            color="magenta", fontsize=8, ha="center")
    ax.set_title(naslov, color="white", fontsize=13)
    ax.set_aspect("equal")
    ax.axis("off")

def main():
    print("FULL ROOT SPIRALA KOLA VIOLINSKI KLJUC CRTAN LINIJOM")
    print("KVANTNA SUPERPOZICIJA KUBIT 0101 1010")
    print("SPIRALA KOLA qp=1")
    pocetak_vrijeme = time.time()
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    print("matplotlib uvezen")
    plodovi = []
    with open("plod_13_komande.json", encoding="utf-8") as f:
        plodovi.append((json.load(f), "PLOD 13"))
    if os.path.exists("plod_14_komande.json"):
        with open("plod_14_komande.json", encoding="utf-8") as f:
            plodovi.append((json.load(f), "PLOD 14"))
        print("plod 14 nadjen, crta se pored ploda 13")
    else:
        print("plod 14 jos fali, crta se samo plod 13")
    fig, axes = plt.subplots(1, len(plodovi),
                             figsize=(7 * len(plodovi), 7))
    if len(plodovi) == 1:
        axes = [axes]
    fig.patch.set_facecolor("black")
    for i in range(len(plodovi)):
        plod, naslov = plodovi[i]
        axes[i].set_facecolor("black")
        crtaj_plod(axes[i], plod, naslov)
    crtaj_violinski_kljuc(fig)
    fig.text(0.5, 0.03, "qp = 1",
             color="gold", fontsize=16, ha="center")
    fig.savefig("spirala_kola.png", facecolor="black",
                dpi=150, bbox_inches="tight")
    print("snimljeno spirala_kola.png")
    print("ukupno sekundi",
          round(time.time() - pocetak_vrijeme, 1))
    zapis = {"qp": 1,
             "plodovi": [naslov for plod, naslov in plodovi],
             "slika": "spirala_kola.png",
             "violinski_kljuc": "crtan linijom bez fonta",
             "fali_jos": ["USB ili drugi disk",
                          "RU dolazak", "A B dokaz",
                          "P Pi prije F",
                          "kubit 146 po mjerenju tog dana",
                          "svjeza kalibracija na dan slanja"]}
    tekst = json.dumps(zapis, ensure_ascii=False, sort_keys=True)
    zapis["sha256"] = hashlib.sha256(tekst.encode("utf-8")).hexdigest()
    with open("spirala_kola.json", "w", encoding="utf-8") as f:
        json.dump(zapis, f, ensure_ascii=False,
                  indent=1, sort_keys=True)
    print("snimljeno spirala_kola.json sha256", zapis["sha256"])
    print("fali jos", zapis["fali_jos"])
    print("bez posla, bez RU")
    print("SUM zbir naspram SUMA sustanje, kvacica se ne brise")
    print("qp = 1")

if __name__ == "__main__":
    main()