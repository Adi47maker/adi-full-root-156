import csv,hashlib,json,sys
from datetime import datetime,timezone
from pathlib import Path
# FULL ROOT V55 CLEAN PAIRS | Adi Karic 418 | qp = 1 | 78 = 78
# V53 pairs minus worst pairs | Z vs X | no clones
qp=1;SEED=418;BITS="110100010";BACKEND_NAME="ibm_fez";SHOTS=20000;PARENT_SIGIL="aeef3f73ccd636d9"
ORDER=["Z","X","Z","X"]
WORST_PAIRS={(100,101),(59,75),(110,111),(94,95),(8,9),(26,27)}
COMMANDS=[("STVORI","CREATE"),("PROMATRAJ","OBSERVE"),("ISTRAŽI","EXPLORE"),("PROUČI","STUDY"),("IZMJERI","MEASURE"),("IZRAČUNAJ","CALCULATE"),("PRIMIJETI","NOTICE"),("RAZRADI","DEVELOP"),("ELABORIRAJ","ELABORATE"),("NADOGRADI","UPGRADE"),("IZVJESTI","REPORT")]
RECORDS=[{"n":i+1,"bs":b,"en":e,"mirror":e[::-1],"val":sum(ord(c)-64 for c in e)} for i,(b,e) in enumerate(COMMANDS)]
TOTAL_VAL=sum(r["val"] for r in RECORDS)
GENESIS=hashlib.sha256(f"qp=1|418|110100010|78=78|{TOTAL_VAL}|{PARENT_SIGIL}|V55|{sorted(WORST_PAIRS)}".encode()).hexdigest()
CODE_SIGIL=hashlib.sha256(Path(__file__).read_bytes()).hexdigest()
def local():
 print("LOCAL CHECK FULL ROOT V55 WORST PAIRS REMOVED Z VS X")
 assert qp==1 and int(BITS,2)==418 and len(COMMANDS)==11 and TOTAL_VAL==870
 print(f"GENESIS-SIGIL qp=1 418 110100010 78=78 VAL={TOTAL_VAL} hash {GENESIS[:16]}")
 print(f"CODE-SIGIL {CODE_SIGIL[:16]}")
 print(f"PARENT-SIGIL {PARENT_SIGIL}")
 print(f"WORST_PAIRS removed {sorted(WORST_PAIRS)} count {len(WORST_PAIRS)}")
 for r in RECORDS:print(f" [{r['n']:2d}] {r['bs']} {r['en']} MIRROR {r['mirror']} VAL {r['val']}")
 print("qp = 1")
