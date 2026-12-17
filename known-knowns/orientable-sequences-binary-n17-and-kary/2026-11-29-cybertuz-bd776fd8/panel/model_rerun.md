# Riesame post-fix D2 — taglio di sottotour corretto e claim di ottimalità (4 celle)

**Verdetto: pass: true** (riga finale).

Mandato: da revisore del difetto D2 (panel/model_kary.md), verificare (a) la forma del
taglio applicato, (b) il log del rerun, (c) che lo status Optimal col taglio corretto
licenzi i claim di ottimalità e i nuovi upper bound, (d) ogni altro controllo utile.
Package: `outbox/2026-11-29-cybertuz-bd776fd8`.

---

## (a) Il taglio applicato è esattamente la forma proposta — CONFERMATO

`how-we-built-it/solver.py`, righe 289–295 (unico sito di taglio di sottotour del file;
verificato con grep su tutte le `h.addRow`: solo le righe x=in-degree/out-degree a 152/155,
la coppia a 164, il taglio a 292):

```python
others = [x_id[u] for u in S if u != w0]
h.addRow(0.0, inf, len(rows_i) + 1 + len(others),
         rows_i + [x_id[w0]] + others,
         rows_v + [-1.0] + [1.0] * len(others))
```

Restringe a `Σ_{δ+(S)} y − x_{w0} + Σ_{u∈S∖{w0}} x_u ≥ 0`, cioè
**`Σ_{u∈S,v∉S} y_{u,v} ≥ x_{w0} − Σ_{u∈S∖{w0}} x_u`**: segni e convenzioni coincidenti
con il fix proposto nel mio report D2 (−1 su x_{w0}, +1 su ogni altro x di S, LHS = archi
uscenti da S). La forma ingenua (`x_{w0}` da solo) non è più presente da nessuna parte.

Validità del taglio (ricontrollo formale del revisore, soluzioni integrali = un solo ciclo C):
- w0 ∉ C: x_{w0}=0, RHS ≤ 0, LHS ≥ 0 ✓;
- w0 ∈ C, C ⊄ S: LHS ≥ 1 (C deve uscire da S), RHS = 1 − (#selezionati in S∖{w0}) ≤ 1 ✓;
- w0 ∈ C, C ⊆ S: |C| ≥ 2 (self-loop impossibile: costringerebbe u a stringa costante =
  palindromo, non è un vertice), quindi RHS = 1 − (|C|−1) ≤ 0 ✓ — questo è proprio il caso
  che rendeva invalido il vecchio taglio.

Il taglio è quindi valido per ogni soluzione ammissibile del problema single-cycle: non
esclude mai l'ottimo. (Nota: per S = {w0} singleton il taglio resta valido; l'`assert
rows_i` residuo è ora superfluo per la validità, resta come crash-safety.)

Integrità: `sha256sum -c SHA256SUMS` → tutti OK; `solver.py` è byte-identico alla copia
aggiornata `runs/2026-11-27-1739/src/orientable_solver.py` (diff vuoto).

## (b) Log del rerun — CONFERMATO

`how-we-built-it/optimality_rerun_d2.log` (8491 righe filtrate; driver
`rerun_optimal_d2.py` con `win_target=None, wall_budget=None` → nessun early stopping):

| Cella | DONE line | Solving report finale | RESULT |
|---|---|---|---|
| (4,4) | iter 18, period=106, bound=106.0, cuts=41, 4.3 s | Status Optimal, Primal 106, Dual 106, Gap 0% | proven_optimal=true, optimal=true, checker VALID, checker_ok=true |
| (3,6) | iter 40, period=309, bound=309.0, cuts=131, 27.6 s | Optimal, Primal 309, Dual 309, 0% | come sopra |
| (3,8) | iter 83, period=3030, bound=3030.0, cuts=459, 5946 s | Optimal, Primal 3030, Dual 3030, 0% | come sopra |
| (5,5) | iter 1052, period=1430, bound=1430.0, cuts=5441, 31024 s | Optimal, Primal 1430, Dual 1430, 0% | come sopra |

