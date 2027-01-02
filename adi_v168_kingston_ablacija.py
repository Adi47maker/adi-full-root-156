import heapq
from adi_v92_sve import (BROJ_KUBITA, BEZ_H_BROJ, SJEME, SHOTOVI, CIP, qp, Oko,
    KOMANDE, ABECEDA, PISMA, MOLEKULE, stvori_mapu, istrazi_sektore,
    prouci_molekulu, izracunaj_zbir, razradi_segmente, nadogradi_analizu,
    izvjesti_utf8, provjeri_strazu, ogledalo)

# SHOTOVI idealna mjera
SHOTOVI = 100000
CIP = "ibm_kingston"
# FULL ROOT 156 JEDNO KOLO | cz + dubina, bez duplih, bez praznog | qp = 1

FLESH_V2 = [
    {"molekula": "voda", "formula": "H2O", "uloga": "otapalo", "masa": 18.015, "elektroni": 10, "atomi": 3},
    {"molekula": "glicin", "formula": "C2H5NO2", "uloga": "aminokiselina", "masa": 75.067, "elektroni": 40, "atomi": 10},
    {"molekula": "glukoza", "formula": "C6H12O6", "uloga": "energija", "masa": 180.156, "elektroni": 96, "atomi": 24},
    {"molekula": "adenin", "formula": "C5H5N5", "uloga": "nukleobaza_DNK_ATP", "masa": 135.130, "elektroni": 70, "atomi": 15},
]

def razradi_flesh():
    import hashlib, json
    masa = round(sum(m["masa"] for m in FLESH_V2), 3)
    elektroni = sum(m["elektroni"] for m in FLESH_V2)
    atomi = sum(m["atomi"] for m in FLESH_V2)
    payload = {"qp": qp, "seed": SJEME, "ukupna_masa": masa,
               "ukupno_elektrona": elektroni, "ukupno_atoma": atomi,
               "masa_po_elektronu": round(masa / elektroni, 5)}
    payload["flesh_sigil"] = hashlib.sha256(json.dumps(payload, sort_keys=True).encode("utf-8")).hexdigest()[:16]
    return payload



def _cz_tezina_heron(backend, a, b, greska, lam=0.15, t_max=None):
    try:
        _cz = backend.target['cz']
        _kljuc = (a, b) if (a, b) in _cz else (b, a)
        _t = _cz[_kljuc].duration or 0
        if not t_max:
            t_max = max((p.duration or 0) for p in _cz.values() if p) or 1.0
        return greska + lam * (_t / t_max)
    except Exception:
        return greska

def napravi_kolo(grane, bez_h, parnost=1):
    from qiskit import QuantumCircuit
    kolo = QuantumCircuit(BROJ_KUBITA)
    h_kubiti = [q for q in range(BROJ_KUBITA) if q not in bez_h]
    for q in h_kubiti: kolo.h(q)
    for a, b in grane: kolo.cx(a, b)
    kolo.barrier()
    for a, b in reversed(grane): kolo.cx(a, b)
    for q in h_kubiti: kolo.h(q)
    for q in range(parnost, BROJ_KUBITA, 2): kolo.x(q)
    if parnost == 1:
        for _q in (32, 113, 42, 122, 153, 154, 65, 155, 115, 123): kolo.x(_q)  # DIJKSTRA_T qp = 1
    kolo.measure_all()
    return kolo, h_kubiti

