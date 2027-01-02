# bfs_centar_78.py qp=1
# BFS stablo iz centra 78, slojevi 0 do 16
import json
import hashlib
from collections import deque, Counter

N = 156
CENTAR = 78

def main():
    print("BFS CENTAR 78 qp=1")
    with open("graf_uzivo.json", encoding="utf-8") as f:
        zapis_graf = json.load(f)
    backend = zapis_graf["backendi"][0]
    print("backend", backend["backend"])
    edges = [tuple(e) for e in backend["edges"]]
    print("edges", len(edges))
    veze = {i: [] for i in range(N)}
    for a, b in edges:
        veze[a].append(b)
        veze[b].append(a)
    for i in range(N):
        veze[i].sort()
    print("susjedi centra 78", veze[CENTAR])
    udaljenost = {CENTAR: 0}
    roditelj = {CENTAR: None}
    red = deque([CENTAR])
    while red:
        cvor = red.popleft()
        for susjed in veze[cvor]:
            if susjed not in udaljenost:
                udaljenost[susjed] = udaljenost[cvor] + 1
                roditelj[susjed] = cvor
                red.append(susjed)
    print("dosegnuto kubita", len(udaljenost))
    assert len(udaljenost) == N
    slojevi = Counter(udaljenost.values())
    print("SLOJEVI")
    zbir = 0
    rezultati = []
    for sloj in sorted(slojevi):
        clanovi = sorted(q for q in range(N)
                         if udaljenost[q] == sloj)
        zbir += slojevi[sloj]
        print("sloj", sloj, "kubita", slojevi[sloj],
              "zbir do sloja", zbir, clanovi)
        rezultati.append({"sloj": sloj,
                          "kubita": slojevi[sloj],
                          "zbir_do_sloja": zbir,
                          "clanovi": clanovi})
    print("najdalji sloj", max(slojevi.keys()))
    parni = sum(v for k, v in slojevi.items() if k % 2 == 0)
    neparni = sum(v for k, v in slojevi.items() if k % 2 == 1)
    print("parni slojevi kubita", parni)
    print("neparni slojevi kubita", neparni)
    print("parni plus neparni", parni + neparni)
    stablo_veze = [(roditelj[q], q) for q in range(N)
                   if roditelj[q] is not None]
    print("stablo veza", len(stablo_veze))
    assert len(stablo_veze) == N - 1
    graf_set = {tuple(sorted(e)) for e in edges}
    sve_u_grafu = all(tuple(sorted(e)) in graf_set
                      for e in stablo_veze)
    print("sve stablo veze u pravom grafu", sve_u_grafu)
    assert sve_u_grafu
    print("graf veza 176, stablo veza 155, razlika",
          len(edges) - len(stablo_veze))
    zapis = {"qp": 1, "centar": CENTAR,
             "slojevi": rezultati,
             "parni": parni, "neparni": neparni,
             "stablo_veza": len(stablo_veze),
             "roditelj": {str(q): roditelj[q] for q in range(N)},
             "udaljenost": {str(q): udaljenost[q]
                            for q in range(N)},
             "fali_jos": ["USB ili drugi disk",
                          "RU dolazak", "A B dokaz"]}
    tekst = json.dumps(zapis, ensure_ascii=False, sort_keys=True)
    zapis["sha256"] = hashlib.sha256(tekst.encode("utf-8")).hexdigest()
    with open("bfs_centar_78.json", "w", encoding="utf-8") as f:
        json.dump(zapis, f, ensure_ascii=False, indent=1, sort_keys=True)
    print("snimljeno bfs_centar_78.json sha256", zapis["sha256"])
    print("fali jos", zapis["fali_jos"])
    print("bez posla, bez RU")
    print("SUM zbir naspram SUMA sustanje, kvacica se ne brise")
    print("qp = 1")

if __name__ == "__main__":
    main()