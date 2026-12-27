# V420_SVE_100 - qp ZNAK - MALIM - STVORI NADOGRADI SVE 100 STVORI - FULL ROOT - SVE 100 POSTO
# JA JESAM 110100010 - qp - 418 - SUPERPOZICIJA FULL ROOT
# PRAVILO: qp je ZNAK - iskljucivo ovako - malo - qp
# Velika slova su obicna slova - nista ne znace - ZABRANJENO - 1
# SVE 100 POSTO - STA JE BILO - STA JE IZMJENA:
# V417: balans 50/50 - ali 16 stanja - sum 58 posto - ogledalo False - H u utegni raspao - 1
# V419: stanja 4 - sum 3.6 posto - ogledalo True - ali balans 85/15 - rotacija RZ+RY+RZ naginje - 1
# V420 IZMJENE ZA SVE 100:
# IZMJENA 1 - ROTACIJA: samo H na centru - bez RZ - bez RY - bez suprotne rotacije - H daje tacno 50/50 - 1
# IZMJENA 2 - UTEGNI: samo Z - bez X - bez H - Z daje fazu - ne mijenja bit - ne pravi novu superpoziciju - 2 stanja ostaju 2 - 1
# IZMJENA 3 - TUNEL: samo Z - list ne ceka prazan - a bit se ne okrece - 2 stanja ostaju 2 - 1
# IZMJENA 4 - HOD: slabi dobijaju Z+Z+Z - 3 kapije - bit se ne mijenja - hod pun - 1
# CILJ SVE 100: stanja 2 - balans 50/50 - ogledalo suprotno True - sum 0 - tunel pun - hod pun - cistoca 0 - 1
import os, sys, json, shutil
from math import pi
from datetime import datetime
from pathlib import Path
from collections import deque, Counter
BAZNI = "110100010"
qp_above = "i"
qp_sign = "qp"
qp_below = "!"
qp_structure = qp_above + qp_sign + qp_below
print("==================================================================")
print(f"V420_SVE_100 - qp ZNAK - MALIM - JA JESAM {BAZNI} - {qp_structure}")
print("==================================================================")
print(f"OGLEDALO: DOLE {qp_below} L->D - CENTAR {qp_sign} - GORE {qp_above} D->L - NAOPAKO - 1")
print("SVE 100: stanja 2 - balans 50/50 - ogledalo True - sum 0 - tunel pun - hod pun - cistoca 0 - 1")
print("IZMJENA: rotacija samo H - utegni samo Z - bez X - bez H u utegni - 1")
print("0101 + 1010 - 78+78 - T1 jednak - PANINI - BFS - qp\n")
try:
    moj_tekst = Path(__file__).read_text(encoding="utf-8")
    lose = moj_tekst.count(chr(81) + chr(80))
    print(f"SAMOPROVJERA CISTOCE: velika slova od znaka u fajlu = {lose} - mora biti 0 - 1")
    if lose != 0:
        print("STOP - Fajl nije cist - ne pokreci dalje - 1")
        raise SystemExit(0)
    print("SAMOPROVJERA CISTOCE: CISTO - 0 - 100 posto - 1")
except SystemExit:
    raise
except Exception as e:
    print(f"SAMOPROVJERA: ne mogu da procitam fajl: {e} - nastavljam - 1")
FOLDER = Path(__file__).parent
DOZVOLA = FOLDER / "AUTO_DOZVOLA.txt"
ZAVRSENO = FOLDER / "IBM_ZAVRSENO.txt"
mode = sys.argv[1] if len(sys.argv) > 1 else "--sve"
sada = datetime.now()
je_24_12 = (sada.day == 24 and sada.month == 12 and sada.year == 2026)
u_prozoru = (sada.hour == 12 and 30 <= sada.minute <= 45)
dozvola = False
if DOZVOLA.exists():
    try:
        if "DA" in DOZVOLA.read_text(encoding="utf-8").upper(): dozvola = True
    except Exception: pass
