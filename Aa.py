# KOPIRAJ RAZLIKU BEZ TOKEN FAJLOVA qp = 1
import os, shutil
qp = 1
token = set()
with open(os.path.join("..", "token_fajlovi.txt"), encoding="utf-8", errors="ignore") as f:
    for linija in f:
        ime = os.path.basename(linija.strip())
        if ime:
            token.add(ime.lower())
kopirano = 0
preskoceno = 0
with open(os.path.join("..", "razlika_git.txt"), encoding="utf-8", errors="ignore") as f:
    for linija in f:
        dijelovi = linija.strip().split()
        if not dijelovi:
            continue
        putanja = dijelovi[-1]
        ime = os.path.basename(putanja)
        if ime.lower() in token or ime in ("razlika_git.txt", "token_fajlovi.txt"):
            preskoceno += 1
            continue
        izvor = os.path.join("..", ime)
        if os.path.isfile(izvor):
            shutil.copy2(izvor, ime)
            kopirano += 1
print("[IZVJESTI] kopirano", kopirano, "preskoceno token", preskoceno, "qp =", qp)
