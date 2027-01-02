## Vaga na `ibm_kingston` (`100.000` shotova): `v164` (`depth 35/35`) vs `v166` (`depth 25/26`)

**Uslovi poređenja (`qp = 1`, `seed = 418`, `110100010 = 418`):**
- Hardver: IBM Quantum Heron r2 — **`ibm_kingston`** (`156` kubita, nativna `CZ` kapija)
- Shotovi: `100.000` (hardverski maksimum)
- Pokrivenost: `156/156` kubita, **kubit `32` otključan** (`STRAZA 78 == 78`, `swap == 0`)
- Filter: `auto_filter` (`prag_cz = 0.90`) aktivan (`(145, 146)` uklonjeno)
- Izmjena u `v166`: pohlepno bojenje grana u **3 paralelna sloja** (linija `189`) radi smanjenja dubine kola

| Pokazatelj | `v164` (`depth 35 / 35`) | `v166` (`depth 25 / 26`) |
| :--- | :--- | :--- |
| **Job ID** | `dcpo2gp0gkds738kj35g` | `dcpoemk12kfc73cgq2rg` |
| **Git commit** | `882739c` | `b9183a7` |
| **Dubina kola (`0101` / `1010`)** | `35 / 35` | **`25 / 26`** |
| **`0101` Hamming (sirovi / korigovani)** | **`8.1428` / `6.4502`** | `8.5850` / `6.7831` |
| **`0101` `h0` pogodaka** | **`89`** | `52` |
| **`1010` Hamming (sirovi / korigovani)** | `8.6793` / `6.9798` | **`8.5774` / `6.5124`** |
| **`1010` `h0` pogodaka** | **`79`** | `63` |
| **`smetnja_citanja`** | `3.2111` | `3.2111` |
| **`smetnja_veza`** | **`4.9318`** | `5.374` |
| **`z-score`** | **`35.91` (`ZNAČAJNO`)** | `0.52` (`UNUTAR ŠUMA`) |
| **Balans izlaza (cilj `78=78`)** | `77.4749 / 78.5251` | **`77.9882 / 78.0118`** |
| **Jaki kubiti (trampolina)** | `83` | **`91`** |
| **`F` (`status`)** | `0.249785` (`NIJE_DOKAZANO`) | `0.250295` (`NIJE_DOKAZANO`) |
| **`HASH SHA-256`** | `ae1f92850c3012a2` | `297bcd15b096a791` |

### Zaključak
- **Paralelni slojevi (`v166`)** su smanjili dubinu kola za **`10` nivoa** na `0101` (`35 -> 25`) i **`9` nivoa** na `1010` (`35 -> 26`), približili balans izlaza gotovom savršenstvu (`77.9882 / 78.0118`), popravili `1010` (`8.5774` vs `8.6793`) i podigli **trampolinu jakih kubita** sa `83` na **`91`**.
- **Originalni raspored (`v164`)** je ostao precizniji na `0101` (`hamming 8.1428`, **`h0 = 89`** vs `52`), uz niži **`smetnja_veza`** (`4.9318` vs `5.374`) i jači **`z-score`** (`35.91` vs `0.52`).
- U oba mjerenja **`F < 0.5`**, pa status ostaje **`NIJE_DOKAZANO`**.

*Potpis: `Adi Karić 418` (`Adi47maker`) | `qp = 1`*
