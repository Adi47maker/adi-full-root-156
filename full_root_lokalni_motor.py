import hashlib,json,sys,time
from collections import Counter,deque
from datetime import datetime,timezone
# FULL ROOT LOKALNI MOTOR | Adi Karić 418 | qp = 1 | 78 = 78
qp=1;SEED=418;BITOVI="110100010";SHOTS=20000;CENTER=78
BUCNI={72:.333,53:.268,18:.214,148:.176,113:.151}
KOMANDE=["STVORI","PROMATRAJ","ISTRAŽI","PROUČI","IZMJERI","IZRAČUNAJ","PRIMIJETI","RAZRADI","ELABORIRAJ","NADOGRADI","IZVJESTI"]
PANINI=[(i+1,KOMANDE[i],round((i+1)*3998/11)) for i in range(11)]
GENESIS=hashlib.sha256(b"qp=1|418|110100010|156|78=78|LOKALNI").hexdigest()
DA_VINCI=[(0,"qp gore"),(90,"qp desno"),(180,"db dole"),(270,"qp lijevo"),(360,"qp gore")]
def local():
 print("LOCAL CHECK FULL ROOT LOKALNI MOTOR CENTAR 78 SHOTS 20000")
 assert qp==1 and int(BITOVI,2)==418
 print(f"GENESIS-SIGIL qp=1 418 156 78=78 hash {GENESIS[:16]}")
 for r,k,m in PANINI:print(f"PANINI NIT {r} | {k} | mjesto {m} od 3998")
 for u,z in DA_VINCI:print(f"DA VINCI ROTACIJA {u} | {z} | centar Ø")
 print("qp = 1")
def main():
 if "--local" in sys.argv:local();return
 local();t0=time.time()
 try:
  from qiskit import QuantumCircuit,transpile
  from qiskit_aer import AerSimulator
  from qiskit_aer.noise import NoiseModel,ReadoutError,depolarizing_error
 except ImportError:
  print("FALI qiskit-aer");print("pip install qiskit-aer");print("qp = 1");return
 # LOKALNA MREZA, NIJE ibm_fez: lanac plus mostovi
 nb={q:set() for q in range(156)}
 for q in range(155):nb[q].add(q+1);nb[q+1].add(q)
 for q in range(0,144,6):nb[q].add(q+12);nb[q+12].add(q)
 depth={CENTER:0};dq=deque([CENTER]);edges=[];visited=[CENTER]
 while dq:
  p=dq.popleft()
  for n in sorted(nb[p]):
   if n not in depth:depth[n]=depth[p]+1;edges.append((p,n));visited.append(n);dq.append(n)
 print(f"LOKALNA MREZA dubina {max(depth.values())} kubita {len(visited)}")
 qc=QuantumCircuit(156,156);qc.h(CENTER)
 for p,c in sorted(edges,key=lambda e:depth[e[1]]):qc.cx(p,c)
 qc.barrier()
 for i,q in enumerate(visited):
  if i%2:qc.x(q)
 qc.barrier()
 for i,q in enumerate(visited):qc.measure(q,i)
 ideal="".join("1" if i%2 else "0" for i in range(156));rows=[]
 for ime,faktor in [("A_BEZ_FAKTORA",1.0),("B_FAKTOR_078",0.78)]:
  nm=NoiseModel();nm.add_all_qubit_quantum_error(depolarizing_error(.008*faktor,2),["cx"])
  nm.add_all_qubit_quantum_error(depolarizing_error(.001*faktor,1),["h","x"])
  for q in range(156):
   p=BUCNI.get(q,.018)*faktor;nm.add_readout_error(ReadoutError([[1-p,p],[p,1-p]]),[q])
  sim=AerSimulator(method="matrix_product_state",noise_model=nm,seed_simulator=SEED)
  counts=sim.run(transpile(qc,sim),shots=SHOTS).result().get_counts();tot=sum(counts.values());ham=Counter();vaga=0
  for s,c in counts.items():
   b=s[::-1];da=sum(x!=y for x,y in zip(b,ideal));ham[min(da,156-da)]+=c
   if b.count("1")==78:vaga+=c
  mean=sum(k*v for k,v in ham.items())/tot
  print(f"{ime}: hamming {mean:.2f} vaga78 {vaga/tot*100:.2f}%")
  rows.append({"ime":ime,"faktor":faktor,"hamming":mean,"vaga78_procenat":vaga/tot*100})
 # KLASICNI MOTOR 78=78
 h=hashlib.sha512(b"qp=1|418|110100010|FULL_ROOT").digest();bits=list("".join(f"{b:08b}" for b in h)[:156])
 ones=[i for i,b in enumerate(bits) if b=="1"]
 import random;rng=random.Random(SEED)
 while len(ones)>78:i=rng.choice(ones);bits[i]="0";ones.remove(i)
 zeros=[i for i,b in enumerate(bits) if b=="0"]
 while bits.count("1")<78:i=rng.choice(zeros);bits[i]="1";zeros.remove(i)
 s="".join(bits);assert s.count("1")==78
 pecat=hashlib.sha256((s+s[39:]+s[:39]+s[::-1]+s[117:]+s[:117]).encode()).hexdigest()
 print(f"KLASICNI MOTOR 78=78 SHA {pecat[:16]}")
 rep={"author":"Adi Karić 418","qp":qp,"shots":SHOTS,"genesis_sigil":GENESIS,"rows":rows,"klasicni_sha256":pecat,"panini_nit":PANINI,"sekundi":round(time.time()-t0,2)}
 rep["proof_sigil"]=hashlib.sha256(json.dumps(rep,ensure_ascii=False).encode()).hexdigest()
 stamp=datetime.now(timezone.utc).strftime("%Y%m%d_%H%M%S");name=f"full_root_lokalni_{stamp}.json"
 with open(name,"w",encoding="utf-8") as f:json.dump(rep,f,ensure_ascii=False)
 print(f"PROOF-SIGIL {rep['proof_sigil'][:16]}");print(f"SACUVANO {name}");print("qp = 1")
if __name__=="__main__":main()
