import csv,hashlib,json,math,os,sys
from collections import deque
from datetime import datetime,timezone
from pathlib import Path
# FULL ROOT V196 TERET PULS 156 KUBITA ZAKOPCANA A37 vs A38 CENTAR 23 | Adi Karić 418 | qp = 1 | 78 = 78
qp=1;SEED=418;BITS="110100010";BACKEND_NAME="ibm_kingston";SHOTS=100000;PARENT_SIGIL="0d8ba266f07c9b21"
ORDER=["F","B","C","F"];N_QUBITS=156
A37=[50,6,132,24,144,110,80,20,60,100,120,140,30,70,90,115,135,150,108,130,109,131,146,118,111,116,129,112,113,121,8,32,52,82,26,72,92]
CENTERS={"B":A37,"C":A37+[23]}
NO_H={146,112,113,121,150,90,130,82,24,6,60,50,30,108,20,131,129,70,80,100,120,140,110,132}
DEPTH_MAX=215;ANGLE=math.pi/2
COMMANDS=[("STVORI","CREATE"),("PROMATRAJ","OBSERVE"),("ISTRAŽI","EXPLORE"),("PROUČI","STUDY"),("IZMJERI","MEASURE"),("IZRAČUNAJ","CALCULATE"),("PRIMIJETI","NOTICE"),("RAZRADI","DEVELOP"),("ELABORIRAJ","ELABORATE"),("NADOGRADI","UPGRADE"),("IZVJESTI","REPORT")]
RECORDS=[{"n":i+1,"bs":b,"en":e,"mirror":e[::-1],"val":sum(ord(c)-64 for c in e)} for i,(b,e) in enumerate(COMMANDS)]
TOTAL_VAL=sum(r["val"] for r in RECORDS)
GENESIS=hashlib.sha256(f"qp=1|418|110100010|78=78|{TOTAL_VAL}|{PARENT_SIGIL}|V196|156|A38-23|NOH24".encode()).hexdigest()
CODE_SIGIL=hashlib.sha256(Path(__file__).read_bytes()).hexdigest()
def provjeri_segmente():
 assert qp==1 and SEED==418 and int(BITS,2)==418 and len(BITS)==9 and N_QUBITS==156
 assert [b for b,e in COMMANDS]==["STVORI","PROMATRAJ","ISTRAŽI","PROUČI","IZMJERI","IZRAČUNAJ","PRIMIJETI","RAZRADI","ELABORIRAJ","NADOGRADI","IZVJESTI"]
 assert [e for b,e in COMMANDS]==["CREATE","OBSERVE","EXPLORE","STUDY","MEASURE","CALCULATE","NOTICE","DEVELOP","ELABORATE","UPGRADE","REPORT"]
 assert len(COMMANDS)==11 and TOTAL_VAL==870
 for i,(bs,en) in enumerate(COMMANDS):
  r=RECORDS[i];assert r["n"]==i+1 and r["mirror"]==en[::-1] and r["val"]==sum(ord(c)-64 for c in en)
 assert len(A37)==37 and len(set(A37))==37 and 23 not in A37
 assert len(CENTERS["C"])==38 and len(set(CENTERS["C"]))==38
 assert len(NO_H)==24 and NO_H<=set(A37) and 23 not in NO_H
 assert sum(1 for q in range(N_QUBITS) if q%2==0)==78
 assert sum(1 for q in range(N_QUBITS) if q%2==1)==78
 assert SHOTS==100000 and BACKEND_NAME=="ibm_kingston" and ORDER==["F","B","C","F"]
