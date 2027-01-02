import hashlib, heapq, json, math, sys
from collections import Counter
from datetime import datetime, timezone
# SUPER FULL ROOT V12 - KLON CISTAC prije i poslije pravog mjerenja
# Autor: Adi Karić 418 | qp = 1 | 110100010 = 418 | 78 = 78 | shots 20000
qp=1; SEED=418; BITOVI="110100010"
BACKEND_NAME="ibm_fez"; NODES=156; SHOTS=20000; MAX_CHILDREN=3
VEKTORI=[("klon_prije",0.0,0,0),("base",0.0,0,0),("rx02",0.2,0,0),("rx04",0.4,0,0),
         ("rx08",0.8,0,0),("delay2000",0.0,2000,0),("xtalk20",0.0,0,20),
         ("multi",0.4,500,10),("base2",0.0,0,0),("klon_poslije",0.0,0,0)]
KOMANDE=["STVORI","PROMATRAJ","ISTRAŽI","PROUČI","IZMJERI","IZRAČUNAJ","PRIMIJETI","RAZRADI","ELABORIRAJ","NADOGRADI","IZVJESTI"]
PANINI_NIT=[(i+1,KOMANDE[i],round((i+1)*3998/11)) for i in range(11)]
SIGIL={"znak":"qp","qp":1,"bitovi":"110100010","broj":418,"kubiti":156,"vaga":"78=78","centar":0,"panini":3998,"autor":"Adi Karić 418"}
SIGIL_HASH=hashlib.sha256(json.dumps(SIGIL,sort_keys=True,ensure_ascii=False).encode()).hexdigest()
def local_check():
    print("LOCAL CHECK SUPER FULL ROOT V12 KLON CISTAC")
    assert qp==1 and int(BITOVI,2)==418 and NODES//2==78 and SHOTS==20000
    print(f"SIGIL qp=1 418 156 78=78 hash {SIGIL_HASH[:16]}")
    for r,k,m in PANINI_NIT: print(f"PANINI NIT {r} | {k} | mjesto {m} od 3998")
    print("qp = 1")
