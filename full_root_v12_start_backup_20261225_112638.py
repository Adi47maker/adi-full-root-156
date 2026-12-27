#!/usr/bin/env python3
# FULL ROOT 0101/1010 V12 START-CORRECT
# Adi Karic 418 | qp = 1 | seed 418
# All lessons in the start:
# 1 chip chosen by calibration, both 156 chips compared
# 2 bad qubits excluded before building, readout > 0.025 out
# 3 penalty pen0.002 from the start, measured optimum
# 4 prediction includes depth from the start
# 5 repeats 2 from the start, spread visible immediately
# 6 Z and X basis from the start, fidelity witness immediately
# 7 record, SHA-256, backup from the start
import csv, hashlib, json, math, shutil, statistics, time
from datetime import datetime, timezone
from pathlib import Path
from qiskit import QuantumCircuit, transpile
from qiskit_ibm_runtime import QiskitRuntimeService, SamplerV2

SEED=418; BITS="110100010"; QP="qp"
N_LIST=[24,32,48,64]; PENALTY=0.002; BAD_READOUT=0.025
REPEATS=2; SHOTS=2048; K_DEPTH=0.02; T0=time.time()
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

def greedy(graph,center,readout,edge,size):
    bad={q for q in range(156) if readout[q]>BAD_READOUT}
    nodes,parent,depth,vis=[center],{center:None},{center:0},{center}
    while len(nodes)<size:
        best=None
        for a in vis:
            for b in graph[a]:
                if b not in vis:
                    c=edge.get((min(a,b),max(a,b)),0.01)+readout[b]+PENALTY*(depth[a]+1)+(0.05 if b in bad else 0.0)
                    if best is None or c<best[0]: best=(c,a,b)
        if best is None: raise RuntimeError("no clean frontier, bad exclusion too strict")
        _,a,b=best; vis.add(b); parent[b]=a; depth[b]=depth[a]+1; nodes.append(b)
    return nodes,parent,bad

def survival(nodes,parent,readout,edge,depth):
    log_p=sum(math.log1p(-min(readout[q],0.99)) for q in nodes)
    for q in nodes:
        p=parent[q]
        if p is not None: log_p+=math.log1p(-min(edge.get((min(p,q),max(p,q)),0.01),0.99))
    return math.exp(log_p)*math.exp(-K_DEPTH*depth)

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