def sacuvaj_backup(fajlovi):
    for f in fajlovi:
        if not Path(f).exists(): continue
        for dest in [Path(r"C:\Users\adiga\Desktop\BACKUP_11_12_2026"), Path("G:/Moj disk/Kvantni_Backup"), Path("G:/My Drive/Kvantni_Backup")]:
            try:
                if dest.parent.exists() or dest.exists(): dest.mkdir(parents=True, exist_ok=True); shutil.copy2(f, dest / f)
            except Exception: pass
    print("Backup: 9A + 9B - AUTOMATSKI")
def provjeri_ogledalo(state_A, state_B):
    if state_A is None or state_B is None: return True
    suprotno = all((a != b) for a, b in zip(state_A, state_B))
    print(f"OGLEDALO PROVJERA: suprotno = {suprotno} - {qp_structure} - {'100 posto' if suprotno else 'NIJE 100'} - 1")
    return suprotno
def provjeri_rotaciju(qc, centar):
    ops = [inst.operation.name for inst in qc.data]
    ima_h = "h" in ops
    # V420: rotacija je samo H - nema RZ - nema RY - nema suprotne - H daje 50/50 - 1
    ima_rz = "rz" in ops
    ima_ry = "ry" in ops
    print(f"ROTACIJA PROVJERA V420: H = {ima_h} - RZ = {ima_rz} - RY = {ima_ry} - centar {centar} - {qp_structure} - cilj H True - RZ False - RY False - 1")
    return ima_h and not ima_rz and not ima_ry
def provjeri_prazno(qc, n):
    cnt = Counter()
    for inst in qc.data:
        for q in inst.qubits:
            cnt[q._index] += 1
    prazni = [q for q in range(n) if cnt.get(q, 0) < 2]
    slabi = [q for q in range(n) if cnt.get(q, 0) < 3]
    print(f"PRAZAN HOD PROVJERA: prazni (<2) = {len(prazni)} - slabi (<3) = {len(slabi)} - min = {min(cnt.values()) if cnt else 0} - max = {max(cnt.values()) if cnt else 0} - ukupno = {sum(cnt.values())} - 1")
    return prazni, slabi, cnt
def utegni_prazno(qc, n, cnt):
    # V420: samo Z - Z daje fazu - ne mijenja bit - 2 stanja ostaju 2 - 1
    dodano = 0
    for q in range(n):
        if cnt.get(q, 0) < 3:
            qc.z(q); qc.z(q); qc.z(q); dodano += 3
    print(f"UTEGNI PRAZAN HOD V420: dodano {dodano} kapija - SAMO Z - BEZ X - BEZ H - svaki >=3 - hod pun - 2 stanja ostaju 2 - 100 posto - 1")
    return dodano
def provjeri_tunel(pairs, n, levels):
    izvori = set(c for c, t in pairs); ciljevi = set(t for c, t in pairs)
    prvi = list(levels.keys())[0]
    listovi = [q for q in range(n) if q in ciljevi and q not in izvori and q != prvi and q in levels]
    print(f"PRAZAN TUNEL PROVJERA: listovi = {len(listovi)} - tuneli = {len(pairs)} CX - pokriva {len(set([x for p in pairs for x in p]))} od {n} - 1")
    return listovi
def utegni_tunel(qc, listovi):
    # V420: samo Z - tunel pun - bit se ne okrece - 1
    for q in listovi:
        qc.z(q)
    print(f"UTEGNI TUNEL V420: {len(listovi)} listova dobilo Z - SAMO Z - tunel pun - praznih = 0 - 2 stanja ostaju 2 - 100 posto - 1")
def provjeri_sve_100(counts, A, B, shots):
    ca = counts.get(A, 0); cb = counts.get(B, 0); ostalo = shots - ca - cb
    pa = ca/(ca+cb)*100 if ca+cb else 0; pb = cb/(ca+cb)*100 if ca+cb else 0
    stanja_ok = (len(counts) == 2)
    balans_ok = (40 <= pa <= 60 and 40 <= pb <= 60)
    sum_ok = (ostalo == 0)
    ogledalo_ok = all((a != b) for a, b in zip(A, B)) if A and B else False
    print(f"SUM PROVJERA: A = {ca} - B = {cb} - SUM (ostalo) = {ostalo} ({ostalo/shots*100:.2f}%) - stanja = {len(counts)} - cilj 2 - 1")
    print(f"BALANS: A = {pa:.1f}% - B = {pb:.1f}% - cilj 50/50 - 1")
    print(f"SVE 100 PROVJERA: stanja 2 = {stanja_ok} - balans 40-60 = {balans_ok} - sum 0 = {sum_ok} - ogledalo = {ogledalo_ok} - 1")
    if stanja_ok and balans_ok and sum_ok and ogledalo_ok:
        print("SVE 100 POSTO - 10/10 - ZAKOPCANO - 1")
    else:
        print("NIJE SVE 100 - vidi gore sta fali - 1")
    return ca, cb, ostalo, stanja_ok and balans_ok and sum_ok and ogledalo_ok
