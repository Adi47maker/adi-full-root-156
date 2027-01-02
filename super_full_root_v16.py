import hashlib,json,sys
from collections import Counter,defaultdict,deque
from datetime import datetime,timezone
# SUPER FULL ROOT V16 CENTAR 78 + READOUT KOREKCIJA | Adi Karić 418 | qp = 1
qp=1;SEED=418;BITOVI="110100010";BACKEND_NAME="ibm_fez";SHOTS=20000;CENTER=78
KARANTENA={(71,72)}
VEKTORI=[("base1",0,0,0),("base2",0,0,0),("rx04",.4,0,0),("delay2000",0,2000,0),("xtalk20",0,0,20),("base3",0,0,0),("base4",0,0,0)]
KOMANDE=["STVORI","PROMATRAJ","ISTRAŽI","PROUČI","IZMJERI","IZRAČUNAJ","PRIMIJETI","RAZRADI","ELABORIRAJ","NADOGRADI","IZVJESTI"]
PANINI=[(i+1,KOMANDE[i],round((i+1)*3998/11)) for i in range(11)]
SIGIL={"znak":"qp","qp":1,"bitovi":BITOVI,"broj":418,"kubiti":156,"vaga":"78=78","centar":0,"panini":3998,"autor":"Adi Karić 418"}
SIGIL_HASH=hashlib.sha256(json.dumps(SIGIL,sort_keys=True,ensure_ascii=False).encode()).hexdigest()
def local():
 print("LOCAL CHECK SUPER FULL ROOT V16 CENTAR 78")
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
 children={q:0 for q in depth};edges=[];visited=[CENTER]
 for c in sorted(depth,key=lambda x:(depth[x],readout[x])):
  if c==CENTER:continue
  parents=[p for p in nb[c] if depth[p]==depth[c]-1]
  p=min(parents,key=lambda p:edge[(p,c)]+readout[c]+children[p]*.002)
  edges.append((p,c));children[p]+=1;visited.append(c)
 print(f"STABLO V16 centar {CENTER} dubina {max(depth.values())} listovi {sum(children[q]==0 for q in visited)}")
 def build(pen,delay,xt):
  qc=QuantumCircuit(156,156);qc.h(CENTER)
  for p,c in sorted(edges,key=lambda e:depth[e[1]]):qc.cx(p,c)
  qc.barrier();ones=0
  for i,q in enumerate(visited):
   if i%2:qc.x(q);ones+=1
  assert ones==78
  if pen:
   for q in visited:
    if q!=CENTER:qc.rx(pen,q)
  if xt:
   te=set(edges)|{(v,u) for u,v in edges}
   pairs=[(u,v) for u in visited for v in nb[u] if u<v and (u,v) not in te][:xt]
   for u,v in pairs:qc.cz(u,v)
  if delay:
   for q in visited:qc.delay(delay,q,unit="dt")
  qc.barrier()
  for i,q in enumerate(visited):qc.measure(q,i)
  return qc
 circuits=[build(p,d,x) for _,p,d,x in VEKTORI]
 pm=generate_preset_pass_manager(optimization_level=3,backend=backend,seed_transpiler=SEED)
 isa=[pm.run(c) for c in circuits];print(f"TRANSPILE DUBINA {[c.depth() for c in isa]}")
 opts={"dynamical_decoupling":{"enable":True,"sequence_type":"XY4"},"twirling":{"enable_gates":False,"enable_measure":True}}
 job=SamplerV2(mode=backend,options=opts).run(isa,shots=SHOTS);print(f"JOB {job.job_id()}")
 a="".join("1" if i%2 else "0" for i in range(156))[::-1];rows=[]
 for (ime,_,_,_),pub in zip(VEKTORI,job.result()):
  counts=pub.data.c.get_counts();tot=sum(counts.values());ham=Counter();qerr=[0.]*156
  for s,c in counts.items():
   da=sum(x!=y for x,y in zip(s,a));ham[min(da,156-da)]+=c;flip=da<=78
   for i,ch in enumerate(s):
    target=a[i] if flip else str(1-int(a[i]));qerr[155-i]+=c*(ch!=target)
  mean=sum(k*v for k,v in ham.items())/tot
  corr=0.
  for i,q in enumerate(visited):
   p=qerr[i]/tot;e=min(readout[q],.45);corr+=max(0.,min(1.,(p-e)/(1-2*e)))
  print(f"{ime}: hamming {mean:.2f} readout_korigovano {corr:.2f}")
  rows.append({"ime":ime,"hamming":mean,"readout_korigovano":corr,"counts":counts})
 bases=[r["hamming"] for r in rows if r["ime"].startswith("base")]
 print(f"BASE PONAVLJANJA {[round(x,2) for x in bases]} sredina {sum(bases)/len(bases):.2f} raspon {max(bases)-min(bases):.2f}")
 print(f"V15 base 39.79 klon_prije 39.68")
 base=rows[0]["counts"];tot=sum(base.values());vaga=Counter(s.count("1") for s in [] )
 vaga=Counter()
 for s,c in base.items():vaga[s.count("1")]+=c
 print(f"VAGA PO SHOTU 78=78 {100*vaga[78]/tot:.2f}%")
 stamp=datetime.now(timezone.utc).strftime("%Y%m%d_%H%M%S")
 rep={"job_id":job.job_id(),"author":"Adi Karić 418","center":CENTER,"nodes":visited,"edges":edges,"rows":rows,"qp":qp,"shots":SHOTS,"sigil":SIGIL,"sigil_hash":SIGIL_HASH,"panini_nit":PANINI}
 rep["sha256"]=hashlib.sha256(json.dumps(rep,ensure_ascii=False).encode()).hexdigest()
 name=f"super_full_root_v16_{stamp}.json"
 with open(name,"w",encoding="utf-8") as f:json.dump(rep,f,ensure_ascii=False)
 print(f"SACUVANO {name}");print("qp = 1")
if __name__=="__main__":main()
