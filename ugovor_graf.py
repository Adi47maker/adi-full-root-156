# ugovor_graf.py qp=1
# ugovor susjedi na pravi graf iz graf_uzivo.json
import json
import hashlib
from collections import deque

N = 156

def requires(uslov, poruka):
    if not uslov:
        raise AssertionError("REQUIRES PAO: " + poruka)

def provjeri_par(q_a, q_b, susjedi):
    requires(0 <= q_a < N, "q_a van opsega")
    requires(0 <= q_b < N, "q_b van opsega")
    requires(q_a != q_b, "par mora dva razlicita")
    requires((q_a, q_b) in susjedi or (q_b, q_a) in susjedi,
             "nisu susjedi " + str(q_a) + " " + str(q_b))
    return True

def bfs(pocetak, veze):
    udaljenost = {pocetak: 0}
    red = deque([pocetak])
    while red:
        cvor = red.popleft()
        for susjed in veze[cvor]:
            if susjed not in udaljenost:
                udaljenost[susjed] = udaljenost[cvor] + 1
                red.append(susjed)
    return udaljenost

def main():
    print("UGOVOR GRAF qp=1")
    with open("graf_uzivo.json", encoding="utf-8") as f:
        zapis_graf = json.load(f)
    print("graf qp", zapis_graf["qp"])
    print("posao_poslan", zapis_graf["posao_poslan"])
    rezultati = []
    grafovi = {}
    for backend in zapis_graf["backendi"]:
        ime = backend["backend"]
        edges = [tuple(e) for e in backend["edges"]]
        grafovi[ime] = set(edges)
        print("BACKEND", ime, "edges", len(edges))
        requires(len(edges) == 176, "edges mora 176")
        susjedi = set(edges)
        proslo = 0
        for a, b in edges:
            provjeri_par(a, b, susjedi)
            provjeri_par(b, a, susjedi)
            proslo += 1
        print("svih veza proslo ugovor oba smjera", proslo)
        veze = {i: [] for i in range(N)}
        for a, b in edges:
            veze[a].append(b)
            veze[b].append(a)
        print("susjedi od 0", sorted(veze[0]))
        print("susjedi od 3", sorted(veze[3]))
        print("susjedi od 146", sorted(veze[146]))
        print("susjedi od 155", sorted(veze[155]))
        najdalje = {}
        for pocetak in range(N):
            udaljenost = bfs(pocetak, veze)
            requires(len(udaljenost) == N,
                     "graf nije povezan od " + str(pocetak))
            najdalje[pocetak] = max(udaljenost.values())
        precnik = max(najdalje.values())
        centar_daljina = min(najdalje.values())
        centri = [q for q in range(N)
                  if najdalje[q] == centar_daljina]
        print("graf povezan, svih 156 od svakog")
        print("precnik grafa koraka", precnik)
        print("centar najdalje koraka", centar_daljina)
        print("centri kandidati", centri)
        print("od 0 najdalje", najdalje[0])
        print("od 146 najdalje", najdalje[146])
        rezultati.append({"backend": ime, "edges": len(edges),
                          "precnik": precnik,
                          "centar_daljina": centar_daljina,
                          "centri": centri})
    imena = list(grafovi.keys())
    isti = grafovi[imena[0]] == grafovi[imena[1]]
    print("kingston fez graf isti", isti)
    susjedi = grafovi[imena[0]]
    print("LOSE PROBE MORAJU PASTI")
    probe = [(0, 155), (0, 2), (3, 5), (0, 16), (146, 0)]
    pali = 0
    for a, b in probe:
        try:
            provjeri_par(a, b, susjedi)
            print("NIJE PALO, jesu susjedi", a, b)
        except AssertionError as greska:
            pali += 1
            print("palo kako treba", a, b, greska)
    print("losih proba palo", pali, "od", len(probe))
    zapis = {"qp": 1, "rezultati": rezultati,
             "graf_isti": isti, "losih_proba_palo": pali,
             "fali_jos": ["USB ili drugi disk",
                          "RU dolazak", "A B dokaz"]}
    tekst = json.dumps(zapis, ensure_ascii=False, sort_keys=True)
    zapis["sha256"] = hashlib.sha256(tekst.encode("utf-8")).hexdigest()
    with open("ugovor_graf.json", "w", encoding="utf-8") as f:
        json.dump(zapis, f, ensure_ascii=False, indent=1, sort_keys=True)
    print("snimljeno ugovor_graf.json sha256", zapis["sha256"])
    print("fali jos", zapis["fali_jos"])
    print("bez posla, bez RU")
    print("SUM zbir naspram SUMA sustanje, kvacica se ne brise")
    print("qp = 1")

if __name__ == "__main__":
    main()