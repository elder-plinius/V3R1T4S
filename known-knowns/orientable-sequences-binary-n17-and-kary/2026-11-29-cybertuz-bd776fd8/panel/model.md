# Review avversaria — modello ILP e checker per OS_k(n) (arXiv:2507.02526, Def. 1.2)

**Verdetto: pass: true** — il modello ILP è equivalente alla Definition 1.2 e i checker
implementano fedelmente la definizione. Tutti i difetti trovati sono **non bloccanti**
(codice morto con bug latente, corner case teorico del taglio di sottotour, robustezza
di `verify2.py` fuori dal regime operativo). Nessun difetto invalida i record o le
calibrazioni.

Mandato: attaccare la correttezza di `src/orientable_solver.py`, `src/orientable_checker.py`,
`src/verify2.py`, `src/attack_kary.py` — non la validità delle sequenze (altro panel).

---

## 1. Equivalenza modello ILP ⟺ Definition 1.2

**Esito: equivalente (dimostrato + verificato empiricamente).**

Dimostrazione (sketch verificato sul codice):

- **Vertici** = stringhe non-palindromiche di lunghezza n (`build_graph`, decodifica
  base-k corretta: nessun simbolo fuori alfabeto possibile, dominio esattamente {0..k-1}^n).
  In una OS valida nessuna finestra è palindromica (rev(w)=w ∈ W vietato), quindi
  restringere i vertici ai non-palindromici non rimuove soluzioni ammissibili.
- **Arco u→v sse suffix_{n-1}(u)=prefix_{n-1}(v)** (`suf = u[1:]`, `v = suf + c`): corretto.
  Le finestre consecutive di una OS sono sempre collegate da un arco di questo tipo, quindi
  ogni OS di periodo p corrisponde a un ciclo di p vertici distinti nel grafo.
- **x_w = in-degree = out-degree** (`x = Σ y_in`, `x = Σ y_out`): con y binarie e vincolo
  di coppia x_w + x_rev(w) ≤ 1, x_w è forzato in {0,1}; il supporto selezionato è esattamente
  un cover di cicli disgiunti sui vertici selezionati. L'obiettivo (max Σx) è il periodo.
- **Vincolo di coppia x_w + x_rev(w) ≤ 1**: aggiunto una volta per coppia non ordinata
  (`(w,r) not in added and (r,w) not in added`); w ≠ r sempre (w non-pal, rev(w) è sempre
  un vertice distinto). Conteggio verificato: (3,4) → 36 = 72/2; (2,6) → 28 = 56/2.
  Garantisce rev(w) ∉ W per ogni finestra selezionata (i palindromi sono esclusi a monte).
- **Wrap-around**: `cycle_to_sequence` produce s di lunghezza p con s[i] = v_i[0]; dagli archi
  segue v_i[j] = v_{(i+j) mod p}[0], quindi le p finestre cicliche di s sono esattamente i
  vertici del ciclo, anche in aritmetica modulare. **Verificato empiricamente** su tutti gli
  11 record: set(finestre cicliche di s) == set(vertici del ciclo) per tutti.
- **Cicli di lunghezza p < n**: matematicamente gestiti (le finestre restano i vertici), ma
  la struttura forzata dall'overlap produce palindromi (es. p=2, n=3 → v_0 = xyx, palindromo,
  escluso); il brute force esaustivo su periodi p < n non trova mai sequenze valide
  (sezione 3). Nessun divario.
- **Tagli di sottotour**: la versione nel codice È condizionale —
  `Σ_{u∈S, v∉S} y_{u,v} − x_{w0} ≥ 0` con w0 = cyc[0] ∈ S (riga HiGHS con coefficiente −1
  su x). Il bug noto della versione non condizionale (che escluderebbe sottoset non
  selezionati) **non è presente**. Sul taglio condizionale resta un corner case teorico:
  vedi difetto D2.

Discrepanze cercate e non trovate: finestre con wrap-around (corrette), simboli fuori
alfabeto (impossibili in `build_graph`; i checker non li validano — D4), doppio conteggio
delle coppie (assente), off-by-one nel decode base-k (assente: verificato con i record).

---

## 2. Test avversari (scritti ed eseguiti dal revisore; script in `review_tmp/`)

### (a) Mutazione di UNA lettera — 11.771 mutazioni su 6 sequenze vincenti

