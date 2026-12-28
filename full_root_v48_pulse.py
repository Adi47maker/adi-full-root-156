import csv,hashlib,json,sys
from datetime import datetime,timezone
from pathlib import Path
# FULL ROOT V48 PULSE | Adi Karic 418 | qp = 1 | 78 = 78
# FLAT depth1 | PAIR Bell pairs H+CX | FLAT return | no clones, no DEEP, no X pattern
qp=1;SEED=418;BITS="110100010";BACKEND_NAME="ibm_fez";SHOTS=20000;PARENT_SIGIL="b126ce87f42233cd"
ORDER=["F","P","F","P","F"]
COMMANDS=[("STVORI","CREATE"),("PROMATRAJ","OBSERVE"),("ISTRAŽI","EXPLORE"),("PROUČI","STUDY"),("IZMJERI","MEASURE"),("IZRAČUNAJ","CALCULATE"),("PRIMIJETI","NOTICE"),("RAZRADI","DEVELOP"),("ELABORIRAJ","ELABORATE"),("NADOGRADI","UPGRADE"),("IZVJESTI","REPORT")]
RECORDS=[{"n":i+1,"bs":b,"en":e,"mirror":e[::-1],"val":sum(ord(c)-64 for c in e)} for i,(b,e) in enumerate(COMMANDS)]
TOTAL_VAL=sum(r["val"] for r in RECORDS)
GENESIS=hashlib.sha256(f"qp=1|418|110100010|78=78|{TOTAL_VAL}|{PARENT_SIGIL}|V48".encode()).hexdigest()
CODE_SIGIL=hashlib.sha256(Path(__file__).read_bytes()).hexdigest()
def local():
 print("LOCAL CHECK FULL ROOT V48 PULSE FLAT PAIR FLAT NO CLONES")
 assert qp==1 and int(BITS,2)==418 and len(COMMANDS)==11
 print(f"GENESIS-SIGIL qp=1 418 110100010 78=78 VAL={TOTAL_VAL} hash {GENESIS[:16]}")
 print(f"CODE-SIGIL {CODE_SIGIL[:16]} BASIS Z")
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
 edge={}
 for u,v in backend.coupling_map.get_edges():
  e=.01
  for g in ("cz","cx","ecr"):
   try:
    x=props.gate_error(g,[u,v])
    if x is not None:e=float(x);break
   except Exception:pass
  edge[(u,v)]=edge[(v,u)]=e
 # maximum matching, cleanest edges first: augmenting path, each qubit once
 adj={q:[] for q in range(156)}
 for (u,v),e in sorted(edge.items(),key=lambda kv:kv[1]+readout[kv[0][0]]+readout[kv[0][1]]):
  adj[u].append(v)
 match={-1:-1}
 def try_k(u,seen):
  for v in adj[u]:
   if v in seen:continue
   seen.add(v)
   if match.get(v,-1)==-1 or try_k(match[v],seen):
    match[v]=u;match[u]=v;return True
  return False
 for u in sorted(range(156),key=lambda q:readout[q]):
  if match.get(u,-1)==-1:try_k(u,set())
 pairs=sorted((u,match[u]) for u in range(156) if match.get(u,-1)>u)
 used=set()
 for u,v in pairs:used.add(u);used.add(v)
 singles=[q for q in range(156) if q not in used]
 print(f"PAIRS {len(pairs)} singles {singles} covered {2*len(pairs)+len(singles)}")
 groups={"F":[[q] for q in range(156)],"P":[list(p) for p in pairs]+[[q] for q in singles]}
 def build(variant):
  qc=QuantumCircuit(156,156)
  if variant=="P":
   for u,v in pairs:qc.h(u);qc.cx(u,v)
  qc.measure(range(156),range(156))
  return qc
 pm=generate_preset_pass_manager(optimization_level=3,backend=backend,seed_transpiler=SEED)
 isa={v:pm.run(build(v)) for v in ("F","P")}
 for v in ("F","P"):print(f"TRANSPILE {v} depth {isa[v].depth()} swap {isa[v].count_ops().get('swap',0)}")
 env=hashlib.sha256(f"ibm_fez|{sum(readout.values())/156:.6f}|measure_twirling|Z|qiskit={qiskit.__version__}".encode()).hexdigest()
 print(f"ENV-SIGIL {env[:16]} mean_readout {sum(readout.values())/156:.4f} basis Z qiskit {qiskit.__version__}")
 map_sigil=hashlib.sha256(json.dumps({"pairs":pairs,"singles":singles},sort_keys=True).encode()).hexdigest()
 print(f"MAP-SIGIL {map_sigil[:16]} pairs {len(pairs)}")
 ok=isa["P"].depth()<=8 and isa["P"].count_ops().get("swap",0)==0 and 2*len(pairs)+len(singles)==156
 status="PASS" if ok else "BLOCK"
 print(f"{status}-V48-{GENESIS[:16]}")
 if status=="BLOCK":print("BLOCK NOT SENT");return
 rows=[];job_ids=[]
 for variant in ORDER:
  options={"dynamical_decoupling":{"enable":False},"twirling":{"enable_gates":False,"enable_measure":True}}
  job=SamplerV2(mode=backend,options=options).run([isa[variant]],shots=SHOTS);job_ids.append(job.job_id())
  counts=job.result()[0].data.c.get_counts();total=sum(counts.values())
  ham=0;group_ham=[0]*len(groups[variant])
  for s,c in counts.items():
   b=s[::-1]
   for gi,g in enumerate(groups[variant]):
    ones=sum(b[q]=="1" for q in g)
    e=ones if variant=="F" or len(g)==1 else min(ones,len(g)-ones)
    group_ham[gi]+=c*e;ham+=c*e
  mean=ham/total
  print(f"JOB {variant} {job.job_id()} hamming {mean:.2f}")
  if variant=="P":
   worst=sorted(range(len(pairs)),key=lambda i:-group_ham[i])[:10]
   for i in worst:print(f" PAIR {pairs[i]} error {group_ham[i]/total:.3f} perpair {group_ham[i]/total*100:.2f}%")
  rows.append({"name":variant,"job_id":job.job_id(),"depth":isa[variant].depth(),"hamming":mean,"counts":counts,"group_hamming":[x/total for x in group_ham]})
 for v in ("F","P"):
  values=[r["hamming"] for r in rows if r["name"]==v]
  print(f"{v} mean {sum(values)/len(values):.2f} range {max(values)-min(values):.2f}")
 flats=[r["hamming"] for r in rows if r["name"]=="F"]
 print(f"DRIFT FLAT last-first {abs(flats[-1]-flats[0]):.2f}")
 live=hashlib.sha256((GENESIS+"|"+"|".join(job_ids)).encode()).hexdigest()
 report={"author":"Adi Karic 418","version":"V48","basis":"Z","rows":rows,"pairs":pairs,"singles":singles,"qp":qp,"shots":SHOTS,"genesis_sigil":GENESIS,"code_sigil":CODE_SIGIL,"map_sigil":map_sigil,"env_sigil":env,"parent_sigil":PARENT_SIGIL,"live_sigil":live,"commands":RECORDS}
 report["proof_sigil"]=hashlib.sha256((live+"|"+json.dumps(report,ensure_ascii=False)).encode()).hexdigest()
 stamp=datetime.now(timezone.utc).strftime("%Y%m%d_%H%M%S");name=f"full_root_v48_pulse_{stamp}.json"
 with open(name,"w",encoding="utf-8") as f:json.dump(report,f,ensure_ascii=False)
 csv_name=name[:-5]+".csv"
 with open(csv_name,"w",newline="",encoding="utf-8") as f:
  w=csv.writer(f);w.writerow(["label","job_id","depth","hamming","proof_sigil","qp"])
  for r in rows:w.writerow([r["name"],r["job_id"],r["depth"],r["hamming"],report["proof_sigil"][:16],qp])
 print(f"PROOF-SIGIL {report['proof_sigil'][:16]}");print(f"SAVED {name} + {csv_name}");print("qp = 1")
if __name__=="__main__":main()