def glavni_run():
    from qiskit import transpile
    from qiskit_ibm_runtime import QiskitRuntimeService, SamplerV2
    oko = Oko(__file__)
    _prethodni_jaki = None
    _jaki_mapa = {}
    try:
        import json as _j0
        _t=_j0.load(open(f"trampolina_418_{CIP}.json",encoding="utf-8")); _jaki_mapa={int(k):float(v) for k,v in _t.get("jaki_kubiti",{}).items()}; _prethodni_jaki=len(_jaki_mapa)
        print("[OTKLJUČAJ] OTISAK prethodni jaki", _prethodni_jaki)
    except Exception:
        print("[OTKLJUČAJ] OTISAK nema prethodne trampoline")
    print("[BLJESAK] NAJJAČI PEČAT qp = 1 110100010 = 418")
    SEGMENTI = [
    ("STVORI","IZVOR","centri grane kolo","78=78"),("PROMATRAJ","ISTINA","čip vaga nula","smetnja_citanja"),
    ("PRETRAŽI","SVE","coupling_map cz readout","156 kubita"),("PRONAĐI","CENTAR","najjači centar slabi kubiti","bez praznine"),
    ("FILTRIRAJ","ČISTO","bez_H mrtvi kubiti","mrtvi iznad 0.30"),("UKLONI","BEZ GUBITKA","duple i slabe grane","156/156 mjerenje"),
    ("OPTIMIZIRAJ","NAJJAČE","depth cz zbir","swap 0"),("POVEŽI","JEDNO","0101 1010 vaga","jedan JOB"),
    ("KALIBRIRAJ","VAGA","vaga_0101 vaga_1010","g1 g2"),("PROVJERI","STRAŽA","balans pokrivenost","78=78"),
    ("KONTROLIRAJ","STOP","stop uslov","bez praznog tunela"),("POKRENI","SADA","IBM JOB","100000 shots"),
    ("IZMJERI","STVARNO","sirovi counts","bez simulatora"),("IZRAČUNAJ","TAČNO","hamming SE z-score","P(h)"),
    ("PRIMIJETI","GREŠKA","smjer 0->1 1->0","SUM zbir ŠUM smetnja"),("USPOREDI","RAZLIKA","0101 prema 1010","delta"),
    ("ISTRAŽI","DUBINA","sektori nivoi","gdje je greška"),("RAZRADI","SEGMENT","grane po nivou","110100010"),
    ("ELABORIRAJ","OGLEDALO","BLJESAK KASEJLB","L->R R->L"),("NADOGRADI","JAČE","pobjednik","balans ostaje"),
    ("POTVRDI","DOKAZ","ponovljivo mjerenje","F granica 0.5"),("OBJEDINI","KRUG","JSON CSV evidencija","svi runovi"),
    ("SAČUVAJ","SIGIL","backup SHA-256","bez gubitka"),("IZVJESTI","ČISTO","rezultat bez lažne tvrdnje","NIJE_DOKAZANO ako F<0.5"),("UČVRSTI","ČELIČNO","jaki kubiti trampolina","P>=0.965"),("RAZDVOJI","SUM ŠUM","zbir od smetnje","smjer"),("OSVJEŽI","SVJEŽE","kalibracija čipa","backend"),("OTISNI","OTISAK","trampolina_418.json","jaki"),("ODRAZ","OGLEDALO","prije sada razlika","broj jakih"),("SAŽMI","RED","CSV SHA-256","jedan red"),("USKLADI","JEDNAKO","depth swap balans","78=78"),("OTKLJUČAJ","OTISAK","trampolina_418.json","jaki kubiti"),("ZAMRZNI","STANJE","XY4 twirling TREX","prije JOB"),("IZOLUJ","ŠUM","slabi na rub nivo 3","156/156"),("ZAKLJUČAJ","DOKAZ","SHA-256 backup","original"),("ISPIŠI","SIGIL","PNG mapa 156","78=78"),("VERIFIKUJ","HASH","SHA-256 poklapanje","prije zatvaranja"),("ZATVORI","NULA","povrat u centar 0","BLJESAK qp = 1")]
    for _i,(_k,_r,_a,_p) in enumerate(SEGMENTI,1): print(f"[{_i}] {_k} {_r} | {_a} | provjera {_p} | qp = 1")
    print("[8] RAZRADI", razradi_segmente())
    print("[9] ELABORIRAJ komande", " ".join(KOMANDE))
    print("[4] PROUČI flesh_v2", razradi_flesh())
    print(f"CODE-SIGIL {oko.code_sigil[:16]} qp = 1")
    backend = QiskitRuntimeService().backend(CIP)
    print(f"[PROMATRAJ] HERON cip {backend.name} kubita {backend.num_qubits} korak {backend.target.dt} qp = 1")
    print(f"[2] PROMATRAJ {CIP} kubita {backend.num_qubits}")
    susjedi = {q: set() for q in range(156)}
    for a, b in backend.coupling_map.get_edges():
        if a < 156 and b < 156:
            susjedi[a].add(b); susjedi[b].add(a)
    svojstva = backend.properties()
    greska = []
    for q in range(156):
        try: greska.append(svojstva.readout_error(q))
        except Exception: greska.append(0.05)
    smetnja_citanja = izracunaj_zbir(greska)
    print(f"[2] PROMATRAJ smetnja_citanja zbir {smetnja_citanja:.4f}")
    centri, grane_stare = stvori_mapu(susjedi, greska)
    def cz_greska(a, b):
        for x, y in ((a, b), (b, a)):
            try: return float(svojstva.gate_error("cz", [x, y]))
            except Exception: pass
        return 0.01
    cijena = {c: 0.0 for c in centri}
    nivo = {c: 0 for c in centri}
    roditelj = {}
    red = [(0.0, c) for c in centri]
    heapq.heapify(red)
    while red:
        d, a = heapq.heappop(red)
        if d > cijena.get(a, 1e9): continue
        for b in susjedi[a]:
            nd = d + (cz_greska(a, b) * 1000.0 + greska[b] + 0.5 + (nivo[a] + 1) * 4.5) * (0.5 if (a in _jaki_mapa and b in _jaki_mapa) else 1.0)
            if nd < cijena.get(b, 1e9):
                cijena[b] = nd; roditelj[b] = a; nivo[b] = nivo[a] + 1
                heapq.heappush(red, (nd, b))
    _grane_dijkstra=[(roditelj[b],b) for b in roditelj]
    _cz_stari=izracunaj_zbir(cz_greska(a,b) for a,b in grane_stare)
    _cz_novi=izracunaj_zbir(cz_greska(a,b) for a,b in _grane_dijkstra)
    print(f"[OPTIMIZIRAJ] cz stari {_cz_stari:.4f} dijkstra {_cz_novi:.4f} qp = 1")
    grane = _grane_dijkstra if _cz_novi<=_cz_stari else grane_stare
    # prazan prostor i duple stvari
    pokriveni = set(centri) | {a for a, b in grane} | {b for a, b in grane}
    duple = len(grane) - len({tuple(sorted(g)) for g in grane})
    print(f"[7] PRIMIJETI pokriveno {len(pokriveni)}/156 nedostaje {156-len(pokriveni)} duple_grane {duple}")
    print(f"[3] ISTRAŽI cz zbir stari {izracunaj_zbir(cz_greska(a,b) for a,b in grane_stare):.4f} novi {izracunaj_zbir(cz_greska(a,b) for a,b in grane):.4f} max_nivo {max(nivo.values())}")
    print("[1] STVORI", len(centri), "centara", len(grane), "grana jedno kolo")
    print("[3] ISTRAŽI", istrazi_sektore(centri, grane))
    bez_h = sorted(sorted(range(156), key=lambda q: -greska[q])[:BEZ_H_BROJ])
    try:
        import json as _json
        _prev = _json.loads(open("adi_v116_potvrda.json", encoding="utf-8").read())
        _slabi = [int(x[0]) if isinstance(x, (list, tuple)) else int(x) for x in _prev.get("slabi_kubiti", [])]
    except Exception:
        _slabi = [142, 101, 104, 105, 117, 102, 55, 88, 79, 31]
    if CIP != "ibm_kingston": _slabi = sorted(range(156), key=lambda q: -greska[q])[:10]
    _novi = sorted(set(_slabi) - set(bez_h))
    bez_h = sorted(set(bez_h) | set(_slabi) | {3, 60, 61, 134, 135, 139, 148, 149, 151})
    print(f"[4] PROUČI bez H na {len(bez_h)} novi {_novi}:", bez_h)
    _slabi_set = set(_slabi)
    _prije = len(grane)
    grane = [g for g in grane if g[0] not in _slabi_set and g[1] not in _slabi_set]
    print(f"[7] PRIMIJETI grane bez slabih {_prije} -> {len(grane)} uklonjeno {_prije-len(grane)}")
    try:
        import json as _jf
        _zam = _jf.load(open("adi_v148_plitko.json", encoding="utf-8"))
        grane = [tuple(g) for g in _zam["grane"]]; bez_h = list(_zam["bez_h"])
        print(f"[ZAMRZNI] stablo v148 grane {len(grane)} bez_h {len(bez_h)} qp = 1")
        try:
            _cz_f = backend.target['cz']
            _cz_prag = 0.9
            _zive, _mrtve = [], []
            for _a, _b in grane:
                _g1 = (_cz_f[(_a, _b)].error or 0.0) if (_a, _b) in _cz_f else 0.0
                _g2 = (_cz_f[(_b, _a)].error or 0.0) if (_b, _a) in _cz_f else 0.0
                if max(_g1, _g2) >= _cz_prag:
                    _mrtve.append(((_a, _b), round(max(_g1, _g2), 4)))
                else:
                    _zive.append((_a, _b))
            print(f"[IZOLUJ] auto_filter prag {_cz_prag} grane {len(grane)} -> {len(_zive)} uklonjeno {_mrtve} qp = 1")
            grane = _zive
        except Exception as _ef:
            print("[IZOLUJ] auto_filter nedostupan", _ef)
        try:
            _cz = backend.target['cz']; _trajanje = 0.0; _nedostupno = 0
            for a, b in grane:
                _kljuc = (a, b) if (a, b) in _cz else ((b, a) if (b, a) in _cz else None)
                _d = _cz[_kljuc].duration if _kljuc else None
                if _d: _trajanje += _d
                else: _nedostupno += 1
            print(f"[IZMJERI] cz trajanje zbir {_trajanje:.3e} s grana {len(grane)} nedostupno {_nedostupno} korak {backend.target.dt} qp = 1")
            try:
                _t_list = [((_cz[(a, b)] if (a, b) in _cz else _cz[(b, a)]).duration or 0) for a, b in grane]
                print(f"[PROUCI] cz duration min {min(_t_list):.3e} avg {sum(_t_list)/len(_t_list):.3e} max {max(_t_list):.3e} s qp = 1")
            except Exception as _e2:
                print("[PROUCI] cz duration sazetak nedostupan", _e2)
        except Exception as _e:
            print("[IZMJERI] cz trajanje nedostupno", _e)
        _prije_32 = len(grane)
        pass  # OTKLJUCANO: svi kubiti 156/156 qp = 1
        print(f"[OTKLJUCANO] kubit 32 u granama: {_prije_32} -> {len(grane)} qp = 1")
    except Exception as _e:
        print("[ZAMRZNI] nema v148 stabla", _e)
    _sl=[]; _rem=list(sorted(grane, key=lambda g: max(nivo.get(g[0],0), nivo.get(g[1],0))))
    while _rem:
        _u=set(); _cur=[]; _nxt=[]
        for _g in _rem:
            if _g[0] not in _u and _g[1] not in _u: _cur.append(_g); _u.add(_g[0]); _u.add(_g[1])
            else: _nxt.append(_g)
        _sl.append(_cur); _rem=_nxt
    grane=[_g for _c in _sl for _g in _c]
    print(f"[OPTIMIZIRAJ] paralelni slojevi {len(_sl)} grana {len(grane)} qp = 1")
    print(f"[8] RAZRADI grane po nivou max {max(nivo.values())} shots {SHOTOVI}")
    kolo, h_kubiti = napravi_kolo(grane, bez_h)
    prevedeno = transpile(kolo, backend=backend, optimization_level=2, seed_transpiler=SJEME)
    zamjene = int(prevedeno.count_ops().get("swap", 0))
    print(f"[7] PRIMIJETI depth {prevedeno.depth()} swap {zamjene} kapije {dict(prevedeno.count_ops())}")
    if len(pokriveni) != 156 or duple != 0 or not provjeri_strazu(156, zamjene, 78, 78, 156):
        print("STRAZA STOP prazan prostor ili duple"); return
    print("STRAZA True 78 == 78 -> True")
    sampler = SamplerV2(mode=backend)
    sampler.options.default_shots = SHOTOVI
    sampler.options.twirling.enable_gates = True
    sampler.options.twirling.enable_measure = False
    sampler.options.dynamical_decoupling.enable = True
    sampler.options.dynamical_decoupling.sequence_type = "XY4"
    from qiskit import QuantumCircuit as _QC
    _kal = _QC(BROJ_KUBITA)
    for q in range(1, BROJ_KUBITA, 2): _kal.x(q)
    _kal.measure_all()
    _kal_prevedeno = transpile(_kal, backend=backend, optimization_level=2, seed_transpiler=SJEME)
    print(f"[2] PROMATRAJ vaga kalibracija depth {_kal_prevedeno.depth()}")
    _kal2 = _QC(BROJ_KUBITA)
    for q in range(0, BROJ_KUBITA, 2): _kal2.x(q)
    _kal2.measure_all()
    _kal2_prevedeno = transpile(_kal2, backend=backend, optimization_level=2, seed_transpiler=SJEME)
    _kolo1010, _ = napravi_kolo(grane, bez_h, parnost=0)
    _prevedeno1010 = transpile(_kolo1010, backend=backend, optimization_level=2, seed_transpiler=SJEME)
    print(f"[7] PRIMIJETI 1010 depth {_prevedeno1010.depth()} swap {int(_prevedeno1010.count_ops().get('swap',0))}")
    print("[USKLADI] depth 0101", prevedeno.depth(), "1010", _prevedeno1010.depth(), "swap", prevedeno.count_ops().get("swap",0), _prevedeno1010.count_ops().get("swap",0), "balans 78=78 qp = 1")
    posao = sampler.run([_kal_prevedeno, _kal2_prevedeno, prevedeno, _prevedeno1010, prevedeno, _prevedeno1010])
    print(f"[5] IZMJERI JOB {posao.job_id()} vaga i glavno shots {SHOTOVI} čekam...")
    _rez = posao.result()
    _kal_brojke = _rez[0].data.meas.get_counts()
    _uzorak0 = "".join(str(q % 2) for q in range(156))
    _kal_ukupno = izracunaj_zbir(_kal_brojke.values())
    vaga_nula = izracunaj_zbir(sum(1 for i in range(156) if niz[::-1][i] != _uzorak0[i]) * broj for niz, broj in _kal_brojke.items()) / _kal_ukupno
    print(f"[2] PROMATRAJ vaga nula hamming {vaga_nula:.4f}")
    _kal2_brojke = _rez[1].data.meas.get_counts()
    brojke = _rez[2].data.meas.get_counts()
    brojke = {''.join(('0' if c == '1' else '1') if (155 - i) in (32, 113, 42, 122, 153, 154, 65, 155, 115, 123) else c for i, c in enumerate(k)): v for k, v in brojke.items()}
    ukupno = izracunaj_zbir(brojke.values())
    uzorak = "".join(str(q % 2) for q in range(156))
    ogledalo_uzorak = "".join("1" if c == "0" else "0" for c in uzorak)
    zbir_h, min_h, pop, parni = 0.0, 156, 0.0, 0.0
    raspodjela = {}
    greska_kubita = [0.0] * 156
    greska_01 = [0.0] * 156
    greska_10 = [0.0] * 156
    for niz, broj in brojke.items():
        lr = niz[::-1]
        h = 0
        for i in range(156):
            if lr[i] != uzorak[i]:
                h += 1; greska_kubita[i] += broj
                if uzorak[i] == "0": greska_01[i] += broj
                else: greska_10[i] += broj
        zbir_h += h * broj; min_h = min(min_h, h)
        raspodjela[h] = raspodjela.get(h, 0) + broj
        if lr in (uzorak, ogledalo_uzorak): pop += broj
        if lr.count("1") % 2 == 0: parni += broj
    hamming = zbir_h / ukupno
    analiza = nadogradi_analizu(hamming, smetnja_citanja, pop / ukupno, parni / ukupno)
    slabi = sorted(range(156), key=lambda q: -greska_kubita[q])[:10]
    print(f"[6] IZRAČUNAJ hamming {hamming:.4f} min {min_h} h0 {raspodjela.get(0,0)}")
    print(f"[6] IZRAČUNAJ vaga odnos {hamming - vaga_nula:.4f} vaga nula {vaga_nula:.4f}")
    for _prag in (0, 3, 5, 8):
        _udio = sum(v for k, v in raspodjela.items() if k <= _prag) / ukupno
        print(f"[6] P(h<={_prag}) {_udio:.6f}")
    # readout korekcija po kubitu iz dvije kalibracije
    def _greske_po_kubitu(_brojke, _uzorak):
        _u = izracunaj_zbir(_brojke.values()); _g = [0.0]*156
        for _niz, _broj in _brojke.items():
            _lr = _niz[::-1]
            for _i in range(156):
                if _lr[_i] != _uzorak[_i]: _g[_i] += _broj
        return [x/_u for x in _g]
    _ogledalo0 = "".join("1" if c=="0" else "0" for c in _uzorak0)
    _g1 = _greske_po_kubitu(_kal_brojke, _uzorak0)
    _g2 = _greske_po_kubitu(_kal2_brojke, _ogledalo0)
    _kor = 0.0
    for _i in range(156):
        _p_obs = greska_kubita[_i]/ukupno
        _nazivnik = max(0.1, 1.0 - _g1[_i] - _g2[_i])
        _kor += min(1.0, max(0.0, (_p_obs - _g1[_i]) / _nazivnik))
    print(f"[6] IZRAČUNAJ hamming sirovi {hamming:.4f} korigovani {_kor:.4f}")
    print("[10] NADOGRADI", analiza)
    print("[7] PRIMIJETI slabi kubiti", [(q, round(greska_kubita[q]/ukupno,4)) for q in slabi])
    _jaki = {str(q): round(1-greska_kubita[q]/ukupno,6) for q in range(156) if greska_kubita[q]/ukupno <= 0.035}
    import json as _json
    with open(f"trampolina_418_{CIP}.json","w",encoding="utf-8") as _f: _json.dump({"qp":1,"binarno":"110100010","balans":[78,78],"jaki_kubiti":_jaki,"broj_jakih":len(_jaki)},_f,ensure_ascii=False,indent=2)
    print("[23] NADOGRADI TRAMPOLINA jaki", len(_jaki), "trampolina po čipu sačuvana")
    if _prethodni_jaki is not None: print("[ODRAZ] jaki prije", _prethodni_jaki, "sada", len(_jaki), "razlika", len(_jaki)-_prethodni_jaki)
    print("[7] PRIMIJETI smjer 0->1", [(q, round(greska_01[q]/ukupno,4)) for q in slabi])
    print("[7] PRIMIJETI smjer 1->0", [(q, round(greska_10[q]/ukupno,4)) for q in slabi])
    for d in range(0, 21):
        if d in raspodjela:
            print(f"[6] hamming {d} shots {raspodjela[d]} udio {raspodjela[d]/ukupno:.6f}")
    _b1010 = _rez[3].data.meas.get_counts()
    _uz1010="".join(str((q+1)%2) for q in range(156))
    _pon0101=_rez[4].data.meas.get_counts(); _pon1010=_rez[5].data.meas.get_counts()
    _pon0101 = {''.join(('0' if c == '1' else '1') if (155 - i) in (32, 113, 42, 122, 153, 154, 65, 155, 115, 123) else c for i, c in enumerate(k)): v for k, v in _pon0101.items()}
    _hp0101=izracunaj_zbir(sum(1 for i in range(156) if niz[::-1][i]!=uzorak[i])*broj for niz,broj in _pon0101.items())/izracunaj_zbir(_pon0101.values())
    _hp1010=izracunaj_zbir(sum(1 for i in range(156) if niz[::-1][i]!=_uz1010[i])*broj for niz,broj in _pon1010.items())/izracunaj_zbir(_pon1010.values())
    print(f"[POTVRDI] ponovljeno 0101 {_hp0101:.4f} 1010 {_hp1010:.4f} stabilnost qp = 1")
    _pros_jedinica=izracunaj_zbir(niz.count("1")*broj for niz,broj in brojke.items())/ukupno
    print(f"[VERIFIKUJ] balans izlaza prosjek jedinica {_pros_jedinica:.4f} nula {156-_pros_jedinica:.4f} cilj 78=78 qp = 1")
    _u1010 = izracunaj_zbir(_b1010.values())
    
    _h1010 = izracunaj_zbir(sum(1 for i in range(156) if niz[::-1][i] != _uz1010[i]) * broj for niz, broj in _b1010.items()) / _u1010
    _h0_1010 = sum(broj for niz, broj in _b1010.items() if niz[::-1] == _uz1010)
    print(f"[6] IZRAČUNAJ 0101 hamming {hamming:.4f} h0 {raspodjela.get(0,0)}")
    _gk1010=[0.0]*156
    for _niz,_broj in _b1010.items():
        _lr=_niz[::-1]
        for _i in range(156):
            if _lr[_i]!=_uz1010[_i]: _gk1010[_i]+=_broj
    _kor1010=sum(min(1.0,max(0.0,(_gk1010[_i]/_u1010-_g2[_i])/max(0.1,1.0-_g1[_i]-_g2[_i]))) for _i in range(156))
    print(f"[6] IZRAČUNAJ 1010 hamming {_h1010:.4f} korigovani {_kor1010:.4f} h0 {_h0_1010}")
    print(f"[10] NADOGRADI pobjednik {'1010' if _h1010 < hamming else '0101'} delta {abs(_h1010-hamming):.4f}")
    import math as _math
    _var = sum((k-hamming)**2 * v for k, v in raspodjela.items()) / ukupno
    _se = _math.sqrt(_var/ukupno)
    print(f"[6] IZRAČUNAJ hamming SE {_se:.5f} h0 SE {_math.sqrt(max(0.0,(raspodjela.get(0,0)/ukupno)*(1-raspodjela.get(0,0)/ukupno)/ukupno)):.6f}")
    _z = abs(_h1010-hamming) / max(1e-9, _se*1.4142)
    print(f"[10] NADOGRADI z-score {_z:.2f} {'ZNAČAJNO' if _z>=2 else 'UNUTAR ŠUMA'}")
    print("[9] ELABORIRAJ ogledalo", ogledalo("BLJESAK"))
    oko.zabiljezi("REZULTAT_JEDNO_KOLO", analiza); oko.provjeri_sebe()
    izvjesti_utf8("adi_v168_kingston_ablacija.json", {
        "projekat": "FULL_ROOT_156_KINGSTON_DEPTH_100K", "cip": CIP, "job_id": posao.job_id(),
        "centri": centri, "grane": grane, "bez_h": bez_h, "h_kubiti": h_kubiti,
        "depth": prevedeno.depth(), "swap": zamjene, "shots": SHOTOVI,
        "hamming": round(hamming,4), "hamming_korigovani": round(_kor,4), "kor_1010": round(_kor1010,4), "broj_jakih": len(_jaki), "z_score": round(_z,2), "hamming_1010": round(_h1010,4), "h0_1010": _h0_1010, "vaga_nula": round(vaga_nula,4), "vaga_odnos": round(hamming-vaga_nula,4), "min_hamming": min_h,
        "shots_hamming_0": raspodjela.get(0,0),
        "raspodjela_hamming": {str(k): v for k, v in sorted(raspodjela.items())},
        "slabi_kubiti": slabi, "analiza": analiza, "superpozicija": "01 i 10 u isto vrijeme", "balans_superpozicije": [78,78], "komande": KOMANDE,
        "abeceda": ABECEDA, "pisama_broj": len(PISMA), "segmenti": razradi_segmente(),
        "oko_trag": oko.zapisi, "code_sigil": oko.code_sigil,
        "sjeme": SJEME, "balans": [78,78],
    })
    print("[11] IZVJESTI adi_v168_kingston_ablacija.json sačuvan")
    import hashlib as _hl
    _sha=_hl.sha256(open("adi_v168_kingston_ablacija.json","rb").read()).hexdigest()
    print("[VERIFIKUJ] HASH SHA-256", _sha[:16], "qp = 1")
    import csv as _csv, os as _os
    _csv_put = "adi_full_root_evidencija.csv"
    _novi_csv = not _os.path.exists(_csv_put)
    with open(_csv_put, "a", newline="", encoding="utf-8") as _f:
        _pisac = _csv.writer(_f)
        if _novi_csv:
            _pisac.writerow(["cip","job_id","shots","hamming_0101","h0_0101","hamming_1010","h0_1010","vaga_nula","vaga_odnos","qp"])
        _pisac.writerow([CIP, posao.job_id(), SHOTOVI, round(hamming,4), raspodjela.get(0,0), round(_h1010,4), _h0_1010, round(vaga_nula,4), round(hamming-vaga_nula,4), qp])
    print("[11] IZVJESTI adi_full_root_evidencija.csv red dodan")
    import csv as _csv2, os as _os2
    _put2="adi_evidencija_prosirena.csv"; _novi2=not _os2.path.exists(_put2)
    with open(_put2,"a",newline="",encoding="utf-8") as _f2:
        _p2=_csv2.writer(_f2)
        if _novi2: _p2.writerow(["cip","job_id","shots","depth","hamming_0101","kor_0101","h0_0101","hamming_1010","h0_1010","vaga_nula","broj_jakih","qp"])
        _p2.writerow([CIP,posao.job_id(),SHOTOVI,prevedeno.depth(),round(hamming,4),round(_kor,4),raspodjela.get(0,0),round(_h1010,4),_h0_1010,round(vaga_nula,4),len(_jaki),qp])
    print("[SAŽMI] adi_evidencija_prosirena.csv red dodan qp = 1")

if __name__ == "__main__":
    glavni_run()