def main():
    if "--local" in sys.argv: local_check(); return
    local_check()
    from qiskit import QuantumCircuit, generate_preset_pass_manager
    from qiskit_ibm_runtime import QiskitRuntimeService, SamplerV2
    backend=QiskitRuntimeService().backend(BACKEND_NAME)
    props=backend.properties(); readout={}
    for q in range(backend.num_qubits):
        try: readout[q]=float(props.readout_error(q) or 0.0)
        except Exception: readout[q]=0.01
    edge_err={}
    for u,v in backend.coupling_map.get_edges():
        err=None
        for gate in ("cz","cx","ecr"):
            try:
                val=props.gate_error(gate,[u,v])
                if val is not None: err=float(val); break
            except Exception: pass
        if err is None: err=0.01
        edge_err[(u,v)]=err; edge_err[(v,u)]=err
    nb={q:set() for q in range(backend.num_qubits)}
    for u,v in backend.coupling_map.get_edges(): nb[u].add(v); nb[v].add(u)
    scores={}
    for q in range(backend.num_qubits):
        g=[e for (u,v),e in edge_err.items() if u==q]
        scores[q]=readout[q]+(sum(g)/len(g) if g else 0.01)
    top=sorted(scores,key=scores.get)[:5]
    print(f"TOP CENTRI {[(q,round(scores[q]*100,2)) for q in top]}")
    weak=sorted(readout,key=readout.get,reverse=True)[:5]
    print(f"SLABI READOUT {[(q,round(readout[q]*100,1)) for q in weak]}")
    def build_tree(center):
        visited,seen,edges=[center],{center},[]
        depth={center:0}; children={center:0}; path={center:0.0}; heap=[]
        def push(parent,child):
            d=depth[parent]+1
            fez=(edge_err[(parent,child)]+readout[child])*100.0
            vaga=(fez*max(1.0,8.0-d)*(1.0+children.get(parent,0)*0.5)
                  -(20-d)*1.1+max(0,d-22)**2*2.0+path[parent]*0.3)
            heapq.heappush(heap,(vaga,parent,child))
        for nxt in nb[center]: push(center,nxt)
        while heap and len(visited)<NODES:
            vaga,parent,child=heapq.heappop(heap)
            if child in seen: continue
            if parent!=center and children.get(parent,0)>=MAX_CHILDREN: continue
            seen.add(child); visited.append(child); edges.append((parent,child))
            depth[child]=depth[parent]+1
            path[child]=path[parent]+edge_err[(parent,child)]*100+readout[child]*100
            children[parent]=children.get(parent,0)+1; children[child]=0
            for nxt in nb[child]:
                if nxt not in seen: push(child,nxt)
        if len(visited)<NODES:
            heap=[]
            for parent in list(visited):
                for nxt in nb[parent]:
                    if nxt not in seen: push(parent,nxt)
            while heap and len(visited)<NODES:
                vaga,parent,child=heapq.heappop(heap)
                if child in seen: continue
                seen.add(child); visited.append(child); edges.append((parent,child))
                depth[child]=depth[parent]+1
                path[child]=path[parent]+edge_err[(parent,child)]*100+readout[child]*100
                children[child]=0
                for nxt in nb[child]:
                    if nxt not in seen: push(child,nxt)
        score=sum(path[q] for q in visited)/len(visited)+max(depth.values())*2.0
        return score,visited,edges,depth,children
    kandidati=[]
    for c in top:
        s,v,e,d,ch=build_tree(c); kandidati.append((s,c,v,e,d,ch))
        print(f"KANDIDAT centar {c} skor {s:.2f} dubina {max(d.values())}")
    kandidati.sort(key=lambda x:x[0])
    _,center,visited,edges,depth,children=kandidati[0]
    assert len(visited)==NODES and len(edges)==NODES-1
    print(f"STABLO V12 centar {center} max dubina {max(depth.values())}")
    print(f"START GRANE {[(p,c) for p,c in edges if depth[c]<=2]}")
    def build(pen,delay_dt,xtalk):
        qc=QuantumCircuit(backend.num_qubits,len(visited)); qc.h(center)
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
    print(f"TRANSPILE DUBINA {[c.depth() for c in isa]}")
    options={"dynamical_decoupling":{"enable":True,"sequence_type":"XY4"},
             "twirling":{"enable_gates":False,"enable_measure":True}}
    job=SamplerV2(mode=backend,options=options).run(isa,shots=SHOTS)
    print(f"JOB {job.job_id()}")
    result=job.result(); rows=[]
    a="".join("1" if i%2==1 else "0" for i in range(NODES))[::-1]
    for (ime,p,d,x),pub in zip(VEKTORI,result):
        counts=pub.data.c.get_counts(); total=sum(counts.values()); ham=Counter()
        for s,c in counts.items():
            da=sum(1 for xx,yy in zip(s,a) if xx!=yy); ham[min(da,NODES-da)]+=c
        mean=sum(k*v for k,v in ham.items())/total
        print(f"{ime}: hamming {mean:.2f} ({100*mean/NODES:.1f}%)")
        rows.append({"ime":ime,"hamming":mean,"counts":counts})
    h={r["ime"]:r["hamming"] for r in rows}
    klon_sredina=(h["klon_prije"]+h["klon_poslije"])/2
    print(f"KLON CISTAC prije {h['klon_prije']:.2f} poslije {h['klon_poslije']:.2f} sredina {klon_sredina:.2f}")
    print(f"KLON SUM razlika klonova {abs(h['klon_prije']-h['klon_poslije']):.2f}")
    print(f"PRAVO base {h['base']:.2f} base2 {h['base2']:.2f} drift {abs(h['base']-h['base2']):.2f}")
    print(f"OCISCENO base minus klon drift {h['base']-abs(h['klon_prije']-h['klon_poslije'])/2:.2f}")
    xs=[0.2,0.4,0.8]; ys=[h["rx02"],h["rx04"],h["rx08"]]
    mx=sum(xs)/3; my=sum(ys)/3
    rx_nagib=sum((x-mx)*(y-my) for x,y in zip(xs,ys))/sum((x-mx)**2 for x in xs)
    print(f"RX NAGIB {rx_nagib:.2f} | DELAY minus base {h['delay2000']-h['base']:.2f}")
    base_row=[r for r in rows if r["ime"]=="base"][0]
    base_counts=base_row["counts"]; total=sum(base_counts.values()); q_err=[0.0]*NODES
    for s,c in base_counts.items():
        da=sum(1 for xx,yy in zip(s,a) if xx!=yy); flip=da<=NODES-da
        for i,ch in enumerate(s):
            target=a[i] if flip else ("1" if a[i]=="0" else "0")
            if ch!=target: q_err[NODES-1-i]+=c
    q_err=[e/total*100 for e in q_err]
    qubit_greske=sorted([(visited[i],round(q_err[i],2)) for i in range(NODES)],key=lambda x:-x[1])
    print(f"SLABI KUBITI MJERENI {qubit_greske[:10]}")
    pos={q:i for i,q in enumerate(visited)}; grana_greske=[]
    for p,c in edges:
        score=q_err[pos[p]]+q_err[pos[c]]+edge_err[(p,c)]*100+readout[c]*100
        grana_greske.append((p,c,round(score,2),depth[c]))
    grana_greske.sort(key=lambda x:-x[2])
    print(f"SLABE GRANE {grana_greske[:10]}")
    karantena=[[g[0],g[1]] for g in grana_greske if g[2]>=120]
    print(f"KARANTENA GRANE {karantena}")
    print(f"DUBINA LISTOVA max {max(depth.values())} listovi {sum(1 for q in visited if children.get(q,0)==0)}")
    stamp=datetime.now(timezone.utc).strftime("%Y%m%d_%H%M%S")
    report={"job_id":job.job_id(),"author":"Adi Karić 418","center":center,"top_centri":top,
            "nodes":visited,"edges":edges,"rows":rows,"qp":qp,"shots":SHOTS,
            "klon_sredina":klon_sredina,"rx_nagib":rx_nagib,"karantena_grane":karantena,
            "slabi_kubiti_mjereni":qubit_greske[:20],"slabe_grane":grana_greske[:20],
            "sigil":SIGIL,"sigil_hash":SIGIL_HASH,"panini_nit":PANINI_NIT}
    report["sha256"]=hashlib.sha256(json.dumps(report,ensure_ascii=False).encode()).hexdigest()
    name=f"super_full_root_v12_{stamp}.json"
    with open(name,"w",encoding="utf-8") as f: json.dump(report,f,ensure_ascii=False)
    print(f"SACUVANO {name}"); print("qp = 1")
if __name__=="__main__": main()
