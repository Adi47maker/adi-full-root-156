import hashlib,heapq,json,sys
from collections import Counter,deque
from datetime import datetime,timezone
# SUPER FULL ROOT V22 WEIGHTED | Adi Karić 418 | qp = 1 | 78 = 78
qp=1;SEED=418;BITOVI="110100010";BACKEND_NAME="ibm_fez";SHOTS=20000;CENTER=78
RED=["A","B","A","B","A","B","A"];KARANTENA={(71,72)}
KOMANDE=["STVORI","PROMATRAJ","ISTRAŽI","PROUČI","IZMJERI","IZRAČUNAJ","PRIMIJETI","RAZRADI","ELABORIRAJ","NADOGRADI","IZVJESTI"]
PANINI=[(i+1,KOMANDE[i],round((i+1)*3998/11)) for i in range(11)]
SIGIL={"znak":"qp","qp":1,"bitovi":BITOVI,"broj":418,"kubiti":156,"vaga":"78=78","centar":78,"panini":3998,"autor":"Adi Karić 418"}
PRE_SIGIL=hashlib.sha256(json.dumps(SIGIL,sort_keys=True,ensure_ascii=False).encode()).hexdigest()
DA_VINCI_ROTACIJA=[(0,"qp gore","10:10:10 KLJUC KREIRAN"),(90,"qp desno","ogledalo s desna"),(180,"db dole","qp = 01 = 10"),(270,"qp lijevo","ogledalo s lijeva"),(360,"qp gore","11:11:11 OTVORENO JA JESAM")]
NAOPAKO_ROTACIJA=[(0,"NAOPAKO"),(90,"NAOPAKO ogledalo"),(180,"NAOPAKO naopako"),(270,"NAOPAKO naopako ogledalo")]
def local():
 print("LOCAL CHECK SUPER FULL ROOT V22 A B CENTAR 78")
 assert qp==1 and int(BITOVI,2)==418 and SHOTS==20000
 print(f"PRE-SIGIL qp=1 418 156 78=78 hash {PRE_SIGIL[:16]}")
 for r,k,m in PANINI:print(f"PANINI NIT {r} | {k} | mjesto {m} od 3998 | prsten {min(16,round(r*16/11))}")
 for u,z,o in DA_VINCI_ROTACIJA:print(f"DA VINCI ROTACIJA {u} | {z} | {o} | centar Ø")
 for u,r in NAOPAKO_ROTACIJA:print(f"NAOPAKO ROTACIJA {u} | {r}")
 print("DA VINCI OGLEDALO desno na lijevo | qp -> db -> qp")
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
 bucni=sorted([q for q in range(156) if readout[q]>.10])
 print(f"CENTAR 78 dubina {max(depth.values())} prosjek {sum(depth.values())/156:.2f}")
 print(f"BUCNI PREKO 10 POSTO {[(q,depth[q],round(readout[q]*100,2)) for q in bucni]}")
 def tree_a():
  children={q:0 for q in depth};edges=[];visited=[CENTER]
  for c in sorted(depth,key=lambda x:(depth[x],readout[x])):
   if c==CENTER:continue
   parents=[p for p in nb[c] if depth[p]==depth[c]-1]
   p=min(parents,key=lambda p:edge[(p,c)]+readout[c]+children[p]*.002)
   edges.append((p,c));children[p]+=1;visited.append(c)
  return visited,edges,depth
 def tree_b():
  dist={CENTER:0};parent={};dep={CENTER:0};pq=[(0,CENTER)];seen=set()
  while pq:
   d,u=heapq.heappop(pq)
   if u in seen:continue
   seen.add(u)
   for v in nb[u]:
    nd=d+edge[(u,v)]+readout[v]*2
    if v not in dist or nd<dist[v]:
     dist[v]=nd;parent[v]=u;dep[v]=dep[u]+1;heapq.heappush(pq,(nd,v))
  assert len(seen)==156
  visited=sorted(seen,key=lambda q:(dep[q],readout[q]));edges=[(parent[q],q) for q in visited if q!=CENTER]
  return visited,edges,dep
 trees={"A":tree_a(),"B":tree_b()}
 for v in ("A","B"):
  visited,edges,dep=trees[v];djeca=Counter(p for p,c in edges)
  print(f"STABLO {v} dubina {max(dep.values())} prosjek {sum(dep.values())/156:.2f} bucni_djeca {[(q,djeca[q]) for q in bucni]}")
 print(f"RAZLIKA GRANA A B {len(set(trees['A'][1])^set(trees['B'][1]))}")
 def build(variant):
  visited,edges,dep=trees[variant];qc=QuantumCircuit(156,156);qc.h(CENTER)
  for p,c in sorted(edges,key=lambda e:dep[e[1]]):qc.cx(p,c)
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
 with open("v22_aktivni_jobovi_log.txt","a",encoding="utf-8") as f:f.write(f"{datetime.now(timezone.utc).isoformat()} qp=1 JOB {job.job_id()}\n")
 print(f"JOB {job.job_id()} snimljen u log")
 ideal="".join("1" if i%2 else "0" for i in range(156));rows=[]
 for variant,pub in zip(RED,job.result()):
  counts=pub.data.c.get_counts();tot=sum(counts.values());ham=Counter();vaga=0
  for s,c in counts.items():
   b=s[::-1];da=sum(x!=y for x,y in zip(b,ideal));ham[min(da,156-da)]+=c
   if b.count("1")==78:vaga+=c
  mean=sum(k*v for k,v in ham.items())/tot;visited,edges,dep=trees[variant];per={}
  for d in range(max(dep.values())+1):
   idx=[i for i,q in enumerate(visited) if dep[q]==d]
   if idx:per[d]=round(sum(sum(1 for i in idx if s[::-1][i]!=ideal[i])*c for s,c in counts.items())/(tot*len(idx))*100,1)
  lijevo=round(sum(sum(1 for i in range(78) if s[::-1][i]!=ideal[i])*c for s,c in counts.items())/(tot*78)*100,2)
  desno=round(sum(sum(1 for i in range(78,156) if s[::-1][i]!=ideal[i])*c for s,c in counts.items())/(tot*78)*100,2)
  print(f"stablo{variant}: hamming {mean:.2f} vaga78 {vaga/tot*100:.2f}% ogledalo {lijevo}/{desno}")
  print(f"DUBINA GRESKA {per}")
  rows.append({"ime":variant,"centar":78,"hamming":mean,"vaga78_procenat":vaga/tot*100,"dubina_greska":per,"ogledalo":[lijevo,desno],"counts":counts})
 for v in ("A","B"):
  vals=[r["hamming"] for r in rows if r["ime"]==v]
  print(f"STABLO {v} sredina {sum(vals)/len(vals):.2f} raspon {max(vals)-min(vals):.2f}")
 stamp=datetime.now(timezone.utc).strftime("%Y%m%d_%H%M%S")
 rep={"job_id":job.job_id(),"author":"Adi Karić 418","center":78,"rows":rows,"qp":qp,"shots":SHOTS,"pre_sigil":PRE_SIGIL,"panini_nit":PANINI,"da_vinci_rotacija":DA_VINCI_ROTACIJA,"naopako_rotacija":NAOPAKO_ROTACIJA,"bucni_preko_10":bucni}
 rep["post_sigil"]=hashlib.sha256((PRE_SIGIL+"|"+job.job_id()+"|"+json.dumps(rep,ensure_ascii=False)).encode()).hexdigest()
 name=f"super_full_root_v22_{stamp}.json"
 with open(name,"w",encoding="utf-8") as f:json.dump(rep,f,ensure_ascii=False)
 print(f"POST-SIGIL {rep['post_sigil'][:16]}")
 print(f"SACUVANO {name}");print("qp = 1")
if __name__=="__main__":main()
