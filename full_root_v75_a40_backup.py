import csv,hashlib,json,math,sys
from collections import deque
from datetime import datetime,timezone
from pathlib import Path
# FULL ROOT V75 A40 SELECTIVE | Adi Karic 418 | qp = 1 | 78 = 78
qp=1;SEED=418;BITS="110100010";BACKEND_NAME="ibm_kingston";SHOTS=100000;PARENT_SIGIL="6da134ad0c376ea9"
ORDER=["F","B","C","F"]
A37=[50,6,132,24,144,110,80,20,60,100,120,140,30,70,90,115,135,150,108,130,109,131,146,118,111,116,129,112,113,121,8,32,52,82,26,72,92]
A40=A37+[22,152,94]
DEPTH_MAX=215;ANGLE=math.pi/2
COMMANDS=[("STVORI","CREATE"),("PROMATRAJ","OBSERVE"),("ISTRAŽI","EXPLORE"),("PROUČI","STUDY"),("IZMJERI","MEASURE"),("IZRAČUNAJ","CALCULATE"),("PRIMIJETI","NOTICE"),("RAZRADI","DEVELOP"),("ELABORIRAJ","ELABORATE"),("NADOGRADI","UPGRADE"),("IZVJESTI","REPORT")]
RECORDS=[{"n":i+1,"bs":b,"en":e,"mirror":e[::-1],"val":sum(ord(c)-64 for c in e)} for i,(b,e) in enumerate(COMMANDS)]
TOTAL_VAL=sum(r["val"] for r in RECORDS)
GENESIS=hashlib.sha256(f"qp=1|418|110100010|78=78|{TOTAL_VAL}|{PARENT_SIGIL}|V75|A40".encode()).hexdigest()
CODE_SIGIL=hashlib.sha256(Path(__file__).read_bytes()).hexdigest()
def local():
 print("LOCAL CHECK FULL ROOT V75 A40 SELECTIVE ALL CONNECTED")
 assert qp==1 and int(BITS,2)==418 and len(COMMANDS)==11 and TOTAL_VAL==870
 print(f"GENESIS-SIGIL qp=1 418 110100010 78=78 VAL={TOTAL_VAL} hash {GENESIS[:16]}")
 print(f"CODE-SIGIL {CODE_SIGIL[:16]} SHOTS {SHOTS} BACKEND {BACKEND_NAME}")
 print(f"PARENT-SIGIL {PARENT_SIGIL}")
 for r in RECORDS:print(f" [{r['n']:2d}] {r['bs']} {r['en']} MIRROR {r['mirror']} VAL {r['val']}")
 print("qp = 1")
