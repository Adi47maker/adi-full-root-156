import csv,hashlib,json,math,sys
from collections import deque
from datetime import datetime,timezone
from pathlib import Path
# FULL ROOT V57 MAX WIDTH DEPTH ROTATION | Adi Karic 418 | qp = 1 | 78 = 78
# Width 156, depth target 156, rotation forward/back, search zero
qp=1;SEED=418;BITS="110100010";BACKEND_NAME="ibm_fez";SHOTS=100000;PARENT_SIGIL="2813f7841844198f"
ORDER=["F","D","D","F"];A6=[50,6,132,24,144,110];DEPTH_MAX=185;ANGLE=math.pi/2
COMMANDS=[("STVORI","CREATE"),("PROMATRAJ","OBSERVE"),("ISTRAŽI","EXPLORE"),("PROUČI","STUDY"),("IZMJERI","MEASURE"),("IZRAČUNAJ","CALCULATE"),("PRIMIJETI","NOTICE"),("RAZRADI","DEVELOP"),("ELABORIRAJ","ELABORATE"),("NADOGRADI","UPGRADE"),("IZVJESTI","REPORT")]
RECORDS=[{"n":i+1,"bs":b,"en":e,"mirror":e[::-1],"val":sum(ord(c)-64 for c in e)} for i,(b,e) in enumerate(COMMANDS)]
TOTAL_VAL=sum(r["val"] for r in RECORDS)
GENESIS=hashlib.sha256(f"qp=1|418|110100010|78=78|{TOTAL_VAL}|{PARENT_SIGIL}|V57|{ANGLE}".encode()).hexdigest()
CODE_SIGIL=hashlib.sha256(Path(__file__).read_bytes()).hexdigest()
def local():
 print("LOCAL CHECK FULL ROOT V57 MAX WIDTH156 DEPTH156 ROTATION ZERO")
 assert qp==1 and int(BITS,2)==418 and len(COMMANDS)==11 and TOTAL_VAL==870
 print(f"GENESIS-SIGIL qp=1 418 110100010 78=78 VAL={TOTAL_VAL} hash {GENESIS[:16]}")
 print(f"CODE-SIGIL {CODE_SIGIL[:16]} BASIS Z SHOTS {SHOTS} ANGLE {ANGLE:.4f}")
 print(f"PARENT-SIGIL {PARENT_SIGIL}")
 for r in RECORDS:print(f" [{r['n']:2d}] {r['bs']} {r['en']} MIRROR {r['mirror']} VAL {r['val']}")
 print("qp = 1")
