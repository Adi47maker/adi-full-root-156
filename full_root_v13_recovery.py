#!/usr/bin/env python3
# FULL ROOT V13 RECOVERY | Adi Karic 418 | qp = 1
# Fetch finished job by ID, no new submission, no quota spent.
import csv, hashlib, json, shutil, time
from datetime import datetime, timezone
from pathlib import Path
from qiskit_ibm_runtime import QiskitRuntimeService
SEED=418; BITS="110100010"; qp="qp"; BACKEND_NAME="ibm_kingston"
JOB_ID="dcn58cks3rfc73bg7pn0"
N_LIST=[64,96,112,128,156]; PENALTY=0.002; BAD=0.025; T0=time.time()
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
    bad={q for q in range(156) if readout[q]>BAD}
    nodes,parent,depth,vis=[center],{center:None},{center:0},{center}
    while len(nodes)<size:
        best=None
        for a in vis:
            for b in graph[a]:
                if b not in vis:
                    c=edge.get((min(a,b),max(a,b)),0.01)+readout[b]+PENALTY*(depth[a]+1)+(0.05 if b in bad else 0.0)
                    if best is None or c<best[0]: best=(c,a,b)
        _,a,b=best; vis.add(b); parent[b]=a; depth[b]=depth[a]+1; nodes.append(b)
    return nodes,parent
def branches(nodes):
    idx={q:i for i,q in enumerate(nodes)}; n=len(nodes); flip=nodes[::2][:n//2]
    bits=["0"]*n
    for q in flip: bits[n-1-idx[q]]="1"
    A="".join(bits); B="".join("1" if c=="0" else "0" for c in A)
    return A,B
def main():
    assert int(BITS,2)==418 and qp=="qp"
    service=QiskitRuntimeService(); backend=service.backend(BACKEND_NAME)
    readout,edge,scores=calibration(backend); center=min(scores,key=scores.get)
    log(f"Backend {backend.name} | center {center} score {scores[center]:.6f}")
    graph=graph_of(backend); meta=[]
    for n in N_LIST:
        nodes,parent=greedy(graph,center,readout,edge,n); A,B=branches(nodes)
        for basis in ("Z","X"): meta.append({"name":f"N{n}_{basis}","n":n,"basis":basis,"nodes":nodes,"branch_a":A,"branch_b":B})
    log(f"Fetching job {JOB_ID} ...")
    job=service.job(JOB_ID); log(f"Job status: {job.status()}")
    result=job.result(); rows=[]; by={}
    for i,m in enumerate(meta):
        counts=result[i].data.c.get_counts(); total=sum(counts.values())
        if m["basis"]=="Z":
            a,b=counts.get(m["branch_a"],0),counts.get(m["branch_b"],0); pop=(a+b)/total
            rows.append({**m,"population_percent":round(100*pop,4),"branch_a_count":a,"branch_b_count":b,"counts":counts}); by.setdefault(m["n"],{})["pop"]=pop
            log(f"RESULT {m['name']} | population {100*pop:.4f}% | A {a} B {b} | total {total}")
        else:
            even=sum(c for s,c in counts.items() if s.count("1")%2==0); odd=total-even; parity=(even-odd)/total
            rows.append({**m,"parity":round(parity,6),"even":even,"odd":odd,"counts":counts}); by.setdefault(m["n"],{})["parity"]=parity
            log(f"RESULT {m['name']} | parity {parity:.6f} | even {even} odd {odd}")
    if abs(by[64]["pop"]*100-7.7050)>0.0001:
        log("WARNING: N64 population does not match 7.7050, calibration changed, branches may differ")
    else:
        log("CHECK OK: N64 population matches 7.7050 from crashed run")
    witness={}
    for n in sorted(by):
        pop,par=by[n]["pop"],by[n]["parity"]; F=(pop+par)/2
        witness[str(n)]={"population_percent":round(100*pop,4),"parity":round(par,6),"fidelity":round(F,6)}
        log(f"WITNESS N={n}: population {100*pop:.4f}% | parity {par:.6f} | F {F:.6f}")
    stamp=datetime.now(timezone.utc).strftime("%Y%m%d_%H%M%S"); out=Path(f"full_root_v13_recovery_{stamp}"); out.mkdir(parents=True,exist_ok=True)
    record={"project":"FULL ROOT 0101/1010 V13 RECOVERY","author":"Adi Karic 418","qp":qp,"seed":SEED,"bits":BITS,"backend":backend.name,"job_id":JOB_ID,"center":center,"witness":witness,"rows":rows}
    jp=out/"result.json"; cp=out/"witness.csv"; jp.write_text(json.dumps(record,indent=2,ensure_ascii=False),encoding="utf-8")
    with cp.open("w",newline="",encoding="utf-8") as f:
        w=csv.writer(f); w.writerow(["n","population_percent","parity","fidelity"])
        for n in sorted(by):
            d=witness[str(n)]; w.writerow([n,d["population_percent"],d["parity"],d["fidelity"]])
    (out/"checksums.sha256").write_text("\n".join(f"{hashlib.sha256(p.read_bytes()).hexdigest()}  {p.name}" for p in (jp,cp))+"\n",encoding="utf-8")
    bdir=Path(f"backup_full_root_v13_recovery_{stamp}"); shutil.copytree(out,bdir)
    log(f"Saved: {out} | Backup: {bdir}"); log("Krug zatvoren zapisom. qp = 1.")
if __name__=="__main__": main()
