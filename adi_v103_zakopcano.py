from adi_v92_sve import (BROJ_KUBITA, BEZ_H_BROJ, SJEME, SHOTOVI, CIP, qp, Oko,
    KOMANDE, ABECEDA, PISMA, MOLEKULE,
    stvori_mapu, promatraj_cip, istrazi_sektore, prouci_molekulu,
    izmjeri_smetnju, izracunaj_zbir, primijeti_drift, razradi_segmente,
    elaboriraj_rezultat, nadogradi_analizu,
    izvjesti_utf8, provjeri_strazu, ogledalo)

# FULL ROOT 156 ODJEK | H centri, CX grane, H nazad, X uzorak | qp = 1
# Idealno kolo vraca tacan 0101 uzorak, hamming mjeri samo smetnju.

def napravi_kolo(centri, grane, bez_h):
    from qiskit import QuantumCircuit
    kolo = QuantumCircuit(BROJ_KUBITA)
    centri_h = [q for q in range(BROJ_KUBITA) if q not in bez_h]
    for c in centri_h:
        kolo.h(c)
    for a, b in grane:
        kolo.cx(a, b)
    kolo.barrier()
    for a, b in reversed(grane):
        kolo.cx(a, b)
    for c in centri_h:
        kolo.h(c)
    for q in range(BROJ_KUBITA):
        if q % 2 == 1:
            kolo.x(q)
    kolo.measure_all()
    return kolo, centri_h

def glavni_run():
    from qiskit import transpile
    from qiskit_ibm_runtime import QiskitRuntimeService, SamplerV2
    oko = Oko(__file__)
    print("[8] RAZRADI", razradi_segmente())
    print("[9] ELABORIRAJ komande", " ".join(KOMANDE))
    print("[9] ELABORIRAJ abeceda", len(ABECEDA), "pisama", len(PISMA))
    print("[4] PROUČI flesh", [prouci_molekulu(i, sastav) for i, sastav in MOLEKULE.items()])
    print("[9] ELABORIRAJ ogledalo", ogledalo("IZVJESTI"))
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
    centri, grane = stvori_mapu(susjedi, greska)
    print("[1] STVORI", len(centri), "centara", len(grane), "grana")
    print("[3] ISTRAŽI", istrazi_sektore(centri, grane))
    bez_h = sorted(sorted(range(156), key=lambda q: -greska[q])[:BEZ_H_BROJ])
    print("[4] PROUČI bez H na 24:", bez_h)
    kolo, centri_h = napravi_kolo(centri, grane, bez_h)
    print(f"[4] PROUČI H na {len(centri_h)} kubita, CX naprijed i nazad, X uzorak")
    prevedeno = transpile(kolo, backend=backend, optimization_level=2, seed_transpiler=SJEME)
    zamjene = int(prevedeno.count_ops().get("swap", 0))
    print(f"[7] PRIMIJETI depth {prevedeno.depth()} swap {zamjene} kapije {dict(prevedeno.count_ops())}")
    if not provjeri_strazu(156, zamjene, 78, 78, 156):
        print("STRAZA STOP - ne saljem na cip"); return
    print("STRAZA True 78 == 78 -> True")
    sampler = SamplerV2(mode=backend)
    sampler.options.default_shots = SHOTOVI
    sampler.options.twirling.enable_gates = False
    sampler.options.twirling.enable_measure = False
    posao = sampler.run([prevedeno])
    print(f"[5] IZMJERI JOB {posao.job_id()} shots {SHOTOVI} cekam...")
    brojke = posao.result()[0].data.meas.get_counts()
    ukupno = izracunaj_zbir(brojke.values())
    uzorak = [q % 2 for q in range(156)]
    zbir_h, min_h, pop, parni = 0.0, 156, 0.0, 0.0
    raspodjela = {}
    for niz, broj in brojke.items():
        lr = niz[::-1]
        h = izracunaj_zbir(1 for i in range(156) if int(lr[i]) != uzorak[i])
        zbir_h += h * broj; min_h = min(min_h, int(h)); raspodjela[int(h)] = raspodjela.get(int(h), 0) + broj
        if lr.count("1") % 2 == 0: parni += broj
    hamming = zbir_h / ukupno
    analiza = nadogradi_analizu(hamming, smetnja_citanja, pop/ukupno, parni/ukupno)
    print(f"[6] IZRAČUNAJ hamming {hamming:.4f} min_hamming {min_h}")
    print("[10] NADOGRADI", analiza)
    for d in range(0, 21):
        if d in raspodjela:
            print(f"[6] hamming {d} shots {raspodjela[d]} udio {raspodjela[d]/ukupno:.6f}")
    print("[9] ELABORIRAJ ogledalo", ogledalo("BLJESAK"))
    oko.zabiljezi("REZULTAT_ODJEK", analiza); oko.provjeri_sebe()
    izvjesti_utf8("adi_v103_zakopcano.json", {
        "projekat": "FULL_ROOT_156_ODJEK_H132_ZAKOPCANO", "cip": CIP, "job_id": posao.job_id(),
        "centri": centri, "centri_h": centri_h, "broj_grana": len(grane),
        "bez_h": bez_h, "depth": prevedeno.depth(), "swap": zamjene,
        "shots": SHOTOVI, "hamming": round(hamming,4), "min_hamming": min_h,
        "analiza": analiza, "komande": KOMANDE, "abeceda": ABECEDA, "pisama_broj": len(PISMA), "segmenti": razradi_segmente(), "raspodjela_hamming": {str(k): v for k, v in sorted(raspodjela.items())}, "shots_hamming_0": raspodjela.get(0, 0), "oko_trag": oko.zapisi,
        "code_sigil": oko.code_sigil, "sjeme": SJEME, "balans": [78,78],
        "parent_job": "dcp8mdcf4m3s73cmt5p0",
    })
    print("[11] IZVJESTI adi_v103_zakopcano.json sacuvan")

if __name__ == "__main__":
    glavni_run()
