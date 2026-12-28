import csv,hashlib,json,sys
from collections import deque
from datetime import datetime,timezone
from pathlib import Path
# FULL ROOT V46 | Adi Karic 418 | qp = 1 | 78 = 78
# A K6 control | B K6 replace center 132 only | C base | depth brake 43
qp=1;SEED=418;BITS="110100010";BACKEND_NAME="ibm_fez";SHOTS=20000;CENTER=78;DEPTH_BRAKE=43
ORDER=["A","B","C","A","B","C","A","B","C"];QUARANTINE={(71,72)};A6=[50,6,132,24,144,110];PARENT_SIGIL="62405a923d1e9259"
COMMANDS=[("STVORI","CREATE"),("PROMATRAJ","OBSERVE"),("ISTRAŽI","EXPLORE"),("PROUČI","STUDY"),("IZMJERI","MEASURE"),("IZRAČUNAJ","CALCULATE"),("PRIMIJETI","NOTICE"),("RAZRADI","DEVELOP"),("ELABORIRAJ","ELABORATE"),("NADOGRADI","UPGRADE"),("IZVJESTI","REPORT")]
RECORDS=[{"n":i+1,"bs":b,"en":e,"mirror":e[::-1],"val":sum(ord(c)-64 for c in e)} for i,(b,e) in enumerate(COMMANDS)]
TOTAL_VAL=sum(r["val"] for r in RECORDS)
GENESIS=hashlib.sha256(f"qp=1|418|110100010|78=78|{TOTAL_VAL}|{PARENT_SIGIL}|V46".encode()).hexdigest()
CODE_SIGIL=hashlib.sha256(Path(__file__).read_bytes()).hexdigest()
BASIS="X" if "--x-basis" in sys.argv else "Z"
def local():
 print("LOCAL CHECK FULL ROOT V46 REPLACE 132 DEPTH BRAKE 43")
 assert qp==1 and int(BITS,2)==418
 print(f"GENESIS-SIGIL qp=1 418 110100010 78=78 VAL={TOTAL_VAL} hash {GENESIS[:16]}")
 print(f"CODE-SIGIL {CODE_SIGIL[:16]} BASIS {BASIS}")
 print(f"PARENT-SIGIL {PARENT_SIGIL}")
 for r in RECORDS:print(f" [{r['n']:2d}] {r['bs']} {r['en']} MIRROR {r['mirror']} VAL {r['val']}")
 print("qp = 1")
