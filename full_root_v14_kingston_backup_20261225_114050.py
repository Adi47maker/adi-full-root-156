#!/usr/bin/env python3
# FULL ROOT 0101/1010 V14 | Adi Karic 418 | qp = 1 | seed 418
# ibm_kingston N=64 tree-penalty test, interleaved repeats, Z basis.
import csv, hashlib, json, shutil, statistics, time
from datetime import datetime, timezone
from pathlib import Path
from qiskit import QuantumCircuit, transpile
from qiskit_ibm_runtime import QiskitRuntimeService, SamplerV2
SEED=418; BITS="110100010"; QP="qp"; BACKEND_NAME="ibm_kingston"
N=64; PENS=[0.0,0.002,0.01]; REPEATS=3; BAD=0.025; SHOTS=8192; T0=time.time()
def log(m): print(f"[{time.time()-T0:7.1f}s] {m}",flush=True)
def calibration(backend):
    t=backend.target; readout={}
    for q in range(backend.num_qubits):
        e=t["measure"][(q,)].error; readout[q]=1.0 if e is None else e
    edge={}
    for g in ("cz","cx","ecr"):
        if g in t:
            for (a,b),p in t[g].items():
                if p.error is not None:
                    k=(min(a,b),max(a,b))
                    if k not in edge or p.error<edge[k]: edge[k]=p.error
    scores={q:readout[q]+min((e for (a,b),e in edge.items() if q in (a,b)),default=1.0) for q in range(backend.num_qubits)}
    return readout,edge,scores
def graph_of(backend):
    g={i:set() for i in range(backend.num_qubits)}
    for a,b in backend.coupling_map.get_edges(): g[a].add(b); g[b].add(a)
    return g
def greedy(graph,center,readout,edge,size,pen):
    bad={q for q in range(156) if readout[q]>BAD}
    nodes,parent,depth,vis=[center],{center:None},{center:0},{center}
    while len(nodes)<size:
        best=None
        for a in vis:
            for b in graph[a]:
                if b not in vis:
                    c=edge.get((min(a,b),max(a,b)),0.01)+readout[b]+pen*(depth[a]+1)+(0.05 if b in bad else 0.0)
                    if best is None or c<best[0]: best=(c,a,b)
        _,a,b=best; vis.add(b); parent[b]=a; depth[b]=depth[a]+1; nodes.append(b)
    return nodes,parent,max(depth.values())
def build(nodes,parent,center):
    idx={q:i for i,q in enumerate(nodes)}; n=len(nodes)
    qc=QuantumCircuit(n,n); qc.h(idx[center])
    for q in nodes:
        if parent[q] is not None: qc.cx(idx[parent[q]],idx[q])
    flip=nodes[::2][:n//2]
    for q in flip: qc.x(idx[q])
    qc.measure(range(n),range(n))
    bits=["0"]*n
    for q in flip: bits[n-1-idx[q]]="1"
    A="".join(bits); B="".join("1" if c=="0" else "0" for c in A)
    assert A.count("1")==n//2 and B.count("1")==n//2
    return qc,A,B
def main():
    assert int(BITS,2)==418 and QP=="qp"
    me=Path(__file__); stamp=datetime.now(timezone.utc).strftime("%Y%m%d_%H%M%S")
    backup=me.with_name(f"{me.stem}_backup_{stamp}.py"); shutil.copy2(me,backup)
    digest=hashlib.sha256(me.read_bytes()).hexdigest()
    log(f"Script backup: {backup.name} | SHA-256 {digest[:16]}...")
    service=QiskitRuntimeService(); backend=service.backend(BACKEND_NAME)
    log(f"Backend: {backend.name} | qubits: {backend.num_qubits} | pending: {backend.status().pending_jobs}")
    readout,edge,scores=calibration(backend); center=min(scores,key=scores.get)
    log(f"Center by measurement: qubit {center} | score {scores[center]:.6f}")
    graph=graph_of(backend); trees={}
    for pen in PENS:
        nodes,parent,md=greedy(graph,center,readout,edge,N,pen); trees[pen]=(nodes,parent)
        log(f"pen{pen:.3f}: nodes {len(nodes)} | tree depth {md}")
    circuits=[]; meta=[]
    for r in range(1,REPEATS+1):
        for pen in PENS:
            nodes,parent=trees[pen]; qc,A,B=build(nodes,parent,center)
            qt=transpile(qc,backend,optimization_level=3,seed_transpiler=SEED,initial_layout=nodes,routing_method="none")
            assert qt.count_ops().get("swap",0)==0
            circuits.append(qt); meta.append({"name":f"pen{pen:.3f}_r{r}","pen":pen,"repeat":r,"nodes":nodes,"branch_a":A,"branch_b":B,"depth":qt.depth()})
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
        by.setdefault(m["pen"],[]).append(pct)
        log(f"RESULT {m['name']} | population {pct:.4f}% | A {a} B {b} | total {total}")
    summary={}
    for pen in PENS:
        vals=by[pen]; summary[str(pen)]={"values":vals,"mean":round(statistics.mean(vals),4),"spread":round(max(vals)-min(vals),4)}
        log(f"SUMMARY pen{pen:.3f}: mean {statistics.mean(vals):.4f}% | spread {max(vals)-min(vals):.4f}% | values {[round(v,4) for v in vals]}")
    best=max(PENS,key=lambda p:statistics.mean(by[p])); log(f"BEST pen{best:.3f} mean {statistics.mean(by[best]):.4f}%")
    stamp=datetime.now(timezone.utc).strftime("%Y%m%d_%H%M%S"); out=Path(f"full_root_v14_kingston_{stamp}"); out.mkdir(parents=True,exist_ok=True)
    record={"project":"FULL ROOT 0101/1010 V14","author":"Adi Karic 418","qp":QP,"seed":SEED,"bits":BITS,"backend":backend.name,"job_id":job.job_id(),"center":center,"center_score":scores[center],"shots":SHOTS,"script_sha256":digest,"summary":summary,"rows":rows}
    jp=out/"result.json"; cp=out/"summary.csv"; jp.write_text(json.dumps(record,indent=2,ensure_ascii=False),encoding="utf-8")
    with cp.open("w",newline="",encoding="utf-8") as f:
        w=csv.writer(f); w.writerow(["pen","mean_percent","spread_percent","values"])
        for pen in PENS:
            d=summary[str(pen)]; w.writerow([pen,d["mean"],d["spread"],";".join(str(v) for v in d["values"])])
    (out/"checksums.sha256").write_text("\n".join(f"{hashlib.sha256(p.read_bytes()).hexdigest()}  {p.name}" for p in (jp,cp))+"\n",encoding="utf-8")
    bdir=Path(f"backup_full_root_v14_kingston_{stamp}"); shutil.copytree(out,bdir)
    log(f"Saved: {out} | Backup: {bdir}"); log("Krug zatvoren zapisom. qp = 1.")
if __name__=="__main__": main()
