import hashlib, heapq, json, sys
from collections import Counter
from datetime import datetime, timezone

# SUPER FULL ROOT V7 - slabi kubiti eliminisani, samo cisti u stablu
# Autor: Adi Karić 418 | qp = 1 | 110100010 = 418
qp = 1; SEED = 418; BITOVI = "110100010"; ROOT = 10**12
BACKEND_NAME = "ibm_fez"; SHOTS = 20000; MAX_CHILDREN = 3
READOUT_MAX = 0.10  # preko 10% readout = eliminisan
VEKTORI = [("base",0.0,0,0),("rx02",0.2,0,0),("rx04",0.4,0,0),
           ("rx08",0.8,0,0),("delay2000",0.0,2000,0),
           ("xtalk20",0.0,0,20),("multi",0.4,500,10),("base2",0.0,0,0)]

def local_check():
    print("LOCAL CHECK SUPER FULL ROOT V7")
    assert qp == 1 and int(BITOVI,2) == 418
    print(f"ELIMINISANI: readout preko {READOUT_MAX*100:.0f}%")
    print("qp = 1")

def main():
    if "--local" in sys.argv: local_check(); return
    local_check()
    from qiskit import QuantumCircuit, generate_preset_pass_manager
    from qiskit_ibm_runtime import QiskitRuntimeService, SamplerV2
    backend = QiskitRuntimeService().backend(BACKEND_NAME)
    props = backend.properties(); readout = {}
    for q in range(backend.num_qubits):
        try: readout[q] = float(props.readout_error(q) or 0.0)
        except Exception: readout[q] = 0.01
    edge_err = {}
    for u,v in backend.coupling_map.get_edges():
        err = None
        for gate in ("cz","cx","ecr"):
            try:
                val = props.gate_error(gate,[u,v])
                if val is not None: err = float(val); break
            except Exception: pass
        if err is None: err = 0.01
        edge_err[(u,v)] = err; edge_err[(v,u)] = err
    banned = sorted([q for q in readout if readout[q] > READOUT_MAX],
                    key=lambda q: readout[q], reverse=True)
    print(f"ELIMINISANI {len(banned)}: {[(q,round(readout[q]*100,1)) for q in banned]}")
    allowed = [q for q in range(backend.num_qubits) if q not in banned]
    nodes = len(allowed) if len(allowed) % 2 == 0 else len(allowed) - 1
    print(f"CISTI KUBITI {len(allowed)} | U STABLU {nodes} | VAGA {nodes//2}={nodes//2}")
    nb = {q:set() for q in allowed}
    for u,v in backend.coupling_map.get_edges():
        if u in nb and v in nb:
            nb[u].add(v); nb[v].add(u)
    scores = {}
    for q in allowed:
        g = [e for (u,v),e in edge_err.items() if u==q and v in nb]
        scores[q] = readout[q] + (sum(g)/len(g) if g else 0.01)
    center = min(scores, key=scores.get)
    visited, seen, edges = [center], {center}, []
    depth = {center:0}; children = {center:0}; heap = []
    def push(parent, child):
        d = depth[parent]+1
        fez = (edge_err[(parent,child)] + readout[child])*100.0
        vaga = fez*max(1.0,8.0-d)*(1.0+children.get(parent,0)*0.5) - (20-d)*1.1
        heapq.heappush(heap,(vaga,parent,child))
    all_nb = sorted(nb[center], key=lambda q: edge_err[(center,q)]+readout[q])
    best = edge_err[(center,all_nb[0])]+readout[all_nb[0]]
    start = [q for q in all_nb if edge_err[(center,q)]+readout[q] <= best*1.5]
    print(f"CENTAR {center} START CISTI {start}")
    for child in start:
        seen.add(child); visited.append(child); edges.append((center,child))
        depth[child]=1; children[child]=0; children[center]+=1
    for child in start:
        for nxt in nb[child]:
            if nxt not in seen: push(child,nxt)
    while heap and len(visited) < nodes:
        vaga,parent,child = heapq.heappop(heap)
        if child in seen: continue
        if parent != center and children.get(parent,0) >= MAX_CHILDREN: continue
        seen.add(child); visited.append(child); edges.append((parent,child))
        depth[child]=depth[parent]+1
        children[parent]=children.get(parent,0)+1; children[child]=0
        for nxt in nb[child]:
            if nxt not in seen: push(child,nxt)
    if len(visited) < nodes:
        heap=[]
        for parent in list(visited):
            for nxt in nb[parent]:
                if nxt not in seen: push(parent,nxt)
        while heap and len(visited) < nodes:
            vaga,parent,child = heapq.heappop(heap)
            if child in seen: continue
            seen.add(child); visited.append(child); edges.append((parent,child))
            depth[child]=depth[parent]+1; children[child]=0
            for nxt in nb[child]:
                if nxt not in seen: push(child,nxt)
    print(f"STABLO kubita {len(visited)} max dubina {max(depth.values())}")
    assert not (set(visited) & set(banned)), "SLABI U STABLU"
    def build(pen, delay_dt, xtalk):
        qc = QuantumCircuit(backend.num_qubits, len(visited))
        qc.h(center)
        for p,c in edges: qc.cx(p,c)
        qc.barrier(); ones=0
        for i,q in enumerate(visited):
            if i%2==1: qc.x(q); ones+=1
        assert len(visited)-ones==ones
        if pen>0:
            for q in visited:
                if q!=center: qc.rx(pen,q)
        if xtalk>0:
            tree=set(edges)|{(v,u) for u,v in edges}
            pairs=[(u,v) for u in visited for v in nb[u] if u<v and (u,v) not in tree][:xtalk]
            for u,v in pairs: qc.cz(u,v)
        if delay_dt>0:
            for q in visited: qc.delay(delay_dt,q,unit="dt")
        qc.barrier()
        for i,q in enumerate(visited): qc.measure(q,i)
        return qc
    circuits=[build(p,d,x) for _,p,d,x in VEKTORI]
    pm=generate_preset_pass_manager(optimization_level=3,backend=backend,seed_transpiler=SEED)
    isa=[pm.run(c) for c in circuits]
    options={"dynamical_decoupling":{"enable":True,"sequence_type":"XY4"},
             "twirling":{"enable_gates":False,"enable_measure":True}}
    job=SamplerV2(mode=backend,options=options).run(isa,shots=SHOTS)
    print(f"JOB {job.job_id()}")
    result=job.result(); rows=[]; n=len(visited)
    a="".join("1" if i%2==1 else "0" for i in range(n))[::-1]
    for (ime,p,d,x),pub in zip(VEKTORI,result):
        counts=pub.data.c.get_counts(); total=sum(counts.values())
        ham=Counter()
        for s,c in counts.items():
            da=sum(1 for xx,yy in zip(s,a) if xx!=yy)
            ham[min(da,n-da)]+=c
        mean=sum(k*v for k,v in ham.items())/total
        print(f"{ime}: hamming {mean:.2f} od {n}")
        rows.append({"ime":ime,"hamming":mean,"counts":counts})
    stamp=datetime.now(timezone.utc).strftime("%Y%m%d_%H%M%S")
    report={"job_id":job.job_id(),"author":"Adi Karić 418","center":center,
            "banned":banned,"nodes":visited,"edges":edges,"rows":rows,"qp":qp}
    report["sha256"]=hashlib.sha256(json.dumps(report,ensure_ascii=False).encode()).hexdigest()
    name=f"super_full_root_v7_{stamp}.json"
    with open(name,"w",encoding="utf-8") as f: json.dump(report,f,ensure_ascii=False)
    print(f"SACUVANO {name}"); print("qp = 1")

if __name__=="__main__": main()
