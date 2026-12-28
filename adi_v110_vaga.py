import heapq
from adi_v92_sve import (BROJ_KUBITA, BEZ_H_BROJ, SJEME, SHOTOVI, CIP, qp, Oko,
    KOMANDE, ABECEDA, PISMA, MOLEKULE, stvori_mapu, istrazi_sektore,
    prouci_molekulu, izracunaj_zbir, razradi_segmente, nadogradi_analizu,
    izvjesti_utf8, provjeri_strazu, ogledalo)

# SHOTOVI idealna mjera
SHOTOVI = 50000
# FULL ROOT 156 JEDNO KOLO | cz + dubina, bez duplih, bez praznog | qp = 1

def napravi_kolo(grane, bez_h):
    from qiskit import QuantumCircuit
    kolo = QuantumCircuit(BROJ_KUBITA)
    h_kubiti = [q for q in range(BROJ_KUBITA) if q not in bez_h]
    for q in h_kubiti: kolo.h(q)
    for a, b in grane: kolo.cx(a, b)
    kolo.barrier()
    for a, b in reversed(grane): kolo.cx(a, b)
    for q in h_kubiti: kolo.h(q)
    for q in range(1, BROJ_KUBITA, 2): kolo.x(q)
    kolo.measure_all()
    return kolo, h_kubiti