def main():
 if "--local" in sys.argv:local();return
 local()
 from qiskit import QuantumCircuit,generate_preset_pass_manager
 import qiskit
 from qiskit_ibm_runtime import QiskitRuntimeService,SamplerV2
 service=QiskitRuntimeService(instance="open-instance")
 backend=service.backend(BACKEND_NAME);props=backend.properties()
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
  edge[(u,v)]=edge[(v,u)]=e;neighbors[u].add(v);neighbors[v].add(u)
 depth={c:0 for c in A6};owner={c:i for i,c in enumerate(A6)};queue=deque(A6)
 while queue:
  p=queue.popleft()
  for n in sorted(neighbors[p],key=lambda x:readout[x]):
   if n not in depth:depth[n]=depth[p]+1;owner[n]=owner[p];queue.append(n)
 edges=[]
 for c in sorted(depth,key=lambda x:(depth[x],readout[x])):
  if c in A6:continue
  parents=[p for p in neighbors[c] if depth[p]<depth[c] and owner[p]==owner[c]]
  edges.append((min(parents,key=lambda p:edge[(p,c)]+readout[c]),c))
 edges=sorted(edges,key=lambda e:depth[e[1]])
 print(f"WIDTH 156 A6 centers {A6} edges {len(edges)} members {[sum(1 for q in range(156) if owner[q]==i) for i in range(6)]}")
 def build(variant):
  qc=QuantumCircuit(156,156)
  if variant=="D":
   for phase in range(2):
    for c in A6:qc.h(c)
    qc.barrier()
    for p,c in edges:qc.cx(p,c)
    qc.barrier()
    for q in range(156):qc.rz(ANGLE,q)
    qc.barrier()
    for q in range(156):qc.rz(-ANGLE,q)
    qc.barrier()
    for p,c in reversed(edges):qc.cx(p,c)
    qc.barrier()
    for c in A6:qc.h(c)
    qc.barrier()
  qc.measure(range(156),range(156))
  return qc
 pm=generate_preset_pass_manager(optimization_level=3,backend=backend,seed_transpiler=SEED)
 isa={v:pm.run(build(v)) for v in ("F","D")}
 for v in ("F","D"):print(f"TRANSPILE {v} width {isa[v].num_qubits} depth {isa[v].depth()} swap {isa[v].count_ops().get('swap',0)}")
 print(f"EXPECTED linear H {4.49+0.467*(isa['D'].depth()-2):.2f} saturation 78 zero target 0")
 env=hashlib.sha256(f"ibm_fez|{sum(readout.values())/156:.6f}|measure_twirling|Z|qiskit={qiskit.__version__}".encode()).hexdigest()
 print(f"ENV-SIGIL {env[:16]} mean_readout {sum(readout.values())/156:.4f} qiskit {qiskit.__version__}")
 map_sigil=hashlib.sha256(json.dumps({"A6":A6,"edges":sorted(edges),"angle":ANGLE},sort_keys=True).encode()).hexdigest()
 print(f"MAP-SIGIL {map_sigil[:16]}")
 ok=isa["D"].depth()<=DEPTH_MAX and isa["D"].count_ops().get("swap",0)==0 and len(edges)==150 and isa["D"].num_qubits==156
 print(f"{'PASS' if ok else 'BLOCK'}-V57-{GENESIS[:16]} depth {isa['D'].depth()}")
 if not ok:print("BLOCK NOT SENT");return
 rows=[];job_ids=[]
 for variant in ORDER:
  options={"dynamical_decoupling":{"enable":False},"twirling":{"enable_gates":False,"enable_measure":True}}
  job=SamplerV2(mode=backend,options=options).run([isa[variant]],shots=SHOTS if variant=="D" else 20000)
  job_ids.append(job.job_id());print(f"SENT {variant} {job.job_id()} waiting",flush=True)
  counts=job.result()[0].data.c.get_counts();total=sum(counts.values())
  ham=sum(s.count("1")*c for s,c in counts.items())/total
  perbit=[sum(c for s,c in counts.items() if s[::-1][q]=="1")/total for q in range(156)]
  print(f"JOB {variant} {job.job_id()} depth {isa[variant].depth()} hamming {ham:.2f} dist_to_zero {ham:.2f} dist_to_saturation {78-ham:.2f}")
  if variant=="D":
   for q in sorted(range(156),key=lambda q:-perbit[q])[:20]:
    print(f" QUBIT {q} error {perbit[q]*100:.2f}% owner {owner[q]} center {A6[owner[q]]} depth {depth[q]}")
  rows.append({"name":variant,"job_id":job.job_id(),"depth":isa[variant].depth(),"hamming":ham,"dist_to_saturation":78-ham,"perbit_error":perbit,"counts":counts})
 flats=[r["hamming"] for r in rows if r["name"]=="F"]
 print(f"DRIFT FLAT last-first {abs(flats[-1]-flats[0]):.2f}")
 live=hashlib.sha256((GENESIS+"|"+"|".join(job_ids)).encode()).hexdigest()
 report={"author":"Adi Karic 418","version":"V57","rows":rows,"A6":A6,"edges":edges,"angle":ANGLE,"qp":qp,"shots":SHOTS,"genesis_sigil":GENESIS,"code_sigil":CODE_SIGIL,"map_sigil":map_sigil,"env_sigil":env,"parent_sigil":PARENT_SIGIL,"live_sigil":live,"commands":RECORDS}
 report["proof_sigil"]=hashlib.sha256((live+"|"+json.dumps(report,ensure_ascii=False)).encode()).hexdigest()
 stamp=datetime.now(timezone.utc).strftime("%Y%m%d_%H%M%S");name=f"full_root_v57_max_{stamp}.json"
 with open(name,"w",encoding="utf-8") as f:json.dump(report,f,ensure_ascii=False)
 csv_name=name[:-5]+".csv"
 with open(csv_name,"w",newline="",encoding="utf-8") as f:
  w=csv.writer(f);w.writerow(["label","job_id","depth","hamming","dist_to_saturation","proof_sigil","qp"])
  for r in rows:w.writerow([r["name"],r["job_id"],r["depth"],r["hamming"],r["dist_to_saturation"],report["proof_sigil"][:16],qp])
 print(f"PROOF-SIGIL {report['proof_sigil'][:16]}");print(f"SAVED {name} + {csv_name}");print("qp = 1")
if __name__=="__main__":main()
