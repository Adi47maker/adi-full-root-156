import hashlib,json,sys
from collections import Counter,defaultdict,deque
from datetime import datetime,timezone
# SUPER FULL ROOT V15 BFS NAJKRACA DUBINA | Adi Karić 418 | qp = 1 | 78 = 78
qp=1;SEED=418;BITOVI="110100010";BACKEND_NAME="ibm_fez";NODES=156;SHOTS=20000
KARANTENA={(71,72)}
VEKTORI=[("klon_prije",0,0,0),("base",0,0,0),("rx02",.2,0,0),("rx04",.4,0,0),("rx08",.8,0,0),("delay2000",0,2000,0),("xtalk20",0,0,20),("multi",.4,500,10),("base2",0,0,0),("klon_poslije",0,0,0)]
KOMANDE=["STVORI","PROMATRAJ","ISTRAŽI","PROUČI","IZMJERI","IZRAČUNAJ","PRIMIJETI","RAZRADI","ELABORIRAJ","NADOGRADI","IZVJESTI"]
PANINI=[(i+1,KOMANDE[i],round((i+1)*3998/11)) for i in range(11)]
SIGIL={"znak":"qp","qp":1,"bitovi":BITOVI,"broj":418,"kubiti":156,"vaga":"78=78","centar":0,"panini":3998,"autor":"Adi Karić 418"}
SIGIL_HASH=hashlib.sha256(json.dumps(SIGIL,sort_keys=True,ensure_ascii=False).encode()).hexdigest()
def local():
 print("LOCAL CHECK SUPER FULL ROOT V15 BFS")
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
 def bfs_tree(center):
  depth={center:0};q=deque([center])
  while q:
   p=q.popleft()
   for n in nb[p]:
    if n not in depth:depth[n]=depth[p]+1;q.append(n)
  if len(depth)<156:return None
  children={x:0 for x in depth};edges=[];visited=[center]
  for c in sorted(depth,key=lambda x:(depth[x],readout[x])):
   if c==center:continue
   parents=[p for p in nb[c] if depth[p]==depth[c]-1]
   p=min(parents,key=lambda p:edge[(p,c)]+readout[c]+children[p]*.002)
   edges.append((p,c));children[p]+=1;visited.append(c)
  score=sum(depth.values())/156*3+max(depth.values())*2+sum(edge[e]*100 for e in edges)/155
  return score,visited,edges,depth,children
 cand=[]
 for c in range(156):
  r=bfs_tree(c)
  if r:cand.append((r[0],c)+r[1:])
 cand.sort(key=lambda x:x[0])
 for s,c,v,e,d,ch in cand[:5]:print(f"KANDIDAT centar {c} skor {s:.2f} dubina {max(d.values())} prosjek {sum(d.values())/156:.2f}")
 _,center,visited,edges,depth,children=cand[0]
 print(f"STABLO V15 centar {center} dubina {max(depth.values())} listovi {sum(children[q]==0 for q in visited)}")
 def build(pen,delay,xt):
  qc=QuantumCircuit(156,156);qc.h(center)
  for p,c in sorted(edges,key=lambda e:depth[e[1]]):qc.cx(p,c)
  qc.barrier();ones=0
  for i,q in enumerate(visited):
   if i%2:qc.x(q);ones+=1
  assert ones==78
  if pen:
   for q in visited:
    if q!=center:qc.rx(pen,q)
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
 ops=isa[1].count_ops();native=sum(ops.get(g,0) for g in ("cz","cx","ecr"))
 print(f"SWAP PROVJERA swap {ops.get('swap',0)} dvokubitna poslije {native} visak {native-155}")
 opts={"dynamical_decoupling":{"enable":True,"sequence_type":"XY4"},"twirling":{"enable_gates":False,"enable_measure":True}}
 job=SamplerV2(mode=backend,options=opts).run(isa,shots=SHOTS);print(f"JOB {job.job_id()}")
 a="".join("1" if i%2 else "0" for i in range(156))[::-1];rows=[]
 for (ime,_,_,_),pub in zip(VEKTORI,job.result()):
  counts=pub.data.c.get_counts();tot=sum(counts.values());ham=Counter()
  for s,c in counts.items():
   da=sum(x!=y for x,y in zip(s,a));ham[min(da,156-da)]+=c
  mean=sum(k*v for k,v in ham.items())/tot;print(f"{ime}: hamming {mean:.2f} ({100*mean/156:.1f}%)")
  rows.append({"ime":ime,"hamming":mean,"counts":counts})
 h={r["ime"]:r["hamming"] for r in rows}
 print(f"KLON {h['klon_prije']:.2f} -> {h['klon_poslije']:.2f} dobitak {h['klon_prije']-h['klon_poslije']:.2f}")
 print(f"V14 base 40.76 | V15 base {h['base']:.2f} razlika {40.76-h['base']:.2f}")
 base=[r for r in rows if r["ime"]=="base"][0]["counts"];tot=sum(base.values());vaga=Counter();qerr=[0.]*156
 for s,c in base.items():
  da=sum(x!=y for x,y in zip(s,a));flip=da<=78;vaga[s.count("1")]+=c
  for i,ch in enumerate(s):
   target=a[i] if flip else str(1-int(a[i]));qerr[155-i]+=c*(ch!=target)
 qerr=[x/tot*100 for x in qerr]
 print(f"VAGA PO SHOTU 78=78 {100*vaga[78]/tot:.2f}%")
 li=[qerr[i] for i,q in enumerate(visited) if q<78];de=[qerr[i] for i,q in enumerate(visited) if q>=78]
 print(f"OGLEDALO lijevo {sum(li)/len(li):.2f}% desno {sum(de)/len(de):.2f}%")
 by=defaultdict(list)
 for i,q in enumerate(visited):by[depth[q]].append(qerr[i])
 print("GRESKA PO DUBINI "+" ".join(f"{d}:{sum(v)/len(v):.1f}" for d,v in sorted(by.items())))
 qg=sorted([(visited[i],round(qerr[i],2)) for i in range(156)],key=lambda x:-x[1]);print(f"SLABI KUBITI {qg[:10]}")
 pos={q:i for i,q in enumerate(visited)}
 bg=sorted([(p,c,round(qerr[pos[p]]+qerr[pos[c]]+edge[(p,c)]*100+readout[c]*100,2),depth[c]) for p,c in edges],key=lambda x:-x[2])
 print(f"SLABE GRANE {bg[:10]}")
 stamp=datetime.now(timezone.utc).strftime("%Y%m%d_%H%M%S")
 rep={"job_id":job.job_id(),"author":"Adi Karić 418","center":center,"nodes":visited,"edges":edges,"rows":rows,"qp":qp,"shots":SHOTS,"slabi_kubiti":qg[:20],"slabe_grane":bg[:20],"sigil":SIGIL,"sigil_hash":SIGIL_HASH,"panini_nit":PANINI}
 rep["sha256"]=hashlib.sha256(json.dumps(rep,ensure_ascii=False).encode()).hexdigest()
 name=f"super_full_root_v15_{stamp}.json"
 with open(name,"w",encoding="utf-8") as f:json.dump(rep,f,ensure_ascii=False)
 print(f"SACUVANO {name}");print("qp = 1")
if __name__=="__main__":main()
