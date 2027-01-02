# maska_vaga_graf.py qp=1
# maske na pravom grafu, vaga 78 78 i veze iste razlicite
import json
import hashlib

N = 156

def izmjeri(ime, mask, edges):
    nula = mask.count(0)
    jedan = mask.count(1)
    iste = 0
    razlicite = 0
    for a, b in edges:
        if mask[a] == mask[b]:
            iste += 1
        else:
            razlicite += 1
    print(ime, "nula", nula, "jedan", jedan,
          "vaga", nula == 78 and jedan == 78,
          "veze iste", iste, "veze razlicite", razlicite,
          "zbir veza", iste + razlicite)
    return {"ime": ime, "nula": nula, "jedan": jedan,
            "vaga": nula == 78 and jedan == 78,
            "veze_iste": iste, "veze_razlicite": razlicite,
            "maska": mask}

def main():
    print("MASKA VAGA GRAF qp=1")
    with open("graf_uzivo.json", encoding="utf-8") as f:
        zapis_graf = json.load(f)
    edges = [tuple(e) for e in zapis_graf["backendi"][0]["edges"]]
    print("edges", len(edges))
    with open("bfs_centar_78.json", encoding="utf-8") as f:
        bfs = json.load(f)
    udaljenost = {int(q): d for q, d in bfs["udaljenost"].items()}
    rezultati = []
    rezultati.append(izmjeri(
        "maska po broju kubita 0101",
        [q % 2 for q in range(N)], edges))
    rezultati.append(izmjeri(
        "maska po broju kubita 1010",
        [1 - q % 2 for q in range(N)], edges))
    rezultati.append(izmjeri(
        "maska po parnosti sloja centra 78",
        [udaljenost[q] % 2 for q in range(N)], edges))
    rezultati.append(izmjeri(
        "maska prvih 78 nula ostatak jedan",
        [0] * 78 + [1] * 78, edges))
    red_bfs = sorted(range(N),
                     key=lambda q: (udaljenost[q], q))
    mask_bfs = [1] * N
    for q in red_bfs[:78]:
        mask_bfs[q] = 0
    rezultati.append(izmjeri(
        "maska BFS red prvih 78 nula", mask_bfs, edges))
    mask_blok = []
    for q in range(N):
        mask_blok.append((q // 2) % 2)
    rezultati.append(izmjeri(
        "maska blok 0011 po broju", mask_blok, edges))
    print("parnost sloja daje strane grafa 92 i 64")
    print("zato sve veze razlicite, ali vaga nije 78 78")
    print("maska po broju daje vagu, veze se mjere gore")
    zapis = {"qp": 1, "edges": len(edges),
             "rezultati": rezultati,
             "fali_jos": ["najbolja maska vaga i najvise razlicitih",
                          "USB ili drugi disk",
                          "RU dolazak", "A B dokaz"]}
    tekst = json.dumps(zapis, ensure_ascii=False, sort_keys=True)
    zapis["sha256"] = hashlib.sha256(tekst.encode("utf-8")).hexdigest()
    with open("maska_vaga_graf.json", "w", encoding="utf-8") as f:
        json.dump(zapis, f, ensure_ascii=False, indent=1, sort_keys=True)
    print("snimljeno maska_vaga_graf.json sha256", zapis["sha256"])
    print("fali jos", zapis["fali_jos"])
    print("bez posla, bez RU")
    print("SUM zbir naspram SUMA sustanje, kvacica se ne brise")
    print("qp = 1")

if __name__ == "__main__":
    main()