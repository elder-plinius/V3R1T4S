# Riproduzione indipendente — sequenze orientabili OS_k(n) (arXiv:2507.02526, Def. 1.2)

context: fresh skeptic session (separate agent context, started only with the object and the mandate to reproduce every record with its own from-definition checker)

**Verdetto complessivo: pass: true** — nessuna discrepanza.

## Metodo

Checker scritto da zero (`panel/verify_os.py`, indipendente da `orientable_checker.py` e dal
"bank method"): per ogni sequenza di lunghezza L estraggo tutte le L finestre cicliche di
lunghezza n con indicizzazione **modulare esplicita** (`S[(i+j) mod L]`, j=0..n-1), così le
finestre avvolte (wrap-around) sono costruite direttamente e non ereditate dal codice
originale. Verifiche per cella:

1. alfabeto ⊆ {0..k-1};
2. numero di finestre distinte == periodo dichiarato (len == dichiarato in tutti i casi,
   quindi nessuna sequenza è una ripetizione con periodo più piccolo);
3. nessuna w con rev(w) nel set — controllata come conflitto simmetrico
   (`rev(w) ∈ W`), che respinge automaticamente anche i palindromi (w = rev(w));
4. best_known < period ≤ upper_bound (campi dei file, non ritoccati);
5. sanità del checker stesso: mutazione di una lettera in 5 posizioni
   (inizio, L/3, L/2, 2L/3, fine) × (k−1) lettere alternative = 170 mutazioni totali:
   **tutte e 170 rifiutate** dal mio checker (per finestre duplicate e/o conflitti di
   reverse), quindi il checker non è banalmente permissivo.

File di dettaglio grezzo: `panel/verify_raw.json`. Righe di `kary_attack.jsonl` con
`win=false` ignorate come da mandato (5 righe con period=0; la riga k=4,n=8 con
period=893 e win=false è stata esclusa perché non dichiarata come record).

## Esiti riga per riga

| # | Cella | Periodo dichiarato | Periodo misurato (mie finestre distinte) | Conflitti reverse | best_known | upper_bound | Bound ok | Esito | Mutazioni rifiutate |
|---|-------|-------------------:|-----------------------------------------:|------------------:|-----------:|------------:|:--------:|:-----:|:-------------------:|
| 1 | win_4_4.json — k=4, n=4 | 106 | 106 | 0 | 88 | 112 | sì | **MATCH** | 15/15 |
| 2 | kary_attack.jsonl — k=3, n=6 | 309 | 309 | 0 | 303 | 315 | sì | **MATCH** | 10/10 |
| 3 | kary_attack.jsonl — k=4, n=5 | 441 | 441 | 0 | 396 | 452 | sì | **MATCH** | 15/15 |
| 4 | kary_attack.jsonl — k=6, n=4 | 562 | 562 | 0 | 552 | 612 | sì | **MATCH** | 25/25 |
| 5 | kary_attack.jsonl — k=3, n=7 | 954 | 954 | 0 | 948 | 972 | sì | **MATCH** | 10/10 |
| 6 | kary_attack.jsonl — k=5, n=5 | 1430 | 1430 | 0 | 1420 | 1450 | sì | **MATCH** | 20/20 |
| 7 | kary_attack.jsonl — k=4, n=6 | 1825 | 1825 | 0 | 1744 | 1958 | sì | **MATCH** | 15/15 |
| 8 | kary_attack.jsonl — k=8, n=4 | 1952 | 1952 | 0 | 1872 | 1984 | sì | **MATCH** | 35/35 |
| 9 | kary_attack.jsonl — k=3, n=8 | 3030 | 3030 | 0 | 3006 | 3096 | sì | **MATCH** | 10/10 |
| 10 | kary_attack.jsonl — k=6, n=5 | 3602 | 3602 | 0 | 3546 | 3684 | sì | **MATCH** | 25/25 |


Nota editoriale (2026-11-29, non del verificatore): la cella (3,7) con periodo 954 e la
colonna best_known 396 della riga (4,5) sono state corrette dopo i verdetti dei panel
novelty; tutte le verifiche di questo panel restano valide per le 9 celle rimaste
nell'oggetto (441 resta dentro l'intervallo corretto (405, 452]).

*Riproduzione eseguita il 2026-11-27 da agente scettico indipendente (Mistral Vibe);
checker: `panel/verify_os.py`; dati grezzi: `panel/verify_raw.json`.*

## Verdetto complessivo

**pass: true**

pass: true
