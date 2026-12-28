import json
from adi_v92_sve import (
    BROJ_KUBITA, BEZ_H_BROJ, SJEME, SHOTOVI, CIP, qp, Oko,
    stvori_mapu, istrazi_sektore, izracunaj_zbir,
    nadogradi_analizu, izvjesti_utf8, provjeri_strazu, ogledalo,
)

# FULL ROOT 156 MAX pravi run | ibm_kingston | 78=78 | sjeme 418 | qp = 1

def glavni_run():
    from qiskit import QuantumCircuit, transpile
    from qiskit_ibm_runtime import QiskitRuntimeService, SamplerV2
    oko = Oko(__file__)
    print(f"CODE-SIGIL {oko.code_sigil[:16]} qp = 1")
    servis = QiskitRuntimeService()
    backend = servis.backend(CIP)
    print(f"[2] PROMATRAJ {CIP} kubita {backend.num_qubits}")
    susjedi = {q: set() for q in range(BROJ_KUBITA)}
    for a, b in backend.coupling_map.get_edges():
        if a < BROJ_KUBITA and b < BROJ_KUBITA:
            susjedi[a].add(b); susjedi[b].add(a)
    svojstva = backend.properties()
    greska_citanja = []
    for q in range(BROJ_KUBITA):
        try:
            greska_citanja.append(svojstva.readout_error(q))
        except Exception:
            greska_citanja.append(0.05)
    smetnja_citanja = izracunaj_zbir(greska_citanja)
    print(f"[2] PROMATRAJ smetnja_citanja zbir {smetnja_citanja:.4f}")
    centri, grane = stvori_mapu(susjedi, greska_citanja)
    print("[1] STVORI", len(centri), "centara", len(grane), "grana")
    print("[3] ISTRAŽI", istrazi_sektore(centri, grane))
    oko.zabiljezi("MAPA", {"centri": centri, "grana": len(grane)})
    bez_h = sorted(range(BROJ_KUBITA), key=lambda q: -greska_citanja[q])[:BEZ_H_BROJ]
    print("[4] PROUČI bez H na 24:", sorted(bez_h))
    uzorak = [q % 2 for q in range(BROJ_KUBITA)]
    kolo = QuantumCircuit(BROJ_KUBITA)
    for q in range(BROJ_KUBITA):
        if uzorak[q] == 1:
            kolo.x(q)
    for q in range(BROJ_KUBITA):
        if q not in bez_h:
            kolo.h(q)
    for a, b in grane:
        kolo.cx(a, b)
    kolo.measure_all()
    prevedeno = transpile(kolo, backend=backend, optimization_level=3, seed_transpiler=SJEME)
    zamjene = int(prevedeno.count_ops().get("swap", 0))
    print(f"[7] PRIMIJETI depth {prevedeno.depth()} swap {zamjene}")
    if not provjeri_strazu(156, zamjene, 78, 78, 156):
        print("STRAZA STOP - ne saljem na cip")
        return
    print("STRAZA True 78 == 78 -> True")
    sampler = SamplerV2(mode=backend)
    sampler.options.default_shots = SHOTOVI
    sampler.options.twirling.enable_gates = False
    sampler.options.twirling.enable_measure = False
    posao = sampler.run([prevedeno])
    print(f"[5] IZMJERI JOB {posao.job_id()} shots {SHOTOVI} cekam...")
    brojke = posao.result()[0].data.meas.get_counts()
    ukupno = izracunaj_zbir(brojke.values())
    zbir_hamminga, min_hamming = 0.0, 156
    pop_zero, parity_even = 0.0, 0.0
    for niz, broj in brojke.items():
        lr = niz[::-1]
        h = izracunaj_zbir(1 for i in range(156) if int(lr[i]) != uzorak[i])
        zbir_hamminga += h * broj
        min_hamming = min(min_hamming, int(h))
        if lr.count("1") == 0:
            pop_zero += broj
        if lr.count("1") % 2 == 0:
            parity_even += broj
    hamming = zbir_hamminga / ukupno
    analiza = nadogradi_analizu(hamming, smetnja_citanja, pop_zero / ukupno, parity_even / ukupno)
    print(f"[6] IZRAČUNAJ hamming {hamming:.4f} min_hamming {min_hamming}")
    print("[10] NADOGRADI", analiza)
    print("[9] ELABORIRAJ ogledalo", ogledalo("BLJESAK"))
    oko.zabiljezi("REZULTAT", analiza)
    oko.provjeri_sebe()
    izvjesti_utf8("adi_v93_run.json", {
        "projekat": "FULL_ROOT_156_MAX_RUN", "cip": CIP,
        "job_id": posao.job_id(), "centri": centri,
        "broj_grana": len(grane), "bez_h": sorted(bez_h),
        "depth": prevedeno.depth(), "swap": zamjene, "shots": SHOTOVI,
        "hamming": round(hamming, 4), "min_hamming": min_hamming,
        "analiza": analiza, "oko_trag": oko.zapisi,
        "code_sigil": oko.code_sigil, "sjeme": SJEME, "balans": [78, 78],
    })
    print("[11] IZVJESTI adi_v93_run.json sacuvan")

if __name__ == "__main__":
    glavni_run()
