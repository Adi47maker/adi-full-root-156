#!/usr/bin/env python3
# FULL ROOT 0101/1010 V16 | Adi Karic 418 | qp = 1 | seed 418
# Tail test: pen0.002 vs pen0.020 at N=96,128, interleaved x2, shots 2048.
# Reuses proven V14 functions, nothing copied by hand.
import csv, hashlib, json, shutil, statistics, time
from datetime import datetime, timezone
from pathlib import Path
from qiskit import transpile
from qiskit_ibm_runtime import QiskitRuntimeService, SamplerV2
import full_root_v14_kingston as base
SEED=418; BITS="110100010"; QP="qp"; BACKEND_NAME="ibm_kingston"
N_LIST=[96,128]; PENS=[0.002,0.02]; REPEATS=2; SHOTS=2048; T0=time.time()
def log(m): print(f"[{time.time()-T0:7.1f}s] {m}",flush=True)
def main():
    assert int(BITS,2)==418 and QP=="qp"
    me=Path(__file__); stamp=datetime.now(timezone.utc).strftime("%Y%m%d_%H%M%S")
    backup=me.with_name(f"{me.stem}_backup_{stamp}.py"); shutil.copy2(me,backup)
    digest=hashlib.sha256(me.read_bytes()).hexdigest()
    log(f"Script backup: {backup.name} | SHA-256 {digest[:16]}...")
    service=QiskitRuntimeService(); backend=service.backend(BACKEND_NAME)
    log(f"Backend: {backend.name} | qubits: {backend.num_qubits} | pending: {backend.status().pending_jobs}")
    readout,edge,scores=base.calibration(backend); center=min(scores,key=scores.get)
    log(f"Center by measurement: qubit {center} | score {scores[center]:.6f}")
    graph=base.graph_of(backend); trees={}
    for n in N_LIST:
        for pen in PENS:
            nodes,parent,md=base.greedy(graph,center,readout,edge,n,pen); trees[(n,pen)]=(nodes,parent)
            log(f"N{n} pen{pen:.3f}: nodes {len(nodes)} | tree depth {md}")
    circuits=[]; meta=[]
    for r in range(1,REPEATS+1):
        for n in N_LIST:
            for pen in PENS:
                nodes,parent=trees[(n,pen)]; qc,A,B=base.build(nodes,parent,center)
                qt=transpile(qc,backend,optimization_level=3,seed_transpiler=SEED,initial_layout=nodes,routing_method="none")
                assert qt.count_ops().get("swap",0)==0
                circuits.append(qt); meta.append({"name":f"N{n}_pen{pen:.3f}_r{r}","n":n,"pen":pen,"repeat":r,"nodes":nodes,"branch_a":A,"branch_b":B,"depth":qt.depth()})
                log(f"{meta[-1]['name']}: depth {qt.depth()} | SWAP 0")
    sampler=SamplerV2(mode=backend); sampler.options.default_shots=SHOTS
    sampler.options.dynamical_decoupling.enable=True; sampler.options.dynamical_decoupling.sequence_type="XY4"
    sampler.options.twirling.enable_gates=True; sampler.options.twirling.num_randomizations="auto"
    log(f"Submitting ONE job, {len(circuits)} circuits, shots {SHOTS} each...")
    job=sampler.run(circuits); log(f"Job ID: {job.job_id()}"); log("Waiting for result...")
    result=job.result(); rows=[]; by={}
    for i,m in enumerate(meta):
        counts=result[i].data.c.get_counts(); total=sum(counts.values())
        a,b=counts.get(m["branch_a"],0),counts.get(m["branch_b"],0); pct=100*(a+b)/total
        rows.append({**m,"population_percent":round(pct,4),"branch_a_count":a,"branch_b_count":b,"counts":counts})
        by.setdefault((m["n"],m["pen"]),[]).append(pct)
        log(f"RESULT {m['name']} | population {pct:.4f}% | A {a} B {b} | total {total}")
    summary={}
    for n in N_LIST:
        for pen in PENS:
            vals=by[(n,pen)]; summary[f"N{n}_pen{pen:.3f}"]={"values":vals,"mean":round(statistics.mean(vals),4),"spread":round(max(vals)-min(vals),4)}
            log(f"SUMMARY N{n} pen{pen:.3f}: mean {statistics.mean(vals):.4f}% | spread {max(vals)-min(vals):.4f}%")
    stamp=datetime.now(timezone.utc).strftime("%Y%m%d_%H%M%S"); out=Path(f"full_root_v16_kingston_{stamp}"); out.mkdir(parents=True,exist_ok=True)
    record={"project":"FULL ROOT 0101/1010 V16","author":"Adi Karic 418","qp":QP,"seed":SEED,"bits":BITS,"backend":backend.name,"job_id":job.job_id(),"center":center,"center_score":scores[center],"shots":SHOTS,"script_sha256":digest,"summary":summary,"rows":rows}
    jp=out/"result.json"; cp=out/"summary.csv"; jp.write_text(json.dumps(record,indent=2,ensure_ascii=False),encoding="utf-8")
    with cp.open("w",newline="",encoding="utf-8") as f:
        w=csv.writer(f); w.writerow(["key","mean_percent","spread_percent","values"])
        for k,d in summary.items(): w.writerow([k,d["mean"],d["spread"],";".join(str(v) for v in d["values"])])
    (out/"checksums.sha256").write_text("\n".join(f"{hashlib.sha256(p.read_bytes()).hexdigest()}  {p.name}" for p in (jp,cp))+"\n",encoding="utf-8")
    bdir=Path(f"backup_full_root_v16_kingston_{stamp}"); shutil.copytree(out,bdir)
    log(f"Saved: {out} | Backup: {bdir}"); log("Krug zatvoren zapisom. qp = 1.")
if __name__=="__main__": main()