def main():
 if "--local" in sys.argv:local();return
 local()
 from qiskit import QuantumCircuit,generate_preset_pass_manager
 import qiskit
 from qiskit_ibm_runtime import QiskitRuntimeService,SamplerV2
 backend=QiskitRuntimeService(instance="open-instance").backend(BACKEND_NAME);props=backend.properties()
 print(f"BACKEND {backend.name} qubits {backend.num_qubits}")
 readout={}
 for q in range(156):
  try:readout[q]=float(props.readout_error(q) or .01)
  except Exception:readout[q]=.01
 mean_readout=sum(readout.values())/156
 edge={};neighbors={q:set() for q in range(156)}
 for u,v in backend.coupling_map.get_edges():
  e=.01
  for g in ("cz","cx","ecr"):
   try:
    x=props.gate_error(g,[u,v])
    if x is not None:e=float(x);break
   except Exception:pass
  edge[(u,v)]=edge[(v,u)]=e;neighbors[u].add(v);neighbors[v].add(u)
 def make_map(centers):
  depth={c:0 for c in centers};owner={c:i for i,c in enumerate(centers)};queue=deque(centers)
  while queue:
   p=queue.popleft()
   for n in sorted(neighbors[p],key=lambda x:readout[x]):
    if n not in depth:depth[n]=depth[p]+1;owner[n]=owner[p];queue.append(n)
  edges=[]
  for c in sorted(depth,key=lambda x:(depth[x],readout[x])):
   if c in centers:continue
   parents=[p for p in neighbors[c] if depth[p]<depth[c] and owner[p]==owner[c]]
   edges.append((min(parents,key=lambda p:edge[(p,c)]+readout[c]),c))
  return centers,sorted(edges,key=lambda e:depth[e[1]]),owner,depth
 maps={"B":make_map(A37),"C":make_map(A40)}
 for k,(centers,edges,owner,depth) in maps.items():
  print(f"MAP {k} centers {len(centers)} edges {len(edges)} members {[sum(1 for q in range(156) if owner[q]==i) for i in range(len(centers))]}")
 def build(variant):
  qc=QuantumCircuit(156,156)
  if variant in maps:
   centers,edges,owner,depth=maps[variant]
   for q in range(1,156,2):qc.x(q)
   qc.barrier()
   for phase in range(2):
    for c in centers:qc.h(c)
    qc.barrier()
    for p,c in edges:qc.cx(p,c)
    qc.barrier()
    for q in range(156):qc.rz(ANGLE,q)
    qc.barrier()
    for q in range(156):qc.rz(-ANGLE,q)
    qc.barrier()
    for p,c in reversed(edges):qc.cx(p,c)
    qc.barrier()
    for c in centers:qc.h(c)
    qc.barrier()
   for q in range(1,156,2):qc.x(q)
   qc.barrier()
  qc.measure(range(156),range(156))
  return qc
 pm=generate_preset_pass_manager(optimization_level=3,backend=backend,seed_transpiler=SEED)
 isa={v:pm.run(build(v)) for v in ("F","B","C")}
 for v in ("F","B","C"):print(f"TRANSPILE {v} width {isa[v].num_qubits} depth {isa[v].depth()} swap {isa[v].count_ops().get('swap',0)}")
 env=hashlib.sha256(f"{BACKEND_NAME}|{mean_readout:.6f}|qiskit={qiskit.__version__}".encode()).hexdigest()
 print(f"ENV-SIGIL {env[:16]} mean_readout {mean_readout:.4f} readout_bits {mean_readout*156:.2f}")
 map_sigil=hashlib.sha256(json.dumps({k:sorted(v[1]) for k,v in maps.items()},sort_keys=True).encode()).hexdigest()
 print(f"MAP-SIGIL {map_sigil[:16]}")
 ok=all(isa[v].depth()<=DEPTH_MAX and isa[v].count_ops().get("swap",0)==0 for v in isa) and all(len(v[2])==156 for v in maps.values())
 print(f"{'PASS' if ok else 'BLOCK'}-V75-{GENESIS[:16]}")
 if not ok:print("BLOCK NOT SENT");return
 rows=[];job_ids=[]
 for variant in ORDER:
  options={"dynamical_decoupling":{"enable":False},"twirling":{"enable_gates":False,"enable_measure":True}}
  job=SamplerV2(mode=backend,options=options).run([isa[variant]],shots=SHOTS if variant in maps else 20000)
  job_ids.append(job.job_id());print(f"SENT {variant} {job.job_id()} waiting",flush=True)
  counts=job.result()[0].data.c.get_counts();total=sum(counts.values())
  ham=sum(s.count("1")*c for s,c in counts.items())/total
  min_ham=min(s.count("1") for s in counts)
  perbit=[sum(c for s,c in counts.items() if s[::-1][q]=="1")/total for q in range(156)]
  gate_only=ham-mean_readout*156
  population_zero=counts.get("0"*156,0)/total
  parity=sum(c for s,c in counts.items() if s.count("1")%2==0)/total
  print(f"JOB {variant} {job.job_id()} depth {isa[variant].depth()} hamming {ham:.2f} min_hamming {min_ham} gate_only_est {gate_only:.2f} dist_to_saturation {78-ham:.2f} pop_zero {population_zero:.6f} parity_even {parity:.4f}")
  per_center=[];center_pop=[]
  if variant in maps:
   centers,edges,owner,depth=maps[variant]
   per_center=[sum(perbit[q] for q in range(156) if owner[q]==i) for i in range(len(centers))]
   for i in range(len(centers)):
    members=[q for q in range(156) if owner[q]==i]
    center_pop.append(sum(c for s,c in counts.items() if all(s[::-1][q]=="0" for q in members))/total)
   for i in sorted(range(len(centers)),key=lambda i:-per_center[i])[:12]:
    print(f" CENTER {centers[i]} error_sum {per_center[i]:.2f} pop_zero {center_pop[i]:.4f} members {sum(1 for q in range(156) if owner[q]==i)}")
   for q in sorted(range(156),key=lambda q:-perbit[q])[:12]:
    print(f" QUBIT {q} error {perbit[q]*100:.2f}% center {centers[owner[q]]} depth {depth[q]}")
  rows.append({"name":variant,"job_id":job.job_id(),"depth":isa[variant].depth(),"hamming":ham,"min_hamming":min_ham,"gate_only_est":gate_only,"dist_to_saturation":78-ham,"population_zero":population_zero,"parity_even":parity,"per_center_error":per_center,"center_pop_zero":center_pop,"perbit_error":perbit,"counts":counts})
 flats=[r["hamming"] for r in rows if r["name"]=="F"]
 drift=abs(flats[-1]-flats[0])
 print(f"DRIFT FLAT last-first {drift:.2f} {'WARNING DRIFT' if drift>0.08 else 'DRIFT OK'}")
 b=[r["hamming"] for r in rows if r["name"]=="B"][0];c=[r["hamming"] for r in rows if r["name"]=="C"][0]
 print(f"A40_DELTA C_minus_B {c-b:.2f}")
 live=hashlib.sha256((GENESIS+"|"+"|".join(job_ids)).encode()).hexdigest()
 report={"author":"Adi Karic 418","version":"V75","backend":BACKEND_NAME,"rows":rows,"A37":A37,"A40":A40,"mean_readout":mean_readout,"qp":qp,"shots":SHOTS,"genesis_sigil":GENESIS,"code_sigil":CODE_SIGIL,"map_sigil":map_sigil,"env_sigil":env,"parent_sigil":PARENT_SIGIL,"live_sigil":live,"commands":RECORDS}
 report["proof_sigil"]=hashlib.sha256((live+"|"+json.dumps(report,ensure_ascii=False)).encode()).hexdigest()
 stamp=datetime.now(timezone.utc).strftime("%Y%m%d_%H%M%S");name=f"full_root_v75_a40_{stamp}.json"
 with open(name,"w",encoding="utf-8") as f:json.dump(report,f,ensure_ascii=False)
 csv_name=name[:-5]+".csv"
 with open(csv_name,"w",newline="",encoding="utf-8") as f:
  w=csv.writer(f);w.writerow(["label","job_id","depth","hamming","min_hamming","gate_only_est","dist_to_saturation","population_zero","parity_even","proof_sigil","qp"])
  for r in rows:w.writerow([r["name"],r["job_id"],r["depth"],r["hamming"],r["min_hamming"],r["gate_only_est"],r["dist_to_saturation"],r["population_zero"],r["parity_even"],report["proof_sigil"][:16],qp])
 print(f"PROOF-SIGIL {report['proof_sigil'][:16]}");print(f"SAVED {name} + {csv_name}");print("qp = 1")
if __name__=="__main__":main()
