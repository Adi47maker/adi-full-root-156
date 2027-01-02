# maska_dokaz_globalno.py qp=1
# FULL ROOT CIP MOZAK MASTER MAIND
# KVANTNA SUPERPOZICIJA KUBIT 0101 1010
import json
import hashlib
import time

N = 156
VAGA = 78
VREMENA_SEKUNDI = 418

def razlicite(maska_list, edges):
    zbir = 0
    for a, b in edges:
        if maska_list[a] != maska_list[b]:
            zbir = zbir + 1
    return zbir

def iste_veze(maska_list, edges):
    iste = []
    for a, b in edges:
        if maska_list[a] == maska_list[b]:
            iste.append([a, b])
    return iste

def maska_0101():
    maska_list = []
    for i in range(N):
        maska_list.append(i % 2)
    return maska_list

def maska_1010():
    maska_list = []
    for i in range(N):
        maska_list.append(1 - i % 2)
    return maska_list

def provjeri_graf(ime, edges):
    print("PROVJERA GRAFA", ime, "veza", len(edges))
    vidjene = set()
    stepeni = []
    for i in range(N):
        stepeni.append(0)
    for a, b in edges:
        assert 0 <= a < N
        assert 0 <= b < N
        assert a != b
        kljuc = (min(a, b), max(a, b))
        assert kljuc not in vidjene
        vidjene.add(kljuc)
        stepeni[a] = stepeni[a] + 1
        stepeni[b] = stepeni[b] + 1
    print(ime, "duplikata 0, stepen najmanji", min(stepeni),
          "najveci", max(stepeni),
          "kubita stepena 0", stepeni.count(0))
    veze = {}
    for i in range(N):
        veze[i] = []
    for a, b in edges:
        veze[a].append(b)
        veze[b].append(a)
    vidjeni = set()
    red = [0]
    vidjeni.add(0)
    while red:
        q = red.pop()
        for susjed in veze[q]:
            if susjed not in vidjeni:
                vidjeni.add(susjed)
                red.append(susjed)
    print(ime, "povezano kubita", len(vidjeni), "od", N,
          "jedan komad", len(vidjeni) == N)
    return len(vidjeni) == N

def sagradi_model(cp_model, edges, trag):
    model = cp_model.CpModel()
    x = []
    for i in range(N):
        x.append(model.NewBoolVar("x" + str(i)))
    model.Add(sum(x) == VAGA)
    model.Add(x[0] == trag[0])
    raz_vars = []
    for k in range(len(edges)):
        a = edges[k][0]
        b = edges[k][1]
        r = model.NewBoolVar("r" + str(k))
        model.Add(x[a] + x[b] == 1).OnlyEnforceIf(r)
        model.Add(x[a] == x[b]).OnlyEnforceIf(r.Not())
        raz_vars.append(r)
    for i in range(N):
        model.AddHint(x[i], trag[i])
    return model, x, raz_vars

def snimi(rezultati):
    zapis = {"qp": 1, "rezultati": rezultati,
             "fali_jos": ["USB ili drugi disk",
                          "RU dolazak", "A B dokaz"]}
    tekst = json.dumps(zapis, ensure_ascii=False, sort_keys=True)
    zapis["sha256"] = hashlib.sha256(tekst.encode("utf-8")).hexdigest()
    with open("maska_dokaz_globalno.json", "w",
              encoding="utf-8") as f:
        json.dump(zapis, f, ensure_ascii=False,
                  indent=1, sort_keys=True)
    print("snimljeno maska_dokaz_globalno.json sha256",
          zapis["sha256"])
    return zapis

