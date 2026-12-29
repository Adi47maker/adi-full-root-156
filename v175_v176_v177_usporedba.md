# FULL ROOT 0101/1010 - Usporedba v175, v176 i v177 (qp = 1)

- **Autor / ID:** Adi Karić 418 (`110100010`), Sarajevo (`Adi47maker/adi-full-root-156`)
- **Parametri:** `qp = 1`, `swap = 0`, `shots = 100000`, otključan kubit `32`, bez uklanjanja slabih kubita
- **Prag istine:** `F < 0.5 -> NIJE_DOKAZANO` (višepartijska zapletenost nije dokazana)

## Zbirna tablica

| Verzija | Backend | Job ID | F | z-score | Hamming (kor.) | sm_veza | Balans (1 / 0) | Status |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| v175 | ibm_fez | dcprcgs12kfc73cgt990 | 0,251215 | 2,74 | 9,6442 (7,2312) | 6,2387 | 76,1121 / 79,8879 | NIJE_DOKAZANO |
| v176 | ibm_kingston | dcprfoiqamls73fn1ug0 | 0,25 | 20,37 | 10,6405 (8,7293) | 0 | 78,6311 / 77,3689 | NIJE_DOKAZANO |
| v177 | ibm_kingston | dcprlniqamls73f | 0,25 | 30,57 | 10,1582 (8,6236) | 0 | 78,5348 / 77,4652 | NIJE_DOKAZANO |

## Nalazi

- Povratak na `ibm_kingston` (`v176` -> `v177`) spustio je `sm_veza` na `0` i podigao `z-score` na `30,57` (naspram `v175` na `ibm_fez`: `sm_veza = 6,2387`, `z = 2,74`).
- Najbliži balans ciljnoj vagi `78=78` postignut je u `v177` (`78,5348 / 77,4652`).
- `open-instance` kvota je na `0.00 RUs` do reseta (`1/23/27, 6:13 PM`); nova hardverska mjerenja (`v178`+) čekaju reset ili drugu instancu.
