import hashlib,json,sys
from collections import Counter,deque
from datetime import datetime,timezone
# SUPER FULL ROOT V18 CENTRI + JOB LOG | Adi Karić 418 | qp = 1 | 78 = 78
qp=1;SEED=418;BITOVI="110100010";BACKEND_NAME="ibm_fez";SHOTS=20000
CENTRI=[78,89,75,78,89,75,78];KARANTENA={(71,72)}
KOMANDE=["STVORI","PROMATRAJ","ISTRAŽI","PROUČI","IZMJERI","IZRAČUNAJ","PRIMIJETI","RAZRADI","ELABORIRAJ","NADOGRADI","IZVJESTI"]
PANINI=[(i+1,KOMANDE[i],round((i+1)*3998/11)) for i in range(11)]
SIGIL={"znak":"qp","qp":1,"bitovi":BITOVI,"broj":418,"kubiti":156,"vaga":"78=78","centar":0,"panini":3998,"autor":"Adi Karić 418"}
SIGIL_HASH=hashlib.sha256(json.dumps(SIGIL,sort_keys=True,ensure_ascii=False).encode()).hexdigest()
def local():
 print("LOCAL CHECK SUPER FULL ROOT V18")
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
 def tree(center):
  depth={center:0};dq=deque([center])
  while dq:
   p=dq.popleft()
   for n in nb[p]:
    if n not in depth:depth[n]=depth[p]+1;dq.append(n)
  assert len(depth)==156
  children={q:0 for q in depth};edges=[];visited=[center]
  for c in sorted(depth,key=lambda x:(depth[x],readout[x])):
   if c==center:continue
   parents=[p for p in nb[c] if depth[p]==depth[c]-1]
   p=min(parents,key=lambda p:edge[(p,c)]+readout[c]+children[p]*.002)
   edges.append((p,c));children[p]+=1;visited.append(c)
  print(f"STABLO centar {center} dubina {max(depth.values())} prosjek {sum(depth.values())/156:.2f}")
  return visited,edges,depth
 trees={c:tree(c) for c in set(CENTRI)}
 def build(center):
  visited,edges,depth=trees[center];qc=QuantumCircuit(156,156);qc.h(center)
  for p,c in sorted(edges,key=lambda e:depth[e[1]]):qc.cx(p,c)
  qc.barrier();ones=sum(1 for i in range(156) if i%2)
  for i,q in enumerate(visited):
   if i%2:qc.x(q)
  assert ones==78;qc.barrier()
  for i,q in enumerate(visited):qc.measure(q,i)
  return qc
 pm=generate_preset_pass_manager(optimization_level=3,backend=backend,seed_transpiler=SEED)
 isa=[pm.run(build(c)) for c in CENTRI];print(f"TRANSPILE DUBINA {[c.depth() for c in isa]}")
 opts={"dynamical_decoupling":{"enable":True,"sequence_type":"XY4"},"twirling":{"enable_gates":False,"enable_measure":True}}
 job=SamplerV2(mode=backend,options=opts).run(isa,shots=SHOTS)
 with open("v18_aktivni_jobovi_log.txt","a",encoding="utf-8") as f:f.write(f"{datetime.now(timezone.utc).isoformat()} qp=1 JOB {job.job_id()}\n")
 print(f"JOB {job.job_id()} snimljen u log")
 a="".join("1" if i%2 else "0" for i in range(156))[::-1];rows=[]
 for center,pub in zip(CENTRI,job.result()):
  counts=pub.data.c.get_counts();tot=sum(counts.values());ham=Counter()
  for s,c in counts.items():
   da=sum(x!=y for x,y in zip(s,a));ham[min(da,156-da)]+=c
  mean=sum(k*v for k,v in ham.items())/tot;print(f"centar{center}: hamming {mean:.2f}")
  rows.append({"centar":center,"hamming":mean,"counts":counts})
 for c in sorted(set(CENTRI)):
  vals=[r["hamming"] for r in rows if r["centar"]==c]
  print(f"CENTAR {c} sredina {sum(vals)/len(vals):.2f} raspon {max(vals)-min(vals):.2f}")
 stamp=datetime.now(timezone.utc).strftime("%Y%m%d_%H%M%S")
 rep={"job_id":job.job_id(),"author":"Adi Karić 418","rows":rows,"qp":qp,"shots":SHOTS,"sigil":SIGIL,"sigil_hash":SIGIL_HASH,"panini_nit":PANINI}
 rep["sha256"]=hashlib.sha256(json.dumps(rep,ensure_ascii=False).encode()).hexdigest()
 name=f"super_full_root_v18_{stamp}.json"
 with open(name,"w",encoding="utf-8") as f:json.dump(rep,f,ensure_ascii=False)
 print(f"SACUVANO {name}");print("qp = 1")
if __name__=="__main__":main()