def main():
 if "--local" in sys.argv:local();return
 local()
 from qiskit import QuantumCircuit,generate_preset_pass_manager
 import qiskit
 from qiskit_ibm_runtime import QiskitRuntimeService,SamplerV2
 files=sorted([p for p in Path(".").glob("full_root_v53_xbasis_*.json") if "backup" not in p.name])
 assert files,"V53 JSON NOT FOUND"
 data=json.loads(files[-1].read_text(encoding="utf-8"))
 all_pairs=[tuple(p) for p in data["pairs"]]
 pairs=[p for p in all_pairs if p not in WORST_PAIRS and (p[1],p[0]) not in WORST_PAIRS]
 used=set()
 for u,v in pairs:used.add(u);used.add(v)
 singles=[q for q in range(156) if q not in used]
 print(f"PAIRS FROM {files[-1].name} proof {data['proof_sigil'][:16]}")
 print(f"PAIRS {len(pairs)} removed {len(all_pairs)-len(pairs)} singles {singles} covered {2*len(pairs)+len(singles)}")
 assert len(pairs)==50 and 2*len(pairs)+len(singles)==156
 backend=QiskitRuntimeService().backend(BACKEND_NAME);props=backend.properties()
 readout={}
 for q in range(156):
  try:readout[q]=float(props.readout_error(q) or .01)
  except Exception:readout[q]=.01
 def build(basis):
  qc=QuantumCircuit(156,156)
  for u,v in pairs:qc.h(u);qc.cx(u,v)
  if basis=="X":
   for u,v in pairs:qc.h(u);qc.h(v)
  qc.measure(range(156),range(156))
  return qc
 pm=generate_preset_pass_manager(optimization_level=3,backend=backend,seed_transpiler=SEED)
 isa={v:pm.run(build(v)) for v in ("Z","X")}
 for v in ("Z","X"):print(f"TRANSPILE {v} depth {isa[v].depth()} swap {isa[v].count_ops().get('swap',0)}")
 env=hashlib.sha256(f"ibm_fez|{sum(readout.values())/156:.6f}|measure_twirling|qiskit={qiskit.__version__}".encode()).hexdigest()
 print(f"ENV-SIGIL {env[:16]} mean_readout {sum(readout.values())/156:.4f} qiskit {qiskit.__version__}")
 map_sigil=hashlib.sha256(json.dumps({"pairs":pairs,"singles":singles,"worst_pairs":sorted(WORST_PAIRS)},sort_keys=True).encode()).hexdigest()
 print(f"MAP-SIGIL {map_sigil[:16]} pairs {len(pairs)}")
 ok=all(isa[v].depth()<=9 and isa[v].count_ops().get("swap",0)==0 for v in isa)
 print(f"{'PASS' if ok else 'BLOCK'}-V55-{GENESIS[:16]}")
 if not ok:print("BLOCK NOT SENT");return
 rows=[];job_ids=[]
 for basis in ORDER:
  options={"dynamical_decoupling":{"enable":False},"twirling":{"enable_gates":False,"enable_measure":True}}
  job=SamplerV2(mode=backend,options=options).run([isa[basis]],shots=SHOTS);job_ids.append(job.job_id())
  counts=job.result()[0].data.c.get_counts();total=sum(counts.values())
  pair_err=[0]*len(pairs)
  for s,c in counts.items():
   b=s[::-1]
   for i,(u,v) in enumerate(pairs):
    if b[u]!=b[v]:pair_err[i]+=c
  mean=sum(pair_err)/total
  print(f"JOB {basis} {job.job_id()} pair_error_sum {mean:.2f} perpair {mean/len(pairs)*100:.2f}%")
  for i in sorted(range(len(pairs)),key=lambda i:-pair_err[i])[:10]:
   print(f" PAIR {pairs[i]} error {pair_err[i]/total:.3f} perpair {pair_err[i]/total*100:.2f}%")
  rows.append({"name":basis,"job_id":job.job_id(),"depth":isa[basis].depth(),"pair_error_sum":mean,"counts":counts,"pair_error":[x/total for x in pair_err]})
 for v in ("Z","X"):
  values=[r["pair_error_sum"] for r in rows if r["name"]==v]
  print(f"{v} mean {sum(values)/len(values):.2f} range {max(values)-min(values):.2f}")
 z=[r["pair_error"] for r in rows if r["name"]=="Z"];x=[r["pair_error"] for r in rows if r["name"]=="X"]
 diff=[(sum(x[j][i] for j in range(2))/2-sum(z[j][i] for j in range(2))/2,i) for i in range(len(pairs))]
 for d,i in sorted(diff,reverse=True)[:10]:print(f" X-Z PAIR {pairs[i]} diff {d*100:.2f}%")
 live=hashlib.sha256((GENESIS+"|"+"|".join(job_ids)).encode()).hexdigest()
 report={"author":"Adi Karic 418","version":"V55","rows":rows,"pairs":pairs,"singles":singles,"worst_pairs":sorted(WORST_PAIRS),"qp":qp,"shots":SHOTS,"genesis_sigil":GENESIS,"code_sigil":CODE_SIGIL,"map_sigil":map_sigil,"env_sigil":env,"parent_sigil":PARENT_SIGIL,"live_sigil":live,"commands":RECORDS}
 report["proof_sigil"]=hashlib.sha256((live+"|"+json.dumps(report,ensure_ascii=False)).encode()).hexdigest()
 stamp=datetime.now(timezone.utc).strftime("%Y%m%d_%H%M%S");name=f"full_root_v55_clean_{stamp}.json"
 with open(name,"w",encoding="utf-8") as f:json.dump(report,f,ensure_ascii=False)
 csv_name=name[:-5]+".csv"
 with open(csv_name,"w",newline="",encoding="utf-8") as f:
  w=csv.writer(f);w.writerow(["basis","job_id","depth","pair_error_sum","proof_sigil","qp"])
  for r in rows:w.writerow([r["name"],r["job_id"],r["depth"],r["pair_error_sum"],report["proof_sigil"][:16],qp])
 print(f"PROOF-SIGIL {report['proof_sigil'][:16]}");print(f"SAVED {name} + {csv_name}");print("qp = 1")
if __name__=="__main__":main()