def glavni_run():
    from qiskit import transpile
    from qiskit_ibm_runtime import QiskitRuntimeService, SamplerV2
    oko = Oko(__file__)
    print("[8] RAZRADI", razradi_segmente())
    print("[9] ELABORIRAJ komande", " ".join(KOMANDE))
    print("[4] PROUČI flesh", [prouci_molekulu(i, s) for i, s in MOLEKULE.items()])
    print(f"CODE-SIGIL {oko.code_sigil[:16]} qp = 1")
    backend = QiskitRuntimeService().backend(CIP)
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
            nd = d + cz_greska(a, b) * 1000.0 + greska[b] + 0.5
            if nd < cijena.get(b, 1e9):
                cijena[b] = nd; roditelj[b] = a; nivo[b] = nivo[a] + 1
                heapq.heappush(red, (nd, b))
    grane = grane_stare
    # prazan prostor i duple stvari
    pokriveni = set(centri) | {b for a, b in grane}
    duple = len(grane) - len({tuple(sorted(g)) for g in grane})
    print(f"[7] PRIMIJETI pokriveno {len(pokriveni)}/156 nedostaje {156-len(pokriveni)} duple_grane {duple}")
    print(f"[3] ISTRAŽI cz zbir stari {izracunaj_zbir(cz_greska(a,b) for a,b in grane_stare):.4f} novi {izracunaj_zbir(cz_greska(a,b) for a,b in grane):.4f} max_nivo {max(nivo.values())}")
    print("[1] STVORI", len(centri), "centara", len(grane), "grana jedno kolo")
    print("[3] ISTRAŽI", istrazi_sektore(centri, grane))
    bez_h = sorted(sorted(range(156), key=lambda q: -greska[q])[:BEZ_H_BROJ])
    try:
        import json as _json
        _prev = _json.loads(open("adi_v107_jedno.json", encoding="utf-8").read())
        _slabi = [int(x[0]) if isinstance(x, (list, tuple)) else int(x) for x in _prev.get("slabi_kubiti", [])]
    except Exception:
        _slabi = [145, 146, 131, 132, 111, 130, 98, 112, 114, 113]
    _novi = sorted(set(_slabi) - set(bez_h))
    bez_h = sorted(set(bez_h) | set(_slabi))
    print(f"[4] PROUČI bez H na {len(bez_h)} novi {_novi}:", bez_h)
    _slabi_set = set(_slabi)
    _prije = len(grane)
    grane = [g for g in grane if g[0] not in _slabi_set and g[1] not in _slabi_set]
    print(f"[7] PRIMIJETI grane bez slabih {_prije} -> {len(grane)} uklonjeno {_prije-len(grane)}")
    grane = sorted(grane, key=lambda g: max(nivo.get(g[0],0), nivo.get(g[1],0)))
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
    sampler.options.twirling.enable_gates = False
    sampler.options.twirling.enable_measure = False
    from qiskit import QuantumCircuit as _QC
    _kal = _QC(BROJ_KUBITA)
    for q in range(1, BROJ_KUBITA, 2): _kal.x(q)
    _kal.measure_all()
    _kal_prevedeno = transpile(_kal, backend=backend, optimization_level=2, seed_transpiler=SJEME)
    print(f"[2] PROMATRAJ vaga kalibracija depth {_kal_prevedeno.depth()}")
    posao = sampler.run([_kal_prevedeno, prevedeno])
    print(f"[5] IZMJERI JOB {posao.job_id()} vaga i glavno shots {SHOTOVI} cekam...")
    _rez = posao.result()
    _kal_brojke = _rez[0].data.meas.get_counts()
    _uzorak0 = "".join(str(q % 2) for q in range(156))
    _kal_ukupno = izracunaj_zbir(_kal_brojke.values())
    vaga_nula = izracunaj_zbir(sum(1 for i in range(156) if niz[::-1][i] != _uzorak0[i]) * broj for niz, broj in _kal_brojke.items()) / _kal_ukupno
    print(f"[2] PROMATRAJ vaga nula hamming {vaga_nula:.4f}")
    brojke = _rez[1].data.meas.get_counts()
    ukupno = izracunaj_zbir(brojke.values())
    uzorak = "".join(str(q % 2) for q in range(156))
    ogledalo_uzorak = "".join("1" if c == "0" else "0" for c in uzorak)
    zbir_h, min_h, pop, parni = 0.0, 156, 0.0, 0.0
    raspodjela = {}
    greska_kubita = [0.0] * 156
    for niz, broj in brojke.items():
        lr = niz[::-1]
        h = 0
        for i in range(156):
            if lr[i] != uzorak[i]:
                h += 1; greska_kubita[i] += broj
        zbir_h += h * broj; min_h = min(min_h, h)
        raspodjela[h] = raspodjela.get(h, 0) + broj
        if lr in (uzorak, ogledalo_uzorak): pop += broj
        if lr.count("1") % 2 == 0: parni += broj
    hamming = zbir_h / ukupno
    analiza = nadogradi_analizu(hamming, smetnja_citanja, pop / ukupno, parni / ukupno)
    slabi = sorted(range(156), key=lambda q: -greska_kubita[q])[:10]
    print(f"[6] IZRAČUNAJ hamming {hamming:.4f} min {min_h} h0 {raspodjela.get(0,0)}")
    print(f"[6] IZRAČUNAJ vaga odnos {hamming - vaga_nula:.4f} vaga nula {vaga_nula:.4f}")
    print("[10] NADOGRADI", analiza)
    print("[7] PRIMIJETI slabi kubiti", [(q, round(greska_kubita[q]/ukupno,4)) for q in slabi])
    for d in range(0, 21):
        if d in raspodjela:
            print(f"[6] hamming {d} shots {raspodjela[d]} udio {raspodjela[d]/ukupno:.6f}")
    print("[9] ELABORIRAJ ogledalo", ogledalo("BLJESAK"))
    oko.zabiljezi("REZULTAT_JEDNO_KOLO", analiza); oko.provjeri_sebe()
    izvjesti_utf8("adi_v110_vaga.json", {
        "projekat": "FULL_ROOT_156_VAGA", "cip": CIP, "job_id": posao.job_id(),
        "centri": centri, "grane": grane, "bez_h": bez_h, "h_kubiti": h_kubiti,
        "depth": prevedeno.depth(), "swap": zamjene, "shots": SHOTOVI,
        "hamming": round(hamming,4), "vaga_nula": round(vaga_nula,4), "vaga_odnos": round(hamming-vaga_nula,4), "min_hamming": min_h,
        "shots_hamming_0": raspodjela.get(0,0),
        "raspodjela_hamming": {str(k): v for k, v in sorted(raspodjela.items())},
        "slabi_kubiti": slabi, "analiza": analiza, "komande": KOMANDE,
        "abeceda": ABECEDA, "pisama_broj": len(PISMA), "segmenti": razradi_segmente(),
        "oko_trag": oko.zapisi, "code_sigil": oko.code_sigil,
        "sjeme": SJEME, "balans": [78,78],
    })
    print("[11] IZVJESTI adi_v110_vaga.json sacuvan")

if __name__ == "__main__":
    glavni_run()
