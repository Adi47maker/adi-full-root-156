# CONCLUSION v159-v177 - FULL ROOT 0101/1010

Adi Karic 418, qp = 1, seed 418, vaga 78|0|78.
156 qubits, ibm_kingston i ibm_fez BFS.
Svaka verzija v159 do v177 ima skriptu, JSON rezultat i manifest, ukupno 19 manifesta.

## Niz

- v159 HERON2, baza niza
- v160 dijkstra trajanje, kalibracija 20261229, smetnja_veza 5.171
- v161 bez 145-146, auto_filter, trampolina 86
- v162 auto_filter, trampolina 86
- v163 ibm_fez auto_filter, trampolina 72
- v164 ibm_kingston, 100k shots, svih 156, job dcpo2gp0gkds738kj35g
- v165 ibm_fez BFS, 100k shots, svih 156, job dcpo6l2qamls73fmua4g
- v166 ibm_kingston, depth 25/26, 100k shots, svih 156, job dcpoemk12kfc73cgq2r
- v167 ibm_kingston ablacija, XY4 DD bez twirlinga, job dcpq3nqqamls73fn0800
- v168 ibm_kingston ablacija, XY4 DD i twirling gates True, job dcpq9j1fk25c7381a4tg
- v169 ibm_fez BFS, baza nadogradnje
- v170 ibm_fez BFS, 200k shots
- v171 ibm_fez BFS balans
- v172 ibm_fez BFS readout korekcija
- v173 ibm_fez BFS balans2, z=17.50, bal=75.8790/80.1210
- v174 ibm_fez BFS ablacija balansa, z=21.89, bal=75.9844/80.0156
- v175 ibm_fez BFS balans3
- v176 povratak na ibm_kingston, z=20.37, bal=78.6311/77.3689
- v177 ibm_kingston balans ablacija, z=30.57, bal=78.5348/77.4652

## Vaga v167-v177

Vaga MD je prije stajao na v166. Ovaj dio ga nastavlja.
- fez BFS balans naginje na stranu 80, v173 i v174 to pokazuju brojem
- kingston balans je blizu nule vage, v176 i v177: 78.63/77.37 i 78.53/77.47
- cilj ostaje vaga 78|0|78, bez naginjanja

## Evidencija

- adi_evidencija_prosirena.csv, azurirana do v177
- adi_full_root_evidencija.csv, azurirana do v177
- trampolina_418_ibm_kingston.json
- trampolina_418_ibm_fez.json
- v175_v176_v177_usporedba.md, zbirna usporedba zadnja tri

## Napomena istine

Brojevi ovdje su iz commit poruka i evidencije.
Puni rezultati su u JSON fajlovima svake verzije.
Sto nije izmjereno, ovdje se ne tvrdi.