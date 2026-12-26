import hashlib,heapq,json,sys
from collections import Counter,defaultdict
from datetime import datetime,timezone
# SUPER FULL ROOT V14 | Autor: Adi Karić 418 | qp = 1 | 110100010 = 418 | 78 = 78
qp=1;SEED=418;BITOVI="110100010";BACKEND_NAME="ibm_fez";NODES=156;SHOTS=20000;MAX_CHILDREN=3
KARANTENA={(71,72),(72,73),(147,148),(148,149),(149,150)}
VEKTORI=[("klon_prije",0,0,0),("base",0,0,0),("rx02",.2,0,0),("rx04",.4,0,0),("rx08",.8,0,0),("delay2000",0,2000,0),("xtalk20",0,0,20),("multi",.4,500,10),("base2",0,0,0),("klon_poslije",0,0,0)]
KOMANDE=["STVORI","PROMATRAJ","ISTRAŽI","PROUČI","IZMJERI","IZRAČUNAJ","PRIMIJETI","RAZRADI","ELABORIRAJ","NADOGRADI","IZVJESTI"]
PANINI=[(i+1,KOMANDE[i],round((i+1)*3998/11)) for i in range(11)]
SIGIL={"znak":"qp","qp":1,"bitovi":BITOVI,"broj":418,"kubiti":156,"vaga":"78=78","centar":0,"panini":3998,"autor":"Adi Karić 418"}
SIGIL_HASH=hashlib.sha256(json.dumps(SIGIL,sort_keys=True,ensure_ascii=False).encode()).hexdigest()
def local():
 print("LOCAL CHECK SUPER FULL ROOT V14")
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
 edge={}
 for u,v in backend.coupling_map.get_edges():
  e=.01
  for g in ("cz","cx","ecr"):
   try:
    x=props.gate_error(g,[u,v])
    if x is not None:e=float(x);break
   except Exception:pass
  edge[(u,v)]=edge[(v,u)]=e
 def neighbors(banned):
  nb={q:set() for q in range(156)}
  for u,v in backend.coupling_map.get_edges():
   if (u,v) in banned or (v,u) in banned:continue
   nb[u].add(v);nb[v].add(u)
  return nb
 def connected(nb):
  seen={0};stack=[0]
  while stack:
   q=stack.pop()
   for n in nb[q]:
    if n not in seen:seen.add(n);stack.append(n)
  return len(seen)
 banned=set();nb=neighbors(banned)
 for e in sorted(KARANTENA):
  trial=banned|{e}
  if connected(neighbors(trial))==156:banned=trial
  else:print(f"KARANTENA NE MOZE {e} odsijeca kubit, ostaje otvorena")
 nb=neighbors(banned);print(f"KARANTENA ZATVORENA {sorted(banned)}")
 scores={q:readout[q]+sum(edge[(q,n)] for n in nb[q])/max(1,len(nb[q])) for q in range(156)}
 top=sorted(scores,key=scores.get)[:5];print(f"TOP CENTRI {[(q,round(scores[q]*100,2)) for q in top]}")
 def tree(center):
  visited=[center];seen={center};edges=[];depth={center:0};children={center:0};path={center:0.};heap=[]
  def push(p,c):
   d=depth[p]+1;fez=(edge[(p,c)]+readout[c])*100
   vaga=fez*max(1.,8-d)*(1+children.get(p,0)*.5)-(20-d)*1.1+max(0,d-22)**2*2+path[p]*.3
   heapq.heappush(heap,(vaga,p,c))
  for n in nb[center]:push(center,n)
  while heap and len(visited)<156:
   _,p,c=heapq.heappop(heap)
   if c in seen or (p!=center and children.get(p,0)>=MAX_CHILDREN):continue
   seen.add(c);visited.append(c);edges.append((p,c));depth[c]=depth[p]+1
   path[c]=path[p]+edge[(p,c)]*100+readout[c]*100;children[p]=children.get(p,0)+1;children[c]=0
   for n in nb[c]:
    if n not in seen:push(c,n)
  if len(visited)<156:
   heap=[]
   for p in list(visited):
    for n in nb[p]:
     if n not in seen:push(p,n)
   while heap and len(visited)<156:
    _,p,c=heapq.heappop(heap)
    if c in seen:continue
    seen.add(c);visited.append(c);edges.append((p,c));depth[c]=depth[p]+1
    path[c]=path[p]+edge[(p,c)]*100+readout[c]*100;children[c]=0
    for n in nb[c]:
     if n not in seen:push(c,n)
  return sum(path[q] for q in visited)/len(visited)+max(depth.values())*2,visited,edges,depth,children
 cand=[]
 for c in top:
  s,v,e,d,ch=tree(c);cand.append((s,c,v,e,d,ch));print(f"KANDIDAT centar {c} skor {s:.2f} dubina {max(d.values())} kubita {len(v)}")
 cand=[x for x in cand if len(x[2])==156];cand.sort(key=lambda x:x[0])
 _,center,visited,edges,depth,children=cand[0]
 print(f"STABLO V14 centar {center} dubina {max(depth.values())} listovi {sum(children[q]==0 for q in visited)}")
 def build(pen,delay,xt):
  qc=QuantumCircuit(156,156);qc.h(center)
  for p,c in edges:qc.cx(p,c)
  qc.barrier();ones=0
  for i,q in enumerate(visited):
   if i%2:qc.x(q);ones+=1
  assert ones==78
  if pen:
   for q in visited:
    if q!=center:qc.rx(pen,q)
  if xt:
   tree_e=set(edges)|{(v,u) for u,v in edges}
   pairs=[(u,v) for u in visited for v in nb[u] if u<v and (u,v) not in tree_e][:xt]
   for u,v in pairs:qc.cz(u,v)
  if delay:
   for q in visited:qc.delay(delay,q,unit="dt")
  qc.barrier()
  for i,q in enumerate(visited):qc.measure(q,i)
  return qc
 circuits=[build(p,d,x) for _,p,d,x in VEKTORI]
 pm=generate_preset_pass_manager(optimization_level=3,backend=backend,seed_transpiler=SEED)
 isa=[pm.run(c) for c in circuits]
 print(f"TRANSPILE DUBINA {[c.depth() for c in isa]}")
 ops=isa[1].count_ops();native=sum(ops.get(g,0) for g in ("cz","cx","ecr"))
 print(f"SWAP PROVJERA swap {ops.get('swap',0)} dvokubitna prije 155 poslije {native} visak {native-155}")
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
 print(f"V13 base 40.62 xtalk 40.28 | V14 base {h['base']:.2f} xtalk {h['xtalk20']:.2f}")
 base=[r for r in rows if r["ime"]=="base"][0]["counts"];tot=sum(base.values())
 vaga=Counter();qerr=[0.]*156;left=right=ln=rn=0
 for s,c in base.items():
  da=sum(x!=y for x,y in zip(s,a));flip=da<=78;vaga[s.count("1")]+=c
  for i,ch in enumerate(s):
   target=a[i] if flip else str(1-int(a[i]));bad=ch!=target;qerr[155-i]+=c*bad
   q=visited[155-i]
   if q<78:left+=c*bad;ln+=c
   else:right+=c*bad;rn+=c
 qerr=[x/tot*100 for x in qerr]
 print(f"VAGA PO SHOTU 78=78 {100*vaga[78]/tot:.2f}% 77/79 {100*(vaga[77]+vaga[79])/tot:.2f}% 76/80 {100*(vaga[76]+vaga[80])/tot:.2f}%")
 print(f"OGLEDALO greska lijevo 0-77 {100*left/ln:.2f}% desno 78-155 {100*right/rn:.2f}%")
 bydepth=defaultdict(list)
 for i,q in enumerate(visited):bydepth[depth[q]].append(qerr[i])
 print("GRESKA PO DUBINI "+" ".join(f"{d}:{sum(v)/len(v):.1f}" for d,v in sorted(bydepth.items())))
 print(f"READOUT PROCJENA zbir {sum(readout[q] for q in visited):.2f} od hamming {h['base']:.2f}")
 qg=sorted([(visited[i],round(qerr[i],2)) for i in range(156)],key=lambda x:-x[1]);print(f"SLABI KUBITI {qg[:10]}")
 pos={q:i for i,q in enumerate(visited)}
 bg=sorted([(p,c,round(qerr[pos[p]]+qerr[pos[c]]+edge[(p,c)]*100+readout[c]*100,2),depth[c]) for p,c in edges],key=lambda x:-x[2])
 print(f"SLABE GRANE {bg[:10]}")
 stamp=datetime.now(timezone.utc).strftime("%Y%m%d_%H%M%S")
 rep={"job_id":job.job_id(),"author":"Adi Karić 418","center":center,"nodes":visited,"edges":edges,"rows":rows,"qp":qp,"shots":SHOTS,"karantena_zatvorena":sorted(banned),"vaga_po_shotu":dict(vaga),"greska_po_dubini":{str(d):sum(v)/len(v) for d,v in bydepth.items()},"slabi_kubiti":qg[:20],"slabe_grane":bg[:20],"sigil":SIGIL,"sigil_hash":SIGIL_HASH,"panini_nit":PANINI}
 rep["sha256"]=hashlib.sha256(json.dumps(rep,ensure_ascii=False).encode()).hexdigest()
 name=f"super_full_root_v14_{stamp}.json"
 with open(name,"w",encoding="utf-8") as f:json.dump(rep,f,ensure_ascii=False)
 print(f"SACUVANO {name}");print("qp = 1")
if __name__=="__main__":main()