Nessuna riga MERGED/WIN-CYCLE/DEADLINE in tutto il log: tutte e quattro le celle sono
uscite dal ramo single-cycle (period = bound = objective).

Le righe RESULT non includono la sequenza (limite del driver, non un errore): ho quindi
validato le sequenze pubblicate in `object/kary_records.jsonl` per le quattro celle con
**due checker indipendenti miei** (terza implementazione verbatim della Definition 1.2 +
`verify2.check2` con `alphabet_size=k`): tutte e quattro VALID con periodo esatto
(106/309/3030/1430), nessuna finestra palindromica, nessun simbolo fuori alfabeto.
Coerenza con i periodi dichiarati nel log: ✓.

**Riproduzione fresca** (contro il rischio log non autentico): ho rieseguito col solver
spedito `(4,4)` → period 106, bound 106.0, iters 18, cuts 41 (3.9 s) e `(3,6)` → 309,
309.0, iters 40, cuts 131 (24.4 s): iterazioni e tagli identici a log, tempi coerenti.
Le due celle grandi non sono state rieseguite (fuori mandato); per esse vale l'audit del
log + l'argomento di (c).

## (c) Optimal + taglio valido ⟹ ottimalità provata — SÌ

Catena: (i) tagli validi ⟹ ogni soluzione single-cycle pair-ammissibile resta ammissibile
nel modello con tagli ⟹ l'ottimo del modello con tagli = ottimo vero del problema
single-cycle; (ii) status MIP `Optimal` con dual bound 106/309/3030/1430 = primal ⟹
l'ottimo del modello con tagli è esattamente il periodo trovato; (iii) quindi il periodo
è ottimo per il problema single-cycle, indipendentemente dal percorso di uscita
(qui single-cycle puro). I due illesi del mio report originario restano validi:
il modello è equivalente alla Definition 1.2 (model_kary.md §1) e ogni ciclo di supporto
pair-ammissibile è una soluzione valida.

Conseguenza sui bound: i valori "pubblicati" citati (112, 315, 3096, 1450 da Table 7 di
arXiv:2507.02526) coincidono con quelli registrati **prima** del fix in tre file indipendenti
del run (`win_4_4.json`: upper_bound_2507T7=112; `attack_kary.py` CELLS: 315/3096/1450;
ora `INDEX.csv` righe 11–14 con la dicitura dell'abbassamento 112→106, 315→309, 3096→3030,
1450→1430). La trascrizione della Table 7 è dato esterno che non posso verificare contro
l'articolo, ma è internamente coerente in tutti i file del run e i nuovi bound (106, 309,
3030, 1430) sono ora dimostrati dal rerun.

## (d) Rischi residui

- **D1 (try_merge_cycles)**: irraggiungibile (dimostrazione in model_kary.md) e comunque
  non percorsa da questi run (nessuna riga MERGED). Nessun impatto.
- **D3/D4 (verify2 p<n−1, alfabeto nei CLI)**: non toccano questi claim — la validità qui
  poggia sul modello e sui miei checker indipendenti, che passano alfabeto esplicito.
- **Log completo non spedito** (4.4 MB nell'archivio del run): non verificabile dal
  pacchetto; non portante, grazie alla riproduzione fresca esatta di (4,4) e (3,6).
- **Tempistiche**: (3,8) 5946 s e (5,5) 31024 s sono plausibili per la crescita osservata
  ((4,4)→(3,6) ~6×) e per la complessità del cutting-plane; non ho elementi contrari.
- Restano aperti i difetti non bloccanti D3/D4/D5 segnalati in model_kary.md (robustezza),
  nessuno dei quali incide su questi claim.

## Conclusione

Il fix D2 è applicato nella forma esatta proposta, è valido, e il rerun senza early
stopping ristabilisce l'ottimalità per le quattro celle: i quattro claim
`proven_optimal` sono ora giustificati e i quattro upper bound pubblicati possono
scendere a 106, 309, 3030, 1430.

pass: true