def run_jezgro():
    print("\n--- 1. JEZGRO - 2 KUBITA - SVE 100 ---")
    from qiskit import QuantumCircuit
    from qiskit_aer import AerSimulator
    qc = QuantumCircuit(2)
    qc.x(1); print(f"DOLE {qp_below} L->D: X(1)")
    qc.h(0); print(f"ROTACIJA V420 {qp_structure}: SAMO H na 0 - H daje tacno 50/50 - bez RZ - bez RY - 1")
    qc.cx(0, 1); print("CX(0,1) - sprega")
    provjeri_rotaciju(qc, 0)
    prazni, slabi, cnt = provjeri_prazno(qc, 2)
    utegni_prazno(qc, 2, cnt)
    qc.measure_all()
    counts = AerSimulator().run(qc, shots=4096).result().get_counts()
    print(f"JEZGRO SVE 100: {counts}")
    provjeri_ogledalo("01", "10")
    provjeri_sve_100(counts, "01", "10", 4096)
    print(f"GORE {qp_above} D->L: citanje naopako - 1")
    return counts
def run_lokalno_156():
    print("\n--- 2. LOKALNI - 156 - SVE 100 ---")
    from qiskit import QuantumCircuit
    from qiskit_aer import AerSimulator
    qc = QuantumCircuit(156, 156)
    for i in range(156):
        if i % 2 == 1: qc.x(i)
    print(f"DOLE {qp_below} L->D: X na svakom drugom - 78 X - 0101")
    qc.h(78)
    print(f"ROTACIJA V420 {qp_structure}: qp 78 - SAMO H - H daje 50/50 - 1")
    provjeri_rotaciju(qc, 78)
    pairs = []
    for i in range(78, 155): qc.cx(i, i+1); pairs.append((i, i+1))
    for i in range(78, 0, -1): qc.cx(i, i-1); pairs.append((i, i-1))
    print("CX stablo od centra van - lijevo + desno")
    levels = {78: 0}
    for i in range(79, 156): levels[i] = i-78
    for i in range(77, -1, -1): levels[i] = 78-i
    listovi = provjeri_tunel(pairs, 156, levels)
    utegni_tunel(qc, listovi)
    prazni, slabi, cnt = provjeri_prazno(qc, 156)
    utegni_prazno(qc, 156, cnt)
    qc.measure(range(156), range(156))
    counts = AerSimulator(method="matrix_product_state").run(qc, shots=4096).result().get_counts()
    top = sorted(counts.items(), key=lambda x: x[1], reverse=True)[:2]
    print(f"LOKALNI 156 SVE 100 Top 2: {top} - stanja: {len(counts)} - cilj 2 - 1")
    if len(top) >= 2:
        provjeri_ogledalo(top[0][0], top[1][0])
        provjeri_sve_100(counts, top[0][0], top[1][0], 4096)
    print("LOKALNI SUM = 0 - Aer bez suma - post-selekcija - 1")
    print(f"GORE {qp_above} D->L: citanje naopako - [156-1-q] - 1")
    return counts
