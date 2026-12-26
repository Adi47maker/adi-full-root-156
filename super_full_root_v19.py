import hashlib,json,sys
from collections import Counter,deque
from datetime import datetime,timezone
# SUPER FULL ROOT V19 STABLO A B | Adi Karić 418 | qp = 1 | 78 = 78
qp=1;SEED=418;BITOVI="110100010";BACKEND_NAME="ibm_fez";SHOTS=20000;CENTER=78
RED=["A","B","A","B","A","B","A"];KARANTENA={(71,72)}
KOMANDE=["STVORI","PROMATRAJ","ISTRAŽI","PROUČI","IZMJERI","IZRAČUNAJ","PRIMIJETI","RAZRADI","ELABORIRAJ","NADOGRADI","IZVJESTI"]
PANINI=[(i+1,KOMANDE[i],round((i+1)*3998/11)) for i in range(11)]
SIGIL={"znak":"qp","qp":1,"bitovi":BITOVI,"broj":418,"kubiti":156,"vaga":"78=78","centar":78,"panini":3998,"autor":"Adi Karić 418"}
SIGIL_HASH=hashlib.sha256(json.dumps(SIGIL,sort_keys=True,ensure_ascii=False).encode()).hexdigest()
def local():
 print("LOCAL CHECK SUPER FULL ROOT V19 A B CENTAR 78")
 assert qp==1 and int(BITOVI,2)==418 and SHOTS==20000
 print(f"SIGIL qp=1 418 156 78=78 hash {SIGIL_HASH[:16]}")
 for r,k,m in PANINI:print(f"PANINI NIT {r} | {k} | mjesto {m} od 3998")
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
 print(f"CENTAR 78 dubina {max(depth.values())} prosjek {sum(depth.values())/156:.2f}")
 rubni=sorted([q for q in range(156) if depth[q]>=12],key=lambda q:-readout[q])[:6]
 print(f"NAJBUCNIJI RUBNI {[(q,depth[q],round(readout[q]*100,2)) for q in rubni]}")
 def tree(kazna):
  children={q:0 for q in depth};edges=[];visited=[CENTER]
  for c in sorted(depth,key=lambda x:(depth[x],readout[x])):
   if c==CENTER:continue
   parents=[p for p in nb[c] if depth[p]==depth[c]-1]
   p=min(parents,key=lambda p:edge[(p,c)]+readout[c]+children[p]*kazna)
   edges.append((p,c));children[p]+=1;visited.append(c)
  return visited,edges
 trees={"A":tree(.002),"B":tree(0)}
 print(f"RAZLIKA GRANA A B {len(set(trees['A'][1])^set(trees['B'][1]))}")
 def build(variant):
  visited,edges=trees[variant];qc=QuantumCircuit(156,156);qc.h(CENTER)
  for p,c in sorted(edges,key=lambda e:depth[e[1]]):qc.cx(p,c)
  qc.barrier()
  for i,q in enumerate(visited):
   if i%2:qc.x(q)
  qc.barrier()
  for i,q in enumerate(visited):qc.measure(q,i)
  return qc
 pm=generate_preset_pass_manager(optimization_level=3,backend=backend,seed_transpiler=SEED)
 isa=[pm.run(build(v)) for v in RED];print(f"TRANSPILE DUBINA {[c.depth() for c in isa]}")
 opts={"dynamical_decoupling":{"enable":True,"sequence_type":"XY4"},"twirling":{"enable_gates":False,"enable_measure":True}}
 job=SamplerV2(mode=backend,options=opts).run(isa,shots=SHOTS)
 with open("v19_aktivni_jobovi_log.txt","a",encoding="utf-8") as f:f.write(f"{datetime.now(timezone.utc).isoformat()} qp=1 JOB {job.job_id()}\n")
 print(f"JOB {job.job_id()} snimljen u log")
 a="".join("1" if i%2 else "0" for i in range(156))[::-1];rows=[]
 for variant,pub in zip(RED,job.result()):
  counts=pub.data.c.get_counts();tot=sum(counts.values());ham=Counter();vaga=0
  for s,c in counts.items():
   da=sum(x!=y for x,y in zip(s,a));ham[min(da,156-da)]+=c
   if s.count("1")==78:vaga+=c
  mean=sum(k*v for k,v in ham.items())/tot
  print(f"stablo{variant}: hamming {mean:.2f} vaga78 {vaga/tot*100:.2f}%")
  rows.append({"ime":variant,"centar":78,"hamming":mean,"vaga78_procenat":vaga/tot*100,"counts":counts})
 for v in ("A","B"):
  vals=[r["hamming"] for r in rows if r["ime"]==v]
  print(f"STABLO {v} sredina {sum(vals)/len(vals):.2f} raspon {max(vals)-min(vals):.2f}")
 stamp=datetime.now(timezone.utc).strftime("%Y%m%d_%H%M%S")
 rep={"job_id":job.job_id(),"author":"Adi Karić 418","center":78,"rows":rows,"qp":qp,"shots":SHOTS,"sigil":SIGIL,"sigil_hash":SIGIL_HASH,"panini_nit":PANINI,"najbucniji_rubni":rubni}
 rep["sha256"]=hashlib.sha256(json.dumps(rep,ensure_ascii=False).encode()).hexdigest()
 name=f"super_full_root_v19_{stamp}.json"
 with open(name,"w",encoding="utf-8") as f:json.dump(rep,f,ensure_ascii=False)
 print(f"SACUVANO {name}");print("qp = 1")
if __name__=="__main__":main()
