#!/usr/bin/env python3
# FULL ROOT 0101/1010 V11 | Adi Karic 418 | qp = 1 | seed 418
# ibm_kingston: GHZ fidelity witness.
# Z basis: branch population. X basis: parity expectation.
# Fidelity approx F = (population + parity) / 2.
# N=32,48,64,96,128, best penalties, shots 4096, one job.
import csv, hashlib, json, shutil, time
from datetime import datetime, timezone
from pathlib import Path
from qiskit import QuantumCircuit, transpile
from qiskit_ibm_runtime import QiskitRuntimeService, SamplerV2

SEED=418; BITS="110100010"; qp="qp"; BACKEND_NAME="ibm_kingston"
PLAN=[(32,0.002),(48,0.006),(64,0.001),(96,0.002),(128,0.002)]
SHOTS=4096; T0=time.time()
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
    nodes,parent,depth,vis=[center],{center:None},{center:0},{center}
    while len(nodes)<size:
        best=None
        for a in vis:
            for b in graph[a]:
                if b not in vis:
                    c=edge.get((min(a,b),max(a,b)),0.01)+readout[b]+pen*(depth[a]+1)
                    if best is None or c<best[0]: best=(c,a,b)
        _,a,b=best; vis.add(b); parent[b]=a; depth[b]=depth[a]+1; nodes.append(b)
    return nodes,parent

def build(nodes,parent,center,basis):
    idx={q:i for i,q in enumerate(nodes)}; n=len(nodes)
    qc=QuantumCircuit(n,n); qc.h(idx[center])
    for q in nodes:
        if parent[q] is not None: qc.cx(idx[parent[q]],idx[q])
    flip=nodes[::2][:n//2]
    for q in flip: qc.x(idx[q])
    if basis=="X":
        for i in range(n): qc.h(i)
    qc.measure(range(n),range(n))
    bits=["0"]*n
    for q in flip: bits[n-1-idx[q]]="1"
    A="".join(bits); B="".join("1" if c=="0" else "0" for c in A)
    assert A.count("1")==n//2 and B.count("1")==n//2
    return qc,A,B

def main():
    assert int(BITS,2)==418 and qp=="qp"
    me=Path(__file__); stamp=datetime.now(timezone.utc).strftime("%Y%m%d_%H%M%S")
    backup=me.with_name(f"{me.stem}_backup_{stamp}.py"); shutil.copy2(me,backup)
    digest=hashlib.sha256(me.read_bytes()).hexdigest()
    log(f"Script backup: {backup.name} | SHA-256 {digest[:16]}...")
    service=QiskitRuntimeService(); backend=service.backend(BACKEND_NAME)
    log(f"Backend: {backend.name} | qubits: {backend.num_qubits} | pending: {backend.status().pending_jobs}")
    readout,edge,scores=calibration(backend)
    center=min(scores,key=scores.get)
    log(f"Center by measurement: qubit {center} | score {scores[center]:.6f}")
    graph=graph_of(backend); circuits=[]; meta=[]
    for n,pen in PLAN:
        nodes,parent=greedy(graph,center,readout,edge,n,pen)
        for basis in ("Z","X"):
            qc,A,B=build(nodes,parent,center,basis)
            qt=transpile(qc,backend,optimization_level=3,seed_transpiler=SEED,initial_layout=nodes,routing_method="none")
            assert qt.count_ops().get("swap",0)==0
            circuits.append(qt)
            meta.append({"name":f"N{n}_{basis}","n":n,"penalty":pen,"basis":basis,"nodes":nodes,"branch_a":A,"branch_b":B,"depth":qt.depth()})
            log(f"N={n} {basis} pen{pen}: depth {qt.depth()} | SWAP 0")
    sampler=SamplerV2(mode=backend)
    sampler.options.default_shots=SHOTS
    sampler.options.dynamical_decoupling.enable=True
    sampler.options.dynamical_decoupling.sequence_type="XY4"
    sampler.options.twirling.enable_gates=True
    sampler.options.twirling.num_randomizations="auto"
    log(f"Submitting ONE job, {len(circuits)} circuits, shots {SHOTS} each...")
    job=sampler.run(circuits); log(f"Job ID: {job.job_id()}"); log("Waiting for result...")
    result=job.result(); rows=[]; by_n={}
    for i,m in enumerate(meta):
        counts=result[i].data.c.get_counts(); total=sum(counts.values())
        if m["basis"]=="Z":
            a,b=counts.get(m["branch_a"],0),counts.get(m["branch_b"],0)
            pop=(a+b)/total
            rows.append({**m,"population_percent":round(100*pop,4),"branch_a_count":a,"branch_b_count":b,"counts":counts})
            by_n.setdefault(m["n"],{})["pop"]=pop
            log(f"RESULT {m['name']} | population {100*pop:.4f}% | A {a} B {b}")
        else:
            even=sum(c for s,c in counts.items() if s.count("1")%2==0)
            odd=total-even; parity=(even-odd)/total
            rows.append({**m,"parity":round(parity,6),"even":even,"odd":odd,"counts":counts})
            by_n.setdefault(m["n"],{})["parity"]=parity
            log(f"RESULT {m['name']} | parity {parity:.6f} | even {even} odd {odd}")
    log("FIDELITY WITNESS F = (population + parity) / 2:")
    witness={}
    for n in sorted(by_n):
        pop=by_n[n]["pop"]; par=by_n[n]["parity"]; F=(pop+par)/2
        witness[str(n)]={"population_percent":round(100*pop,4),"parity":round(par,6),"fidelity":round(F,6)}
        log(f"  N={n}: population {100*pop:.4f}% | parity {par:.6f} | F {F:.6f}")
    stamp=datetime.now(timezone.utc).strftime("%Y%m%d_%H%M%S")
    out=Path(f"full_root_v11_kingston_{stamp}"); out.mkdir(parents=True,exist_ok=True)
    record={"project":"FULL ROOT 0101/1010 V11","author":"Adi Karic 418","qp":qp,"seed":SEED,"bits":BITS,"backend":backend.name,"job_id":job.job_id(),"center":center,"center_score":scores[center],"shots":SHOTS,"script_sha256":digest,"witness":witness,"rows":rows}
    jp=out/"result.json"; cp=out/"witness.csv"
    jp.write_text(json.dumps(record,indent=2,ensure_ascii=False),encoding="utf-8")
    with cp.open("w",newline="",encoding="utf-8") as f:
        w=csv.writer(f); w.writerow(["n","population_percent","parity","fidelity"])
        for n in sorted(by_n):
            d=witness[str(n)]; w.writerow([n,d["population_percent"],d["parity"],d["fidelity"]])
    (out/"checksums.sha256").write_text("\n".join(f"{hashlib.sha256(p.read_bytes()).hexdigest()}  {p.name}" for p in (jp,cp))+"\n",encoding="utf-8")
    bdir=Path(f"backup_full_root_v11_kingston_{stamp}"); shutil.copytree(out,bdir)
    log(f"Saved: {out} | Backup: {bdir}"); log("Krug zatvoren zapisom. qp = 1.")

if __name__=="__main__": main()
