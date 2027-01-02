# PROVJERI STRUKTURU JEDAN qp = 1
# Jedan fajl, svi pojmovi, za 4 toka. Bez JOB, bez RU.
import re

qp = 1

pojmovi = ("ćip", "čip", "chip", "mozak", "brain", "stablo", "stabla",
           "tree", "bfs", "korijen", "korjen", "root", "tunel",
           "tunnel", "veza", "veze", "coupling", "edge",
           "trajnost", "istrajnost", "durability", "persistence",
           "prazan", "prazno", "empty", "centar", "center",
           "vaga", "balans", "ćelija", "celija", "ćelije",
           "celije", "cell", "neuron", "neuroni", "sinapsa",
           "sinapse", "synapse", "dendrit", "akson", "axon",
           "dnk", "dna",
           "šum", "duša", "greška", "zaštita",
           "flesh", "full root", "master maind", "kvantni kubit", "kubit",
           "šušti", "uho", "školjka", "gravitacija", "rastvara", "prolaz")
najduzi_prvi = sorted(pojmovi, key=len, reverse=True)
pojmovi_b = {p.encode("utf-8"): p for p in pojmovi}
uzorak = re.compile(
    b"|".join(re.escape(p.encode("utf-8"))
              for p in najduzi_prvi))

def jedan_fajl(f):
    pojava = {p: 0 for p in pojmovi}
    fajlova = {p: 0 for p in pojmovi}
    samo_razmaci = []
    sadrzaj = open(f, "rb").read().lower()
    
    
    if not sadrzaj.strip():
        samo_razmaci.append(f)
    nadjeno_u_fajlu = set()
    for pogodak in uzorak.finditer(sadrzaj):
        pojam = pojmovi_b[pogodak.group()]
        pojava[pojam] += 1
        nadjeno_u_fajlu.add(pojam)
    if "istrajnost" in nadjeno_u_fajlu:
        nadjeno_u_fajlu.add("trajnost")
    for pojam in nadjeno_u_fajlu:
        fajlova[pojam] += 1
    return pojava, fajlova, samo_razmaci