def local():
 provjeri_segmente()
 print("LOCAL CHECK FULL ROOT V196 TERET PULS 156 KUBITA A37 vs A38 CENTAR 23 NO-H 24")
 print(f"GENESIS-SIGIL qp=1 418 110100010 78=78 VAL={TOTAL_VAL} hash {GENESIS[:16]}")
 print(f"CODE-SIGIL {CODE_SIGIL[:16]} SHOTS {SHOTS} BACKEND {BACKEND_NAME}")
 print(f"PARENT-SIGIL {PARENT_SIGIL} NO_H {sorted(NO_H)} H_C {sorted(set(CENTERS['C'])-NO_H)}")
 print("SEGMENTI OK korijen komande centri bez_h vaga shots backend")
 for r in RECORDS:print(f" [{r['n']:2d}] {r['bs']} {r['en']} MIRROR {r['mirror']} VAL {r['val']} OK")
 print("qp = 1")
def main():
 if "--local" in sys.argv:local();return
 local()
 from qiskit import QuantumCircuit,generate_preset_pass_manager
 import qiskit
 from qiskit_ibm_runtime import QiskitRuntimeService,SamplerV2
 backend=QiskitRuntimeService(instance="open-instance").backend(BACKEND_NAME);props=backend.properties()
 assert backend.num_qubits>=N_QUBITS
 print(f"BACKEND {backend.name} qubits {backend.num_qubits}")
 readout={}
 for q in range(N_QUBITS):
  try:readout[q]=float(props.readout_error(q) or .01)
  except Exception:readout[q]=.01
 mean_readout=sum(readout.values())/N_QUBITS
 edge={};neighbors={q:set() for q in range(N_QUBITS)}
 for u,v in backend.coupling_map.get_edges():
  if u>=N_QUBITS or v>=N_QUBITS:continue
  e=.01
  for g in ("cz","cx","ecr"):
   try:
    x=props.gate_error(g,[u,v])
    if x is not None:e=float(x);break
   except Exception:pass
  edge[(u,v)]=edge[(v,u)]=e;neighbors[u].add(v);neighbors[v].add(u)
 assert all(len(neighbors[q])>0 for q in range(N_QUBITS))
 def make_map(centers):
  depth={c:0 for c in centers};owner={c:i for i,c in enumerate(centers)};queue=deque(centers)
  while queue:
   p=queue.popleft()
   for n in sorted(neighbors[p],key=lambda x:readout[x]):
    if n not in depth:depth[n]=depth[p]+1;owner[n]=owner[p];queue.append(n)
  assert len(depth)==N_QUBITS and len(owner)==N_QUBITS
  edges=[]
  for c in sorted(depth,key=lambda x:(depth[x],readout[x])):
   if c in centers:continue
   parents=[p for p in neighbors[c] if depth[p]<depth[c] and owner[p]==owner[c]]
   assert parents,f"kubitu {c} fali roditelj"
   edges.append((min(parents,key=lambda p:edge[(p,c)]+readout[c]),c))
  edges=sorted(edges,key=lambda e:depth[e[1]])
  assert len(edges)==N_QUBITS-len(centers)
  members=[sum(1 for q in range(N_QUBITS) if owner[q]==i) for i in range(len(centers))]
  assert sum(members)==N_QUBITS
  return depth,owner,edges,members
 maps={v:make_map(CENTERS[v]) for v in ("B","C")}
 for v in ("B","C"):
  depth,owner,edges,members=maps[v]
  print(f"MAP {v} centers {len(CENTERS[v])} edges {len(edges)} members {members} max_depth {max(depth.values())} svi_povezani {len(owner)}/156")
 def build(variant):
  qc=QuantumCircuit(N_QUBITS,N_QUBITS)
  if variant in ("B","C"):
   centers=CENTERS[variant];edges=maps[variant][2]
   for q in range(1,N_QUBITS,2):qc.x(q)
   qc.barrier()
   for c in centers:
    if c not in NO_H:qc.h(c)
   qc.barrier()
   for p,c in edges:qc.cx(p,c)
   qc.barrier()
   for q in range(N_QUBITS):qc.rz(ANGLE,q)
   qc.barrier()
   for q in range(N_QUBITS):qc.rz(-ANGLE,q)
   qc.barrier()
   for p,c in reversed(edges):qc.cx(p,c)
   qc.barrier()
   for c in centers:
    if c not in NO_H:qc.h(c)
   qc.barrier()
   for q in range(1,N_QUBITS,2):qc.x(q)
   qc.barrier()
  qc.measure(range(N_QUBITS),range(N_QUBITS))
  return qc
 pm=generate_preset_pass_manager(optimization_level=3,backend=backend,seed_transpiler=SEED)
 isa={v:pm.run(build(v)) for v in ("F","B","C")}
 for v in ("F","B","C"):print(f"TRANSPILE {v} width {isa[v].num_qubits} depth {isa[v].depth()} swap {isa[v].count_ops().get('swap',0)}")
 env=hashlib.sha256(f"{BACKEND_NAME}|{mean_readout:.6f}|qiskit={qiskit.__version__}".encode()).hexdigest()
 print(f"ENV-SIGIL {env[:16]} mean_readout {mean_readout:.4f} readout_bits {mean_readout*N_QUBITS:.2f}")
 map_sigil=hashlib.sha256(json.dumps({"B":sorted(maps["B"][2]),"C":sorted(maps["C"][2]),"no_h":sorted(NO_H)},sort_keys=True).encode()).hexdigest()
 print(f"MAP-SIGIL {map_sigil[:16]}")
 ok=all(isa[v].depth()<=DEPTH_MAX and isa[v].count_ops().get("swap",0)==0 for v in isa)
 print(f"{'PASS' if ok else 'BLOCK'}-V85-{GENESIS[:16]}")
 if not ok:print("BLOCK NOT SENT");return
 rows=[];job_ids=[]
 for variant in ORDER:
  options={"dynamical_decoupling":{"enable":False},"twirling":{"enable_gates":False,"enable_measure":True}}
  job=SamplerV2(mode=backend,options=options).run([isa[variant]],shots=SHOTS)
  job_ids.append(job.job_id());print(f"SENT {variant} {job.job_id()} waiting",flush=True)
  counts=job.result()[0].data.c.get_counts();total=sum(counts.values())
  assert total==SHOTS and all(len(s)==N_QUBITS for s in counts)
  ham=sum(s.count("1")*c for s,c in counts.items())/total
  min_ham=min(s.count("1") for s in counts)
  perbit=[sum(c for s,c in counts.items() if s[::-1][q]=="1")/total for q in range(N_QUBITS)]
  gate_only=ham-mean_readout*N_QUBITS
  population_zero=counts.get("0"*N_QUBITS,0)/total
  parity=sum(c for s,c in counts.items() if s.count("1")%2==0)/total
  print(f"JOB {variant} {job.job_id()} depth {isa[variant].depth()} hamming {ham:.2f} min_hamming {min_ham} gate_only_est {gate_only:.2f} dist_to_saturation {78-ham:.2f} pop_zero {population_zero:.6f} parity_even {parity:.4f}")
  per_center=[];center_pop=[]
  if variant in ("B","C"):
   depth,owner,edges,members=maps[variant];centers=CENTERS[variant]
   per_center=[sum(perbit[q] for q in range(N_QUBITS) if owner[q]==i) for i in range(len(centers))]
   for i in range(len(centers)):
    mem=[q for q in range(N_QUBITS) if owner[q]==i]
    center_pop.append(sum(c for s,c in counts.items() if all(s[::-1][q]=="0" for q in mem))/total)
   for i in sorted(range(len(centers)),key=lambda i:-per_center[i])[:12]:
    print(f" CENTER {centers[i]} error_sum {per_center[i]:.2f} pop_zero {center_pop[i]:.4f} members {members[i]}")
   for q in sorted(range(N_QUBITS),key=lambda q:-perbit[q])[:12]:
    print(f" QUBIT {q} error {perbit[q]*100:.2f}% center {centers[owner[q]]} depth {depth[q]}")
  counts_sigil=hashlib.sha256(json.dumps(counts,sort_keys=True).encode()).hexdigest()
  rows.append({"name":variant,"job_id":job.job_id(),"depth":isa[variant].depth(),"hamming":ham,"min_hamming":min_ham,"gate_only_est":gate_only,"dist_to_saturation":78-ham,"population_zero":population_zero,"parity_even":parity,"per_center_error":per_center,"center_pop_zero":center_pop,"perbit_error":perbit,"counts_sigil":counts_sigil,"counts":counts})
 flats=[r["hamming"] for r in rows if r["name"]=="F"];drift=abs(flats[-1]-flats[0])
 print(f"DRIFT FLAT last-first {drift:.2f} {'WARNING DRIFT' if drift>0.08 else 'DRIFT OK'}")
 b=[r["hamming"] for r in rows if r["name"]=="B"][0];c=[r["hamming"] for r in rows if r["name"]=="C"][0]
 print(f"A38_DELTA C_minus_B {c-b:.2f}")
 live=hashlib.sha256((GENESIS+"|"+"|".join(job_ids)).encode()).hexdigest()
 report={"author":"Adi Karić 418","version":"V196","n_qubits":N_QUBITS,"backend":BACKEND_NAME,"rows":rows,"centers_B":CENTERS["B"],"centers_C":CENTERS["C"],"no_h":sorted(NO_H),"mean_readout":mean_readout,"qp":qp,"shots":SHOTS,"genesis_sigil":GENESIS,"code_sigil":CODE_SIGIL,"map_sigil":map_sigil,"env_sigil":env,"parent_sigil":PARENT_SIGIL,"live_sigil":live,"commands":RECORDS}
 report["veza"]={
 "coupling":{str(q):sorted(neighbors[q]) for q in range(N_QUBITS)},
 "readout":{str(q):readout[q] for q in range(N_QUBITS)},
 "edge_error":{f"{a}-{b}":edge[(a,b)] for (a,b) in sorted(edge)},
 "maps":{v:{"depth":maps[v][0],
            "owner":{str(q):maps[v][1][q] for q in range(N_QUBITS)},
            "owner_center":{str(q):CENTERS[v][maps[v][1][q]] for q in range(N_QUBITS)},
            "edges":maps[v][2],
            "members":maps[v][3],
            "centers":CENTERS[v]} for v in ("B","C")},
 "puls":{"0101_snaga_iz_v85":74.2412,"1010_snaga_iz_v85":74.6592,
         "razlika":0.4180,"vaga":"78|0|78","qp":1}}
 proof_rows=[{k:v for k,v in r.items() if k!="counts"} for r in rows]
 report["proof_sigil"]=hashlib.sha256((live+"|"+json.dumps(proof_rows,ensure_ascii=False,sort_keys=True)).encode()).hexdigest()
 stamp=datetime.now(timezone.utc).strftime("%Y%m%d_%H%M%S");name=f"adi_v196_{stamp}.json";tmp=name+".tmp"
 with open(tmp,"w",encoding="utf-8") as f:json.dump(report,f,ensure_ascii=False)
 os.replace(tmp,name)
 csv_name=name[:-5]+".csv";tmp=csv_name+".tmp"
 with open(tmp,"w",newline="",encoding="utf-8") as f:
  w=csv.writer(f);w.writerow(["label","job_id","depth","hamming","min_hamming","gate_only_est","dist_to_saturation","population_zero","parity_even","proof_sigil","qp"])
  for r in rows:w.writerow([r["name"],r["job_id"],r["depth"],r["hamming"],r["min_hamming"],r["gate_only_est"],r["dist_to_saturation"],r["population_zero"],r["parity_even"],report["proof_sigil"][:16],qp])
 os.replace(tmp,csv_name)
 print(f"PROOF-SIGIL {report['proof_sigil'][:16]}");print(f"SAVED {name} + {csv_name}");print("qp = 1")
if __name__=="__main__":main()