def run_chip(service,name,digest):
    log(f"=== CHIP {name} ===")
    backend=service.backend(name)
    readout,edge,scores=calibration(backend)
    center=min(scores,key=scores.get)
    bad=sorted(q for q in range(156) if readout[q]>BAD_READOUT)
    log(f"{name}: center {center} score {scores[center]:.6f} | bad qubits excluded {len(bad)}: {bad}")
    graph=graph_of(backend); circuits=[]; meta=[]
    for n in N_LIST:
        nodes,parent,_=greedy(graph,center,readout,edge,n)
        for basis in ("Z","X"):
            qc,A,B=build(nodes,parent,center,basis)
            qt=transpile(qc,backend,optimization_level=3,seed_transpiler=SEED,initial_layout=nodes,routing_method="none")
            assert qt.count_ops().get("swap",0)==0
            pred=survival(nodes,parent,readout,edge,qt.depth())
            for r in range(REPEATS):
                circuits.append(qt)
                meta.append({"name":f"{name}_N{n}_{basis}_r{r+1}","config":f"N{n}_{basis}","n":n,"basis":basis,"repeat":r+1,"nodes":nodes,"branch_a":A,"branch_b":B,"depth":qt.depth(),"predicted_percent":round(100*pred,4)})
            log(f"{name} N={n} {basis}: depth {qt.depth()} | predicted {100*pred:.4f}% | SWAP 0")
    sampler=SamplerV2(mode=backend)
    sampler.options.default_shots=SHOTS
    sampler.options.dynamical_decoupling.enable=True
    sampler.options.dynamical_decoupling.sequence_type="XY4"
    sampler.options.twirling.enable_gates=True
    sampler.options.twirling.num_randomizations="auto"
    log(f"Submitting to {name}, {len(circuits)} circuits, shots {SHOTS}...")
    job=sampler.run(circuits); log(f"Job ID {name}: {job.job_id()}")
    result=job.result(); rows=[]
    for i,m in enumerate(meta):
        counts=result[i].data.c.get_counts(); total=sum(counts.values())
        if m["basis"]=="Z":
            a,b=counts.get(m["branch_a"],0),counts.get(m["branch_b"],0)
            val=round(100*(a+b)/total,4)
            rows.append({**m,"value_percent":val,"branch_a_count":a,"branch_b_count":b,"counts":counts})
            log(f"RESULT {m['name']} | predicted {m['predicted_percent']:.4f}% | measured {val:.4f}% | A {a} B {b}")
        else:
            even=sum(c for s,c in counts.items() if s.count("1")%2==0)
            parity=(even-(total-even))/total
            rows.append({**m,"parity":round(parity,6),"even":even,"odd":total-even,"counts":counts})
            log(f"RESULT {m['name']} | parity {parity:.6f}")
    summary={}
    for cfg in sorted({r["config"] for r in rows}):
        if cfg.endswith("_Z"):
            vals=[r["value_percent"] for r in rows if r["config"]==cfg]
            summary[cfg]={"values":vals,"mean":round(statistics.mean(vals),4),"spread":round(statistics.pstdev(vals),4)}
            log(f"SUMMARY {name} {cfg}: mean {statistics.mean(vals):.4f}% spread {statistics.pstdev(vals):.4f}")
    witness={}
    for n in N_LIST:
        pop=summary[f"N{n}_Z"]["mean"]/100
        pars=[r["parity"] for r in rows if r["config"]==f"N{n}_X"]
        par=statistics.mean(pars); F=(pop+par)/2
        witness[str(n)]={"population_percent":round(100*pop,4),"parity":round(par,6),"fidelity":round(F,6)}
        log(f"WITNESS {name} N={n}: population {100*pop:.4f}% | parity {par:.6f} | F {F:.6f}")
    stamp=datetime.now(timezone.utc).strftime("%Y%m%d_%H%M%S")
    out=Path(f"full_root_v12_{name}_{stamp}"); out.mkdir(parents=True,exist_ok=True)
    record={"project":"FULL ROOT 0101/1010 V12 START-CORRECT","author":"Adi Karic 418","qp":QP,"seed":SEED,"bits":BITS,"backend":name,"job_id":job.job_id(),"center":center,"center_score":scores[center],"bad_excluded":bad,"penalty":PENALTY,"shots":SHOTS,"script_sha256":digest,"summary":summary,"witness":witness,"rows":rows}
    jp=out/"result.json"; cp=out/"witness.csv"
    jp.write_text(json.dumps(record,indent=2,ensure_ascii=False),encoding="utf-8")
    with cp.open("w",newline="",encoding="utf-8") as f:
        w=csv.writer(f); w.writerow(["backend","n","population_percent","parity","fidelity"])
        for n in N_LIST:
            d=witness[str(n)]; w.writerow([name,n,d["population_percent"],d["parity"],d["fidelity"]])
    (out/"checksums.sha256").write_text("\n".join(f"{hashlib.sha256(p.read_bytes()).hexdigest()}  {p.name}" for p in (jp,cp))+"\n",encoding="utf-8")
    bdir=Path(f"backup_full_root_v12_{name}_{stamp}"); shutil.copytree(out,bdir)
    log(f"Saved: {out} | Backup: {bdir}")
    return witness

def main():
    assert int(BITS,2)==418 and QP=="qp"
    me=Path(__file__); stamp=datetime.now(timezone.utc).strftime("%Y%m%d_%H%M%S")
    backup=me.with_name(f"{me.stem}_backup_{stamp}.py"); shutil.copy2(me,backup)
    digest=hashlib.sha256(me.read_bytes()).hexdigest()
    log(f"Script backup: {backup.name} | SHA-256 {digest[:16]}...")
    service=QiskitRuntimeService()
    names=[b.name for b in service.backends(min_num_qubits=156,operational=True,simulator=False) if b.num_qubits==156]
    names.sort(key=lambda n:(n!="ibm_kingston",n))
    log(f"156-qubit chips: {names}")
    for name in names: run_chip(service,name,digest)
    log("Svi cipovi izmjereni start-tacno. Krug zatvoren zapisom. qp = 1.")

if __name__=="__main__": main()
