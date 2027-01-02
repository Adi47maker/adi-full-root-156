import hashlib, heapq, json, sys
from collections import Counter
from datetime import datetime, timezone

# SUPER FULL ROOT 156 V6 - slabi kubiti na listove, top centri, base+base2
# Autor: Adi Karić 418 | qp = 1 | 110100010 = 418 | 78 = 78
qp = 1; SEED = 418; BITOVI = "110100010"; ROOT = 10**12
BACKEND_NAME = "ibm_fez"; NODES = 156; SHOTS = 20000; MAX_CHILDREN = 3
VEKTORI = [("base",0.0,0,0),("rx02",0.2,0,0),("rx04",0.4,0,0),
           ("rx08",0.8,0,0),("delay500",0.0,500,0),("delay2000",0.0,2000,0),
           ("xtalk10",0.0,0,10),("xtalk20",0.0,0,20),("multi",0.4,500,10),
           ("base2",0.0,0,0)]

def local_check():
    print("LOCAL CHECK SUPER FULL ROOT V6")
    assert qp == 1 and int(BITOVI,2) == 418
    print(f"VEKTORI {len(VEKTORI)} base do base2")
    print("SLABI KUBITI: kasne u stablo, postaju listovi")
    print("qp = 1")

def errors(backend):
    props = backend.properties(); readout = {}
    for q in range(backend.num_qubits):
        try: readout[q] = float(props.readout_error(q) or 0.0)
        except Exception: readout[q] = 0.01
    edge_err = {}; real = fallback = 0
    for u,v in backend.coupling_map.get_edges():
        err = None
        for gate in ("cz","cx","ecr"):
            try:
                val = props.gate_error(gate,[u,v])
                if val is not None: err = float(val); break
            except Exception: pass
        if err is None: err = 0.01; fallback += 1
        else: real += 1
        edge_err[(u,v)] = err; edge_err[(v,u)] = err
    print(f"GRESKA GRANA stvarno {real} fallback {fallback}")
    return readout, edge_err

def main():
    if "--local" in sys.argv: local_check(); return
    local_check()
    from qiskit import QuantumCircuit, generate_preset_pass_manager
    from qiskit_ibm_runtime import QiskitRuntimeService, SamplerV2
    backend = QiskitRuntimeService().backend(BACKEND_NAME)
    readout, edge_err = errors(backend)
    nb = {q:set() for q in range(backend.num_qubits)}
    for u,v in backend.coupling_map.get_edges():
        nb[u].add(v); nb[v].add(u)
    scores = {}
    for q in range(backend.num_qubits):
        g = [e for (u,v),e in edge_err.items() if u==q]
        scores[q] = readout[q] + (sum(g)/len(g) if g else 0.01)
    top = sorted(scores, key=scores.get)[:5]
    print(f"TOP CENTRI {[(q, round(scores[q]*100,2)) for q in top]}")
    center = top[0]
    weak = sorted(readout, key=readout.get, reverse=True)[:10]
    print(f"SLABI READOUT {[(q, round(readout[q]*100,1)) for q in weak]}")
    visited, seen, edges = [center], {center}, []
    depth = {center:0}; children = {center:0}; heap = []
    def push(parent, child):
        d = depth[parent]+1
        fez = (edge_err[(parent,child)] + readout[child])*100.0
        leaf = 3.0 if readout[child] > 0.03 else 1.0  # slabi kasni = list
        vaga = fez*max(1.0,8.0-d)*(1.0+children.get(parent,0)*0.5)*leaf - (20-d)*1.1
        heapq.heappush(heap,(vaga,parent,child))
    all_nb = sorted(nb[center], key=lambda q: edge_err[(center,q)]+readout[q])
    best = edge_err[(center,all_nb[0])]+readout[all_nb[0]]
    start = [q for q in all_nb if edge_err[(center,q)]+readout[q] <= best*1.5]
    print(f"CENTAR {center} SUSJEDI {all_nb} START CISTI {start}")
    for child in start:
        seen.add(child); visited.append(child); edges.append((center,child))
        depth[child]=1; children[child]=0; children[center]+=1
    for child in start:
        for nxt in nb[child]:
            if nxt not in seen: push(child,nxt)
    while heap and len(visited) < NODES:
        vaga,parent,child = heapq.heappop(heap)
        if child in seen: continue
        if parent != center and children.get(parent,0) >= MAX_CHILDREN: continue
        seen.add(child); visited.append(child); edges.append((parent,child))
        depth[child]=depth[parent]+1
        children[parent]=children.get(parent,0)+1; children[child]=0
        for nxt in nb[child]:
            if nxt not in seen: push(child,nxt)
    if len(visited) < NODES:
        heap=[]
        for parent in list(visited):
            for nxt in nb[parent]:
                if nxt not in seen: push(parent,nxt)
        while heap and len(visited) < NODES:
            vaga,parent,child = heapq.heappop(heap)
            if child in seen: continue
            seen.add(child); visited.append(child); edges.append((parent,child))
            depth[child]=depth[parent]+1; children[child]=0
            for nxt in nb[child]:
                if nxt not in seen: push(child,nxt)
    assert len(visited)==len(set(visited))==NODES
    assert len(edges)==len(set(edges))==NODES-1
    leaves = [q for q in visited if children.get(q,0)==0]
    print(f"STABLO centar {center} max dubina {max(depth.values())} listova {len(leaves)}")
    print(f"SLABI NA LISTOVIMA {[q for q in weak if q in leaves]} od {weak}")
    def build(pen, delay_dt, xtalk):
        qc = QuantumCircuit(backend.num_qubits, len(visited))
        qc.h(center)
        for p,c in edges: qc.cx(p,c)
        qc.barrier(); ones=0
        for i,q in enumerate(visited):
            if i%2==1: qc.x(q); ones+=1
        assert len(visited)-ones==ones==78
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
    for (ime,*_),c in zip(VEKTORI,isa):
        print(f"KOLO {ime} dubina {c.depth()}")
    options={"dynamical_decoupling":{"enable":True,"sequence_type":"XY4"},
             "twirling":{"enable_gates":False,"enable_measure":True}}
    job=SamplerV2(mode=backend,options=options).run(isa,shots=SHOTS)
    print(f"JOB {job.job_id()}")
    result=job.result(); rows=[]
    a="".join("1" if i%2==1 else "0" for i in range(NODES))[::-1]
    for (ime,p,d,x),pub in zip(VEKTORI,result):
        counts=pub.data.c.get_counts(); total=sum(counts.values())
        ham=Counter()
        for s,c in counts.items():
            da=sum(1 for xx,yy in zip(s,a) if xx!=yy)
            ham[min(da,NODES-da)]+=c
        mean=sum(k*v for k,v in ham.items())/total
        print(f"{ime}: hamming {mean:.2f}")
        rows.append({"ime":ime,"pen":p,"delay":d,"xtalk":x,
                     "hamming":mean,"counts":counts})
    stamp=datetime.now(timezone.utc).strftime("%Y%m%d_%H%M%S")
    report={"job_id":job.job_id(),"author":"Adi Karić 418","center":center,
            "top_centri":top,"nodes":visited,"edges":edges,"rows":rows,"qp":qp}
    report["sha256"]=hashlib.sha256(json.dumps(report,ensure_ascii=False).encode()).hexdigest()
    name=f"super_full_root_156_v6_{stamp}.json"
    with open(name,"w",encoding="utf-8") as f: json.dump(report,f,ensure_ascii=False)
    print(f"SACUVANO {name}"); print(f"SHA256 {report['sha256']}"); print("qp = 1")

if __name__=="__main__": main()