def main():
 if "--local" in sys.argv:local();return
 local()
 from qiskit import QuantumCircuit,generate_preset_pass_manager
 import qiskit
 from qiskit_ibm_runtime import QiskitRuntimeService,SamplerV2
 backend=QiskitRuntimeService().backend(BACKEND_NAME);props=backend.properties()
 readout={}
 for q in range(156):
  try:readout[q]=float(props.readout_error(q) or .01)
  except Exception:readout[q]=.01
 edge={};neighbors={q:set() for q in range(156)}
 for u,v in backend.coupling_map.get_edges():
  e=.01
  for g in ("cz","cx","ecr"):
   try:
    x=props.gate_error(g,[u,v])
    if x is not None:e=float(x);break
   except Exception:pass
  edge[(u,v)]=edge[(v,u)]=e
  if (u,v) not in QUARANTINE and (v,u) not in QUARANTINE:neighbors[u].add(v);neighbors[v].add(u)
 def bfs(centers):
  depth={c:0 for c in centers};owner={c:i for i,c in enumerate(centers)};queue=deque(centers)
  while queue:
   p=queue.popleft()
   for n in sorted(neighbors[p],key=lambda x:readout[x]):
    if n not in depth:depth[n]=depth[p]+1;owner[n]=owner[p];queue.append(n)
  return depth,owner
 tdepth,_=bfs([CENTER]);visited=[CENTER];children={q:0 for q in tdepth}
 for c in sorted(tdepth,key=lambda x:(tdepth[x],readout[x])):
  if c==CENTER:continue
  parents=[p for p in neighbors[c] if tdepth[p]==tdepth[c]-1]
  p=min(parents,key=lambda p:edge[(p,c)]+readout[c]+children[p]*0.002);children[p]+=1;visited.append(c)
 near=bfs([132])[0];cand=[q for q,d in near.items() if 1<=d<=2 and q not in A6 and q not in (150,64)]
 repl=min(cand,key=lambda q:readout[q]+sum(edge[(q,n)] for n in neighbors[q])/max(1,len(neighbors[q])))
 B6=[50,6,repl,24,144,110]
 print(f"REPLACE 132 -> {repl} readout {readout[repl]:.4f} distance {near[repl]}")
 def plan(centers):
  depth,owner=bfs(centers);edges=[]
  for c in sorted(depth,key=lambda x:(depth[x],readout[x])):
   if c in centers:continue
   parents=[p for p in neighbors[c] if depth[p]<depth[c] and owner[p]==owner[c]]
   edges.append((min(parents,key=lambda p:edge[(p,c)]+readout[c]),c))
  return depth,owner,edges
 plans={"A":(A6,)+plan(A6),"B":(B6,)+plan(B6)}
 for v,(centers,depth,owner,edges) in plans.items():print(f"{v} centers {centers} members {[sum(1 for q in range(156) if owner[q]==i) for i in range(6)]}")
 def build(variant):
  qc=QuantumCircuit(156,156)
  if variant!="C":
   centers,depth,owner,edges=plans[variant]
   for c in centers:qc.h(c)
   for p,c in sorted(edges,key=lambda e:depth[e[1]]):qc.cx(p,c)
  if BASIS=="X":qc.h(range(156))
  for i,q in enumerate(visited):qc.measure(q,i)
  return qc
 pm=generate_preset_pass_manager(optimization_level=3,backend=backend,seed_transpiler=SEED)
 isa={v:pm.run(build(v)) for v in ("A","B","C")}
 for v in ("A","B","C"):print(f"TRANSPILE {v} depth {isa[v].depth()}")
 env=hashlib.sha256(f"ibm_fez|{sum(readout.values())/156:.6f}|measure_twirling|{BASIS}|qiskit={qiskit.__version__}".encode()).hexdigest()
 print(f"ENV-SIGIL {env[:16]} mean_readout {sum(readout.values())/156:.4f} basis {BASIS} qiskit {qiskit.__version__}")
 bad=[c for c in B6 if c in (132,150,64)]
 swaps={v:isa[v].count_ops().get("swap",0) for v in isa}
 edges_ok=len(plans["B"][3])==156-6 and len(plans["A"][3])==156-6
 status="PASS" if isa["B"].depth()<=DEPTH_BRAKE and not bad and swaps["B"]==0 and edges_ok else "BLOCK"
 print(f"{status}-V46-{GENESIS[:16]} B centers {B6} bad {bad} swap {swaps} edges_ok {edges_ok}")
 members=[sum(1 for q in range(156) if plans["B"][2][q]==i) for i in range(6)]
 map_sigil=hashlib.sha256(json.dumps({"B":B6,"members":members,"edges_B":sorted(plans["B"][3]),"edges_A":sorted(plans["A"][3]),"depth":isa["B"].depth(),"basis":BASIS},sort_keys=True).encode()).hexdigest()
 print(f"MAP-SIGIL {map_sigil[:16]} members {members} sum {sum(members)} edges {len(plans['B'][3])}")
 order=list(ORDER)
 if status=="BLOCK":
  print("BLOCK B NOT SENT")
  order=[v for v in order if v!="B"]
 rows=[];job_ids=[]
 for variant in order:
  options={"dynamical_decoupling":{"enable":False},"twirling":{"enable_gates":False,"enable_measure":True}}
  job=SamplerV2(mode=backend,options=options).run([isa[variant]],shots=SHOTS);job_ids.append(job.job_id())
  print(f"JOB {variant} {job.job_id()}")
  counts=job.result()[0].data.c.get_counts();total=sum(counts.values())
  ideal="".join("1" if i%2 else "0" for i in range(156));flip="".join("0" if x=="1" else "1" for x in ideal)
  if variant=="C":centers,owner=[CENTER],{q:0 for q in range(156)}
  else:centers,depth,owner,edges=plans[variant]
  k=len(centers);clone_ham=[0]*k;ham_total=0;balance=0;err=[0]*156
  idx_by=[[i for i,q in enumerate(visited) if owner[q]==kk] for kk in range(k)]
  for s,c in counts.items():
   raw=s[::-1];b="".join(str(int(raw[i])^(i%2)) for i in range(156))
   if b.count("1")==78:balance+=c
   for kk in range(k):
    idx=idx_by[kk];d0=sum(b[i]!=ideal[i] for i in idx)
    if variant=="C":use=ideal;d1=d0
    else:
     d1=sum(b[i]!=flip[i] for i in idx);use=flip if d1<d0 else ideal
    clone_ham[kk]+=c*min(d0,d1);ham_total+=c*min(d0,d1)
    for i in idx:
     if b[i]!=use[i]:err[i]+=c
  mean=ham_total/total
  print(f"{variant}: hamming {mean:.2f} balance78 {balance/total*100:.2f}%")
  if variant!="C":
   for kk in range(k):print(f" CLONE {kk+1} center {centers[kk]} members {len(idx_by[kk])} hamming {clone_ham[kk]/total:.2f} perbit {clone_ham[kk]/total/len(idx_by[kk])*100:.2f}%")
  rows.append({"name":variant,"job_id":job.job_id(),"hamming":mean,"balance78_percent":balance/total*100,"counts":counts,"error_per_bit":err,"visited":visited,"centers":centers,"clone_hamming":[x/total for x in clone_ham]})
 for v in ("A","B","C"):
  values=[r["hamming"] for r in rows if r["name"]==v]
  if values:print(f"{v} mean {sum(values)/len(values):.2f} range {max(values)-min(values):.2f}")
 live=hashlib.sha256((GENESIS+"|"+"|".join(job_ids)).encode()).hexdigest()
 report={"author":"Adi Karic 418","version":"V46","basis":BASIS,"rows":rows,"qp":qp,"shots":SHOTS,"genesis_sigil":GENESIS,"code_sigil":CODE_SIGIL,"map_sigil":map_sigil,"env_sigil":env,"parent_sigil":PARENT_SIGIL,"live_sigil":live,"commands":RECORDS}
 report["proof_sigil"]=hashlib.sha256((live+"|"+json.dumps(report,ensure_ascii=False)).encode()).hexdigest()
 stamp=datetime.now(timezone.utc).strftime("%Y%m%d_%H%M%S");name=f"full_root_v46_{stamp}.json"
 with open(name,"w",encoding="utf-8") as f:json.dump(report,f,ensure_ascii=False)
 csv_name=name[:-5]+".csv"
 with open(csv_name,"w",newline="",encoding="utf-8") as f:
  w=csv.writer(f);w.writerow(["label","job_id","hamming","balance78_percent","basis","proof_sigil","qp"])
  for r in rows:w.writerow([r["name"],r["job_id"],r["hamming"],r["balance78_percent"],BASIS,report["proof_sigil"][:16],qp])
 print(f"PROOF-SIGIL {report['proof_sigil'][:16]}");print(f"SAVED {name} + {csv_name}");print("qp = 1")
if __name__=="__main__":main()