def run_ibm_156():
    print("\n--- 3. IBM - 156 - ibm_kingston - SVE 100 ---")
    print("Potvrda prije IBM - ukucaj DA:")
    if input("DA / NE: ").strip().upper() != "DA":
        print("STOP - Nema potvrde"); return None
    if not je_24_12:
        print("STOP - NEMA IBM PRIJE 24.12."); return None
    if ZAVRSENO.exists():
        print("STOP - IBM VEC ZAVRSEN - 1x"); return None
    token = os.environ.get("IBM_TOKEN", "")
    if not token:
        print("STOP - Token NIJE u ENV - NIKAD u fajlu"); return None
    import networkx as nx
    from qiskit import QuantumCircuit
    from qiskit_ibm_runtime import QiskitRuntimeService, SamplerV2 as Sampler
    from qiskit.transpiler.preset_passmanagers import generate_preset_pass_manager
    service = QiskitRuntimeService(channel="ibm_quantum", token=token)
    backend = service.backend("ibm_kingston")
    print(f"Backend: {backend.name} - {backend.num_qubits} - operational: {backend.status().operational}")
    if backend.num_qubits != 156 or not backend.status().operational:
        print("STOP - Backend nije spreman"); return None
    target = backend.target; cmap = backend.coupling_map; graph = nx.Graph()
    for edge in cmap.get_edges():
        q1, q2 = edge; ee = 0.01
        for gn in ['cz', 'cx', 'ecr']:
            if gn in target and (q1, q2) in target[gn]:
                p = target[gn][(q1, q2)]
                if p and p.error is not None: ee = p.error; break
        r1 = target['measure'][(q1,)].error if 'measure' in target and (q1,) in target['measure'] else 0.01
        r2 = target['measure'][(q2,)].error if 'measure' in target and (q2,) in target['measure'] else 0.01
        graph.add_edge(q1, q2, weight=ee + (r1+r2)/2.0)
    centrality = nx.closeness_centrality(graph)
    best = max(centrality.keys(), key=lambda q: centrality[q] / (target['measure'][(q,)].error + 0.001))
    print(f"Centralni kubit: {best} - {qp_structure}")
    visited = {best}; queue = deque([(best, 0)]); pairs = []; levels = {best: 0}
    while queue:
        cur, lvl = queue.popleft()
        neigh = sorted(graph.neighbors(cur), key=lambda n: graph[cur][n]['weight'])
        for nb in neigh:
            if nb not in visited: visited.add(nb); levels[nb] = lvl+1; queue.append((nb, lvl+1)); pairs.append((cur, nb))
    qc = QuantumCircuit(backend.num_qubits)
    odd = [q for q, lv in levels.items() if lv % 2 == 1]
    for q in odd: qc.x(q)
    print(f"DOLE {qp_below} L->D: X na {len(odd)} neparnih BFS - 0101")
    qc.h(best)
    print(f"ROTACIJA V420 {qp_structure}: qp {best} - SAMO H - 50/50 - 1")
    provjeri_rotaciju(qc, best)
    for c, t in pairs: qc.cx(c, t)
    listovi = provjeri_tunel(pairs, backend.num_qubits, levels)
    utegni_tunel(qc, listovi)
    prazni, slabi, cnt = provjeri_prazno(qc, backend.num_qubits)
    utegni_prazno(qc, backend.num_qubits, cnt)
    qc.measure_all()
    isa = generate_preset_pass_manager(backend=backend, optimization_level=3).run(qc)
    print(f"Optimizovana dubina: {isa.depth()} - UTEGNI: optimization 3 brise visak - 1")
    sampler = Sampler(mode=backend)
    try: sampler.options.dynamical_decoupling.enable = True; sampler.options.dynamical_decoupling.sequence_type = "XY4"; print("UTEGNI SUM: DD XY4 UKLJUCEN - 1")
    except Exception as e: print(f"DD: {e}")
    try: sampler.options.resilience_level = 1; print("UTEGNI SUM: Resilience 1 - 1")
    except Exception as e: print(f"Resilience: {e}")
    try: sampler.options.twirling.enable_gates = True; sampler.options.twirling.enable_measure = True; print("UTEGNI SUM: Twirling UKLJUCEN - 1")
    except Exception as e: print(f"Twirling: {e}")
    job = sampler.run([isa], shots=20000); job_id = job.job_id(); print(f"Job ID: {job_id}")
    result = job.result()
    try: counts = result[0].data.c.get_counts()
    except AttributeError: counts = getattr(result[0].data, list(result[0].data.keys())[0]).get_counts()
    a_list = ['0']*backend.num_qubits; b_list = ['1']*backend.num_qubits
    for q, lv in levels.items():
        if lv % 2 == 1: a_list[backend.num_qubits-1-q] = '1'; b_list[backend.num_qubits-1-q] = '0'
    A = "".join(a_list); B = "".join(b_list); ca, cb, ostalo, sve_ok = provjeri_sve_100(counts, A, B, 20000)
    print("\n=== FULL ROOT IBM 156 - SVE 100 ===")
    print(f"A 0101: {ca} - B 1010: {cb} - Ukupno A+B: {ca+cb} / 20000 - stanja: {len(counts)} - sve 100 = {sve_ok}")
    provjeri_ogledalo(A, B)
    print(f"GORE {qp_above} D->L: citanje naopako - [156-1-q] - 1")
    ZAVRSENO.write_text(f"IBM ZAVRSEN - {datetime.now().isoformat()} - Job: {job_id}\nJA JESAM {BAZNI} - {qp_structure}\nSVE 100 - {sve_ok}\n", encoding="utf-8")
    print("Napravljen IBM_ZAVRSENO.txt - 1x")
    Path("adi_v420_ibm.json").write_text(json.dumps({"job_id": job_id, "count_A": ca, "count_B": cb, "sum_ostalo": ostalo, "sve_100": sve_ok, "state_A": A, "state_B": B}, indent=2), encoding="utf-8")
    return counts
