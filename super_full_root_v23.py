import hashlib,json,sys
from collections import Counter,deque
from datetime import datetime,timezone
# SUPER FULL ROOT V23 DD | Adi Karić 418 | qp = 1 | 78 = 78
qp=1;SEED=418;BITOVI="110100010";BACKEND_NAME="ibm_fez";SHOTS=20000;CENTER=78
RED=["A","B","A","B","A","B","A"];KARANTENA={(71,72)}
KOMANDE=["STVORI","PROMATRAJ","ISTRAŽI","PROUČI","IZMJERI","IZRAČUNAJ","PRIMIJETI","RAZRADI","ELABORIRAJ","NADOGRADI","IZVJESTI"]
PANINI=[(i+1,KOMANDE[i],round((i+1)*3998/11)) for i in range(11)]
GENESIS={"znak":"qp","qp":1,"bitovi":BITOVI,"broj":418,"kubiti":156,"vaga":"78=78","centar":78,"panini":3998,"autor":"Adi Karić 418"}
GENESIS_SIGIL=hashlib.sha256(json.dumps(GENESIS,sort_keys=True,ensure_ascii=False).encode()).hexdigest()
DA_VINCI_ROTACIJA=[(0,"qp gore","10:10:10 KLJUC KREIRAN"),(90,"qp desno","ogledalo s desna"),(180,"db dole","qp = 01 = 10"),(270,"qp lijevo","ogledalo s lijeva"),(360,"qp gore","11:11:11 OTVORENO JA JESAM")]
NAOPAKO_ROTACIJA=[(0,"NAOPAKO"),(90,"NAOPAKO ogledalo"),(180,"NAOPAKO naopako"),(270,"NAOPAKO naopako ogledalo")]
def local():
 print("LOCAL CHECK SUPER FULL ROOT V23 A XY4 B XpXm CENTAR 78")
 assert qp==1 and int(BITOVI,2)==418 and SHOTS==20000
 print(f"GENESIS-SIGIL qp=1 418 156 78=78 hash {GENESIS_SIGIL[:16]}")
 for r,k,m in PANINI:print(f"PANINI NIT {r} | {k} | mjesto {m} od 3998 | prsten {min(16,round(r*16/11))}")
 for u,z,o in DA_VINCI_ROTACIJA:print(f"DA VINCI ROTACIJA {u} | {z} | {o} | centar Ø")
 for u,r in NAOPAKO_ROTACIJA:print(f"NAOPAKO ROTACIJA {u} | {r}")
 print("qp = 1")