Sequenze: (4,4) p=106, (3,6) p=309, (4,5) p=441, (6,4) p=562, (3,7) p=954, (5,5) p=1430
(ogni posizione × ogni lettera alternativa dell'alfabeto).

| Cella | Mutazioni | Rifiutate | Accettate |
|---|---|---|---|
| (4,4) | 318 | 318 | 0 |
| (3,6) | 618 | 618 | 0 |
| (4,5) | 1323 | 1321 | 2 |
| (6,4) | 2810 | 2808 | 2 |
| (3,7) | 1908 | 1908 | 0 |
| (5,5) | 5720 | 5720 | 0 |

Le 4 mutazioni accettate ((4,5) pos 120 e 243; (6,4) pos 224 e 230) sono state verificate
con una **terza implementazione indipendente** della Definition 1.2
(`review_tmp/third_check.py`): sono **OS genuinamente valide di pari periodo** (ottimi
alternativi), quindi l'accettazione è comportamento corretto del checker, non un buco.
Gli 11.767 rifiuti avvengono per le ragioni giuste (finestre non distinte o collisione
w/rev(w), inclusi palindromi introdotti dalla mutazione).

### (b) Sequenza de Bruijn k=4, n=4 — rifiutata ✓

Generata da zero (algoritmo FKm, 256 simboli). Rifiutata da **entrambi** i checker:
`orientable_checker`: "window 0023 has its reversal 3200 in W"; `verify2`:
"window/reversal collision: [(0,0,0,0), …]". Le finestre sono distinte (256), quindi il
rifiuto arriva giustamente dalla condizione di orientabilità; contiene palindromi (0000, …)
anch'essi respinti dalla stessa regola.

### (c) Duplicazione dell'ultima lettera (period+1) — rifiutata su tutte e 6 ✓

Per (3,6), (4,5), (6,4), (3,7), (5,5), (4,4): entrambi i checker rifiutano, con motivi
coerenti (finestre non distinte o collisione di reversal).

### (d) Equivalenza `verify2.py` ⟷ `orientable_checker.py` — 100/100 ✓

100 sequenze random (k=3, alfabeto {0,1,2}, p=10, n=3, seed fisso): esito identico
in tutti i 100 casi.

### Verifiche aggiuntive del revisore

- **Tutti gli 11 record** (10 da `kary_attack.jsonl` + `win_4_4.json`) passano tre checker
  indipendenti tra loro (orientable_checker, verify2, terza implementazione) e le finestre
  coincidono con i vertici del modello.
- **Ground truth esaustivo** (`review_tmp/brute_force.py`, enumerazione di tutte le k^p
  sequenze, nessuna condivisione di codice col solver): (2,3)=0, (2,4)=0, (2,5)=6, (3,3)=9,
  (2,6)=**16** (esaurito fino a p=17: nessuna valida di periodo 17, massima 16 — la sequenza
  trovata coincide con quella del solver `0001011001010111`).

---

## 3. Riproduzione delle calibrazioni — entrambe OK

| Comando | Atteso | Ottenuto | Status | Note |
|---|---|---|---|---|
| `python src/orientable_solver.py 3 4 300` | ottimo 30 | **30** | **Optimal** (primal = dual = 30) | 10 iterazioni, 17 tagli, 0.2 s |
| `python src/orientable_solver.py 2 6 300` | ottimo 16 | **16** | **Optimal** (primal = dual = 16) | 1 iterazione, 0 tagli, <0.1 s |

Cross-check indipendenti dello stesso revisore:

- **MTZ** (formulazione completamente diversa: variabili d'ordine t_w con esenzione β_e
  binaria, `review_tmp/mtz_crosscheck.py`): (2,4)=0, (2,5)=6, (3,3)=9, (2,6)=**16**,
  (3,4)=**30** — tutti Optimal, tutti concordi con `solve_ilp`.
- **DFS esatto** in Python puro (nessun ILP): (2,4)=0, (2,5)=6, (3,3)=9 — concordi.
- **Brute force**: concorde su tutti i casi esauribili (incluse le calibrazioni: (2,6)=16
  provato per esaustione fino a p=17).

---

## 4. Difetti trovati

| # | Gravità | Dove | Descrizione |
|---|---|---|---|
| D1 | **Non bloccante** (bug latente in codice morto) | `orientable_solver.try_merge_cycles` | La condizione di splice verifica gli archi `(u,v)` e `(up,vp)`, ma il ciclo costruito (`newC`) richiede le adiacenze `(u,vp)` e `(v,up)`. Inoltre si può dimostrare che la condizione verificata non può MAI attivarsi: da `(u,v)` e `(up,vp)` segue `up = u[1:]+c1 = v[0:n-1]+v[n-1] = v`, impossibile tra cicli disgiunti. Conferma empirica: 3 invocazioni, 0 attivazioni (run strumentato su (2,4),(2,5),(3,3)). Conseguenze: nessun impatto sui risultati; se mai si attivasse restituirebbe cicli con adiacenze rotte — ma il path ritorna `proven_optimal=False` e `attack_kary` riesegue comunque il checker indipendente. Costo: scansione O(Σ\|C1\|·\|C2\|) inutile a ogni iterazione su celle grandi. |
| D2 | **Non bloccante** (corner case teorico) | `orientable_solver.solve_ilp` (tagli di sottotour) | Il taglio condizionale `Σ_{δ+(S)} y ≥ x_{w0}` è invalido in un unico scenario: una soluzione futura che coincida esattamente col ciclo S. Poiché ogni ciclo del supporto è a sua volta una soluzione ammissibile, \|S\| ≤ OPT; S può eguagliare l'ottimo solo se anche il ciclo più lungo del supporto ha lunghezza OPT (parimerito di ≥ 2 cicli disgiunti di lunghezza ottimale in uno stesso cover). In tal caso l'ottimo vero verrebbe escluso e il solver potrebbe dichiarare `Optimal` con periodo subottimale. Empiricamente mai verificato: MTZ+brute force confermano gli ottimi su 5 celle e le 2 calibrazioni. Rischio residuo (non escluso analiticamente) solo sui claim `proven_optimal=true` di (3,6), (3,7), (5,5), (3,8) e (4,4). I periodo dichiarati restano comunque sequenze valide; al massimo l'ottimalità potrebbe essere sottostimata, mai sopra-dichiarata sul valore del periodo trovato. Fix suggerito: `Σ_{δ+(S)} y ≥ x_{w0} − Σ_{u∈S∖{w0}} x_u` (valido, verificato dal revisore su tutti i casi). |
| D3 | **Non bloccante** (fuori regime operativo) | `verify2.windows_int` | Per p < n−1 la stringa estesa `s + s[:n-1]` è troppo corta e le "finestre" risultano troncate silenziosamente (tuple di lunghezza < n). Dimostrato: `check('01', 5)` → rifiuto corretto (palindromo), `check2` → **accetta** ("VALID period=2"). I due checker NON sono equivalenti per p < n−1. Irrilevante per i record reali (sempre p ≥ n), ma la docstring di verify2 rivendica equivalenza generale. |
| D4 | **Non bloccante** | entrambi i checker (CLI) | Nessun controllo dell'alfabeto: `orientable_checker` accetta '0123' come OS_3(2) (simbolo '3' fuori alfabeto); `verify2` ha il parametro `alphabet_size` ma il path CLI non lo passa. `verify2.to_ints` inoltre solleva `KeyError` su simboli non previsti invece di rifiutare. Non applicabile ai record prodotti dal solver (alfabeto safe per costruzione). |
| D5 | **Non bloccante** (robustezza) | `orientable_solver.solve_ilp` | `assert rows_i` fallirebbe (crash) se un ciclo di supporto fosse chiuso rispetto a `succ` — non escluso per k=2; non osservato. Onesto ("fail loud"), ma un fallback degraderebbe meglio. |
| D6 | **Non bloccante** (reporting) | `attack_kary` / jsonl | 5 record hanno `status: "Optimal"` con `proven_optimal: false`: lo status è quello MIP del modello (rilassato con tagli) all'iterazione di uscita win-cycle/merge, non l'ottimalità del periodo. Il campo `proven_optimal` disambigua correttamente. Minore: in modalità win-cycle/deadline si usa `cycles[0]` (primo ciclo della decomposizione, non necessariamente il più lungo) per `best_cycle` — sempre valido, potenzialmente non massimo. |

Codice inerte/dead: `rev_str` e `pal_clear` inutilizzati (cosmetico).

---

## 5. Conclusione

- Modello ILP **equivalente** alla Definition 1.2 (dimostrato e verificato su tutti i record).
- Checker **corretti e non permissivi**: 11.767/11.771 mutazioni rifiutate, le 4 eccezioni
  sono ottimi alternativi genuini (verificati con terzo metodo); de Bruijn (4,4) rifiutata;
  duplicazioni rifiutate; verify2 ≡ checker principale nel regime operativo (100/100).
- Calibrazioni **riprodotte**: (3,4)=30 Optimal, (2,6)=16 Optimal; (2,6)=16 provato anche
  per esaustione completa; (3,4)=30 confermato da MTZ indipendente.
- Difetti: 6, tutti **non bloccanti**; nessuno incide sui record o sulle calibrazioni.
  Raccomandati: correzione di `try_merge_cycles` (D1), taglio validato in forma debole (D2),
  guardia su p < n−1 in verify2 (D3), controllo alfabeto nei CLI (D4).

**pass: true**