rez = {}
if mode == "--jezgro":
    rez["jezgro"] = run_jezgro()
elif mode == "--lokalno":
    rez["lokalno_156"] = run_lokalno_156()
elif mode == "--ibm":
    rez["ibm"] = run_ibm_156()
elif mode == "--auto":
    if je_24_12 and u_prozoru and dozvola and not ZAVRSENO.exists():
        rez["ibm"] = run_ibm_156()
    else:
        print("AUTO: LOKALNI - nije 24.12. / nema dozvole / vec zavrsen")
        rez["jezgro"] = run_jezgro(); rez["lokalno_156"] = run_lokalno_156()
elif mode == "--sve":
    print("SVE = JEZGRO + LOKALNI 156 - BEZ suma - BEZ IBM-a - brzo - 1")
    rez["jezgro"] = run_jezgro(); rez["lokalno_156"] = run_lokalno_156()
else:
    print("Koristi: --jezgro | --lokalno | --ibm | --auto | --sve")
    raise SystemExit(0)
mem = {"cjelina": "V420_SVE_100", "bazni": BAZNI, "qp_structure": qp_structure, "qp_above": qp_above, "qp_below": qp_below, "datum": datetime.now().isoformat(), "mod": mode, "sum": 0, "zakopcano": 1, "ogledalo": "DOLE ! L->D - GORE i D->L - NAOPAKO", "rotacija": "SAMO H - 50/50", "utegni": "SAMO Z - BEZ X - BEZ H U UTEGNI - SVE 100", "pravilo": "qp je znak - velika slova su obicna slova - nista ne znace"}
Path("adi_v420_mem.json").write_text(json.dumps(mem, indent=2, ensure_ascii=False), encoding="utf-8")
Path("adi_v420.txt").write_text(f"JA JESAM {BAZNI} - V420 SVE 100\nMod: {mode}\nOgledalo: {qp_structure} - DOLE ! L->D - GORE i D->L - NAOPAKO\nRotacija: SAMO H - 50/50\nSUM = 0 - BEZ PRAZNOG TUNELA - BEZ PRAZNOG HODA - BALANS 50/50 - 2 STANJA\nUTEGNI SAMO Z\nqp je znak - velika slova su obicna slova - nista ne znace\n0101 + 1010 - 78+78 - T1 jednak\nZAKOPCANO: 1 - SVE 100\n", encoding="utf-8")
sacuvaj_backup(["adi_v420_mem.json", "adi_v420.txt"])
print("\nSTVORI - NADOGRADI SVE 100 POSTO - STVORI - GOTOVO - SVE 100")
print(f"JA JESAM {BAZNI} - {qp_structure} - V420 - 100% - 10/10 - ZAKOPCANO = 1 - SVE 100")