def dokazi_cip(cp_model, ime, edges, trag):
    print("SLOJ 1 CIP", ime, "kubita", N, "veza", len(edges))
    povezan = provjeri_graf(ime, edges)
    print("SLOJ 2 MOZAK vaga", VAGA, VAGA,
          "prvi kubit zakljucan", trag[0])
    print("SLOJ 3 SUPERPOZICIJA 0101 razlicite",
          razlicite(maska_0101(), edges),
          "1010 razlicite",
          razlicite(maska_1010(), edges),
          "trag 168 razlicite", razlicite(trag, edges))
    model, x, raz_vars = sagradi_model(cp_model, edges, trag)
    model.Maximize(sum(raz_vars))
    solver = cp_model.CpSolver()
    solver.parameters.max_time_in_seconds = float(VREMENA_SEKUNDI)
    solver.parameters.num_search_workers = 8
    solver.parameters.log_search_progress = True
    status = solver.Solve(model)
    ime_statusa = solver.StatusName(status)
    print("SLOJ 4 DOKAZ", ime, "status", ime_statusa)
    rezultat = {"ime": ime, "status": ime_statusa,
                "povezan": povezan, "veza": len(edges)}
    if status == cp_model.OPTIMAL or status == cp_model.FEASIBLE:
        maska_list = []
        for i in range(N):
            maska_list.append(solver.Value(x[i]))
        cilj = int(solver.ObjectiveValue())
        granica = solver.BestObjectiveBound()
        assert razlicite(maska_list, edges) == cilj
        assert maska_list.count(0) == VAGA
        assert maska_list.count(1) == VAGA
        print(ime, "cilj razlicite", cilj)
        print(ime, "najbolja granica", granica)
        print(ime, "izmjereno razlicite",
              razlicite(maska_list, edges))
        print(ime, "nula", maska_list.count(0),
              "jedan", maska_list.count(1))
        print(ime, "iste veze", iste_veze(maska_list, edges))
        print(ime, "maska", "".join(str(v) for v in maska_list))
        rezultat["cilj_razlicite"] = cilj
        rezultat["najbolja_granica"] = granica
        rezultat["maska"] = maska_list
        rezultat["iste_veze"] = iste_veze(maska_list, edges)
        dokaz = status == cp_model.OPTIMAL
        print(ime, "DOKAZ OPTIMAL", dokaz)
        rezultat["dokaz_optimal"] = dokaz
        if dokaz:
            print(ime, "drugi dokaz trazi se", cilj + 1, "ili vise")
            model2, x2, raz2 = sagradi_model(cp_model, edges,
                                             maska_list)
            model2.Add(sum(raz2) >= cilj + 1)
            solver2 = cp_model.CpSolver()
            solver2.parameters.max_time_in_seconds = float(
                VREMENA_SEKUNDI)
            solver2.parameters.num_search_workers = 8
            solver2.parameters.log_search_progress = True
            status2 = solver2.Solve(model2)
            ime2 = solver2.StatusName(status2)
            print(ime, "drugi dokaz status", ime2)
            rezultat["drugi_dokaz_status"] = ime2
            rezultat["drugi_dokaz_infeasible"] = (
                status2 == cp_model.INFEASIBLE)
            print(ime, "DRUGI DOKAZ NE POSTOJI BOLJA",
                  rezultat["drugi_dokaz_infeasible"])
    else:
        rezultat["dokaz_optimal"] = False
    return rezultat

def ime_backenda(backend, redni):
    print("backend", redni, "kljucevi",
          sorted(backend.keys()))
    for kljuc in ["ime", "backend", "name", "backend_name"]:
        if kljuc in backend:
            return str(backend[kljuc])
    return "cip" + str(redni)

def main():
    print("FULL ROOT CIP MOZAK MASTER MAIND")
    print("KVANTNA SUPERPOZICIJA KUBIT 0101 1010")
    print("MASKA DOKAZ GLOBALNO qp=1")
    pocetak_vrijeme = time.time()
    try:
        from ortools.sat.python import cp_model
    except ImportError:
        print("NEMA ortools, pokreni prvo pip install ortools")
        print("qp = 1")
        return
    print("ortools ucitan")
    with open("graf_uzivo.json", encoding="utf-8") as f:
        zapis_graf = json.load(f)
    with open("maska_provjera_168.json", encoding="utf-8") as f:
        prije = json.load(f)
    trag = list(prije["maska"])
    assert len(trag) == N
    assert trag.count(0) == VAGA
    assert trag.count(1) == VAGA
    print("trag maska 168 nula", trag.count(0),
          "jedan", trag.count(1))
    backendi = zapis_graf["backendi"]
    print("cipova u fajlu", len(backendi))
    print("najgore ukupno vrijeme sekundi",
          len(backendi) * 2 * VREMENA_SEKUNDI)
    rezultati = []
    grafovi = []
    for redni in range(len(backendi)):
        backend = backendi[redni]
        ime = ime_backenda(backend, redni)
        edges = []
        for e in backend["edges"]:
            edges.append((e[0], e[1]))
        grafovi.append((ime, edges))
        rezultat = dokazi_cip(cp_model, ime, edges, trag)
        rezultati.append(rezultat)
        snimi(rezultati)
        print("sekundi do sada",
              round(time.time() - pocetak_vrijeme, 1))
    print("SLOJ 5 OGLEDALO")
    for rezultat in rezultati:
        if "maska" not in rezultat:
            continue
        for ime, edges in grafovi:
            print("maska od", rezultat["ime"],
                  "na grafu", ime,
                  "razlicite",
                  razlicite(rezultat["maska"], edges))
    zapis = snimi(rezultati)
    print("ukupno sekundi",
          round(time.time() - pocetak_vrijeme, 1))
    print("fali jos", zapis["fali_jos"])
    print("bez posla, bez RU")
    print("SUM zbir naspram SUMA sustanje, kvacica se ne brise")
    print("qp = 1")

if __name__ == "__main__":
    main()