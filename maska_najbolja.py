# maska_najbolja.py qp=1
# od parnosti 92 64 do vage 78 78, najvise razlicitih veza
import json
import hashlib

N = 156

def razlicite(mask, edges):
    return sum(1 for a, b in edges if mask[a] != mask[b])

def izmjeri(ime, mask, edges):
    nula = mask.count(0)
    jedan = mask.count(1)
    raz = razlicite(mask, edges)
    print(ime, "nula", nula, "jedan", jedan,
          "vaga", nula == 78 and jedan == 78,
          "veze iste", len(edges) - raz,
          "veze razlicite", raz)
    return raz

def main():
    print("MASKA NAJBOLJA qp=1")
    with open("graf_uzivo.json", encoding="utf-8") as f:
        zapis_graf = json.load(f)
    edges = [tuple(e) for e in zapis_graf["backendi"][0]["edges"]]
    print("edges", len(edges))
    with open("bfs_centar_78.json", encoding="utf-8") as f:
        bfs = json.load(f)
    udaljenost = {int(q): d for q, d in bfs["udaljenost"].items()}
    mask = [udaljenost[q] % 2 for q in range(N)]
    izmjeri("pocetak parnost", mask, edges)
    okrenuti = []
    while mask.count(0) > 78:
        najbolji = None
        najbolji_raz = -1
        for q in range(N):
            if mask[q] != 0:
                continue
            mask[q] = 1
            raz = razlicite(mask, edges)
            mask[q] = 0
            if raz > najbolji_raz:
                najbolji_raz = raz
                najbolji = q
        mask[najbolji] = 1
        okrenuti.append(najbolji)
        print("okrenut", najbolji,
              "nula", mask.count(0), "jedan", mask.count(1),
              "razlicite", najbolji_raz)
    print("okrenuti ukupno", len(okrenuti), okrenuti)
    izmjeri("poslije okretanja", mask, edges)
    print("ZAMJENE 0 I 1, VAGA SE NE DIRA")
    krug = 0
    while True:
        krug += 1
        trenutno = razlicite(mask, edges)
        najbolja = None
        najbolji_raz = trenutno
        for q0 in range(N):
            if mask != 0:
                continue
            for q1 in range(N):
                if mask != 1:
                    continue
                mask = 1
                mask = 0
                raz = razlicite(mask, edges)
                mask = 0
                mask = 1
                if raz > najbolji_raz:
                    najbolji_raz = raz
                    najbolja = (q0, q1)
        if najbolja is None:
            print("krug", krug, "nema bolje zamjene, staje")
            break
        q0, q1 = najbolja
        mask = 1
        mask = 0
        print("krug", krug, "zamjena", q0, q1,
              "razlicite", najbolji_raz)
    raz = izmjeri("konacna maska", mask, edges)
    print("maska po broju 0101 razlicite 148")
    print("ova maska razlicite", raz,
          "razlika prema 0101", raz - 148)
    print("do svih 176 fali", 176 - raz)
    print("maska", "".join(str(x) for x in mask))
    zapis = {"qp": 1, "edges": len(edges),
             "okrenuti": okrenuti, "maska": mask,
             "nula": mask.count(0), "jedan": mask.count(1),
             "veze_razlicite": raz,
             "veze_iste": len(edges) - raz,
             "fali_jos": ["USB ili drugi disk",
                          "RU dolazak", "A B dokaz"]}
    tekst = json.dumps(zapis, ensure_ascii=False, sort_keys=True)
    zapis["sha256"] = hashlib.sha256(tekst.encode("utf-8")).hexdigest()
    with open("maska_najbolja.json", "w", encoding="utf-8") as f:
        json.dump(zapis, f, ensure_ascii=False, indent=1, sort_keys=True)
    print("snimljeno maska_najbolja.json sha256", zapis["sha256"])
    print("fali jos", zapis["fali_jos"])
    print("bez posla, bez RU")
    print("SUM zbir naspram SUMA sustanje, kvacica se ne brise")
    print("qp = 1")

if __name__ == "__main__":
    main()