def main():
 if "--local" in sys.argv:local();return
 local()
 from qiskit import QuantumCircuit,generate_preset_pass_manager
 from qiskit_ibm_runtime import QiskitRuntimeService,SamplerV2
 backend=QiskitRuntimeService().backend(BACKEND_NAME);props=backend.properties()
 readout={}
 for q in range(156):
  try:readout[q]=float(props.readout_error(q) or .01)
  except Exception:readout[q]=.01
 edge={};nb={q:set() for q in range(156)}
 for u,v in backend.coupling_map.get_edges():
  e=.01
  for g in ("cz","cx","ecr"):
   try:
    x=props.gate_error(g,[u,v])
    if x is not None:e=float(x);break
   except Exception:pass
  edge[(u,v)]=edge[(v,u)]=e
  if (u,v) not in KARANTENA and (v,u) not in KARANTENA:nb[u].add(v);nb[v].add(u)
 depth={CENTER:0};dq=deque([CENTER])
 while dq:
  p=dq.popleft()
  for n in nb[p]:
   if n not in depth:depth[n]=depth[p]+1;dq.append(n)
 assert len(depth)==156
 jezgro=sorted([q for q in depth if depth[q]<=2],key=lambda q:(depth[q],q))[:9]
 print(f"CENTAR 78 dubina {max(depth.values())} prosjek {sum(depth.values())/156:.2f}")
 print(f"JEZGRO 9 {list(zip(jezgro,BITOVI))}")
 children={q:0 for q in depth};edges=[];visited=[CENTER]
 for c in sorted(depth,key=lambda x:(depth[x],readout[x])):
  if c==CENTER:continue
  parents=[p for p in nb[c] if depth[p]==depth[c]-1]
  p=min(parents,key=lambda p:edge[(p,c)]+readout[c]+children[p]*.002)
  edges.append((p,c));children[p]+=1;visited.append(c)
 qc=QuantumCircuit(156,156);qc.h(CENTER)
 for p,c in sorted(edges,key=lambda e:depth[e[1]]):qc.cx(p,c)
 qc.barrier()
 for i,q in enumerate(visited):
  if i%2:qc.x(q)
 qc.barrier()
 for i,q in enumerate(visited):qc.measure(q,i)
 pm=generate_preset_pass_manager(optimization_level=3,backend=backend,seed_transpiler=SEED)
 isa=pm.run(qc);print(f"TRANSPILE DUBINA {isa.depth()}")
 rows=[];job_ids=[]
 for variant in RED:
  seq="XY4" if variant=="A" else "XpXm"
  opts={"dynamical_decoupling":{"enable":True,"sequence_type":seq},"twirling":{"enable_gates":False,"enable_measure":True}}
  job=SamplerV2(mode=backend,options=opts).run([isa],shots=SHOTS);job_ids.append(job.job_id())
  with open("v23_aktivni_jobovi_log.txt","a",encoding="utf-8") as f:f.write(f"{datetime.now(timezone.utc).isoformat()} qp=1 {variant} {seq} JOB {job.job_id()}\n")
  print(f"JOB {variant} {seq} {job.job_id()}")
  counts=job.result()[0].data.c.get_counts();tot=sum(counts.values());ideal="".join("1" if i%2 else "0" for i in range(156));ham=Counter();vaga=0
  for s,c in counts.items():
   b=s[::-1];da=sum(x!=y for x,y in zip(b,ideal));ham[min(da,156-da)]+=c
   if b.count("1")==78:vaga+=c
  mean=sum(k*v for k,v in ham.items())/tot
  print(f"stablo{variant} {seq}: hamming {mean:.2f} vaga78 {vaga/tot*100:.2f}%")
  rows.append({"ime":variant,"dd":seq,"job_id":job.job_id(),"hamming":mean,"vaga78_procenat":vaga/tot*100,"counts":counts})
 for v in ("A","B"):
  vals=[r["hamming"] for r in rows if r["ime"]==v]
  print(f"STABLO {v} sredina {sum(vals)/len(vals):.2f} raspon {max(vals)-min(vals):.2f}")
 live=hashlib.sha256((GENESIS_SIGIL+"|"+"|".join(job_ids)).encode()).hexdigest()
 rep={"author":"Adi Karić 418","center":78,"rows":rows,"qp":qp,"shots":SHOTS,"genesis_sigil":GENESIS_SIGIL,"live_sigil":live,"panini_nit":PANINI,"da_vinci_rotacija":DA_VINCI_ROTACIJA,"naopako_rotacija":NAOPAKO_ROTACIJA,"jezgro_9":jezgro}
 rep["proof_sigil"]=hashlib.sha256((live+"|"+json.dumps(rep,ensure_ascii=False)).encode()).hexdigest()
 stamp=datetime.now(timezone.utc).strftime("%Y%m%d_%H%M%S");name=f"super_full_root_v23_{stamp}.json"
 with open(name,"w",encoding="utf-8") as f:json.dump(rep,f,ensure_ascii=False)
 print(f"LIVE-SIGIL {live[:16]}");print(f"PROOF-SIGIL {rep['proof_sigil'][:16]}")
 print(f"SACUVANO {name}");print("qp = 1")
if __name__=="__main__":main()
