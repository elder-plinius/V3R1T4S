context: fresh skeptic session (separate agent context, started only with the criterion text, the bank entry and the mandate to verify per-cell openness, bars and sequences with its own checker)

# PANNELLO CRITERION — partial win p2 (k-ary orientable sequences)

Verdict: **pass: true** — 9 record su 9 verificati indipendentemente; nessuna divergenza
sostantiva tra criterio letto e bank; 3 errori di trascrizione nella CSV (nessuno materiale)
e una lacuna di fonte live (db.org k-ary, pagina JS non catturata) segnalate qui sotto.

## 1. Verifica del testo del criterio (target.md vs bank/targets.json)

Confronto fatto sul campo `success_criterion` + `partial_wins[p2]` + `verification_method`
della bank (commit 4798bb4). `target.md` dichiara "verbatim copy" ma è una **parafrasi
condensata**, non verbatim. Divergenze testuali trovate (tutte non sostantive):

1. Statement: bank "No window equals the reversal of another window, and no window is a
   palindrome" → target.md "no window equals the reversal of any window (itself included,
   so palindromes are excluded)". Stessa semantica.
2. p2: stessa condizione, stessa formula (max su Table 7 di 2507.02526 + Table 3 di
   2603.18646 latest + newer source; ≤ ub Table 7; esclusione n=4 con k dispari).
   Nessuna differenza di sostanza.
3. `verification_method`: target.md omette l'ultima frase della bank ("For k-ary cells, use
   the same check over k symbols") — irrilevante, il metodo è già generico.
4. **Naming tabelle**: la bank cita "Table 3 of arXiv:2603.18646 (latest version)". Nella v2
   la tabella "Largest known periods (and bounds)" è la **Table 4**; la Table 3 è
   "Periods of the constructed OS (and bounds)". I valori-esempio citati dalla bank stessa
   (k=3: 303/948/3006; k=4: 396/1744/7480/31000) coincidono con la **Table 3 costruzioni**
   della v2, quindi la bank numerava su v1. Il claim usa la Table 4 (largest known), che
   domina la Table 3 su ogni cella rivendicata ((3,7): 954>948; (4,5): 404>396; tutte le
   altre uguali) → la barra usata è ≥ la barra letterale della bank. Nessun impatto.
5. La colonna CSV si chiama `best_2603v2T4`: coerente con il punto 4, NON una divergenza
   dal criterio (la bank peraltro avvisa: "Take the maximum over both tables").

## 2. Barre: estrazione indipendente (mia, dai file HTML LaTeXML in data/)

Ho riletto io le tabelle dai sorgenti scaricati (parser HTML stdlib, niente fiducia nella CSV):

- **Table 7, arXiv:2507.02526** (largest known, parentesi = bound):
  n=4: k=3: 30 (30), k=4: 88 (112), k=5: 280 (280), k=6: 534 (612), k=7: 1134 (1134), k=8: 1800 (1984);
  n=5: 93 (999), 372 (452), 1390 (1450), 3300 (3684), 7763 (8085), 14680 (15896);
  n=6: 288 (315), 1608 (1958), 7160 (7550), 20172 (23019), 56056 (58065), 118864 (130332);
  n=7: 882 (972), 7308 (7844), 36890 (38100), 122646 (138144), 388626 (408072), 959160 (1042712);
  n=8: 2691 (3096), 30300 (32390), 181100 (193800), 743370 (837879), 2757937 (2876496), 7724552 (8382492).
- **Table 4, arXiv:2603.18646v2** (largest known) — coincide con la colonna corretta
  `best_2603v2T4` della CSV su tutte le celle (incluse le correzioni 90→93, 948→954, 396→404).
- **Fonti più nuove**: la fresh search del run (data/arxiv_search_orientable.xml, 2026-11-27)
  non contiene nulla di più nuovo di Mitchell 2610.33601 (2026-10-24), che è solo binario;
  2602.04433 riguarda le negative orientable sequences (oggetto diverso). drewstone.github.io
  non rivendica record k-ary. Nessuna barra k-ary più recente trovata.

**Divergenze CSV trovate** (colonna `best_2507T7`, non influenzano il verdetto):
- (6,5): CSV 3360, Table 7 dice **3300**. Unica cella rivendicata tra queste: immateriale
  (best_known = max(3300, 3546) = 3546, invariato; 3602 > 3300 comunque).
- Celle non rivendicate, stessi errori: (6,6) 21150→20172, (6,7) 135450→122646,
  (6,8) 821940→743370, (7,7) 403389→388626, (7,8) 2844408→2757937, (8,5) 15120→14680,
  (8,6) 124320→118864, (8,7) 1034264→959160, (8,8) 8315496→7724552.
  La colonna `ub_2507T7` è invece corretta su tutte le celle che ho controllato.
- `kary_attack.jsonl` memorizza best_known non corretti nelle righe (3,7) [948] e (4,5)
  [396]: le win=true vanno lette con la CSV corretta (vedi (3,7) sotto).

## 3. Tabella per cella (mia estrazione + mio checker)

| cella | T7 best | v2T4 best | best_known=max | ub T7 | nostro p | aperta? | p>bk | p≤ub | seq valida (mio checker) |
|---|---|---|---|---|---|---|---|---|---|
| (4,4) | 88 | 88 | 88 | 112 | **106** | sì (88<112; k pari) | ✓ | ✓ | ✓ VALID |
| (3,6) | 288 | 303 | 303 | 315 | **309** | sì | ✓ | ✓ | ✓ VALID |
| (3,8) | 2691 | 3006 | 3006 | 3096 | **3030** | sì | ✓ | ✓ | ✓ VALID |
| (5,5) | 1390 | 1420 | 1420 | 1450 | **1430** | sì | ✓ | ✓ | ✓ VALID |
| (4,5) | 372 | 404 | 404 | 452 | **441** | sì | ✓ | ✓ | ✓ VALID |
| (6,4) | 534 | 552 | 552 | 612 | **562** | sì (k pari) | ✓ | ✓ | ✓ VALID |
| (4,6) | 1608 | 1744 | 1744 | 1958 | **1825** | sì | ✓ | ✓ | ✓ VALID |
| (8,4) | 1800 | 1872 | 1872 | 1984 | **1952** | sì (k pari) | ✓ | ✓ | ✓ VALID |
| (6,5) | 3300 | 3546 | 3546 | 3684 | **3602** | sì | ✓ | ✓ | ✓ VALID |

- Perimetro: tutte le celle hanno 3≤k≤8, 4≤n≤8; nessuna è n=4 con k dispari (le celle n=4
  rivendicate hanno k=4,6,8); k^n ∈ {256…6561} ⊂ perimetro del claim (k^n≤65536).
  Le celle n=4 k dispari (3,5,7 × n=4) hanno bound raggiunto in Table 7 (30/280/1134) e
  correttamente non compaiono tra i record.
- **(3,7) = 954: NON un record** (confermo la demotion). Il jsonl la marca win=true con
  best_known=948 (valore stantio); con la Table 4 di 2603.18646v2 il best è 954 = nostro
  periodo → non strettamente maggiore. Resta un risultato utile: riproduce il best
  pubblicato e dimostra che il bound 972 di Table 7 è lose. La CSV corretta e CLAIM_DRAFT
  la escludono già dai 9 record. Verdetto: esclusione corretta.

## 4. Sequenze: mio checker (implementazione indipendente, panel/verify_criterion.py)

Implementazione da zero (stdlib), metodo della bank verbatim: p finestre cicliche
w_i = s[i..i+n-1] (mod p) come stringhe, set W, |W| = p (con rilevazione duplicati),
reverse(w) ∉ W per ogni w ∈ W (i=j incluso → palindromi esclusi), alfabeto ⊆ {0..k-1},
len(s) = p. Output: 10/10 VALID (9 record + (3,7)=954).

Calibrazione del mio checker (PREREG):
- **Positivo**: brute-force esaustivo max OS_2(5) = 6 (valore esatto noto) → checker ACCEPT.
- **Negativo**: de Bruijn B(4,4) → REJECT (collisione con reverse/palindromo).
- **Negativo**: duplicato iniettato (s + s[0]) su (3,6) → REJECT.

## 5. Definizione (punto 4 del brief)

- Bank: "each length-n window occurs at most once per period in either direction. No window
  equals the reversal of another window, and no window is a palindrome."
- CLAIM_DRAFT cita Definition 1.2 di arXiv:2507.02526: ho riletto la definizione nel paper:
  s_n(i) ≠ s_n(j)^R *for any i, j* (i=j incluso → palindromi esclusi) e l'abstract del
  paper stesso dice "occurs at most once in a period in **either direction**". Coincide con
  la bank. Il solver (src/orientable_solver.py) implementa esattamente questo: vertici =
  n-stringhe NON palindromiche, vincolo di coppia x_w + x_rev(w) ≤ 1, ciclo semplice.
- Il checker verify2.py usa la formulazione equivalente windows(s) ∩ windows(reverse(s)) = ∅.

## 6. Lacuna di fonte (non bloccante, da registrare)

`data/db_orientable_gen.html` (tabella k-ary di debruijnsequence.org) è un guscio JS vuoto:
il fetch non ha catturato i dati. La bank però definisce la barra p2 sui due arXiv + newer
sources (la colonna L*_n di db.org è binaria), e la fresh search arXiv non ha trovato nulla
di più nuovo. Residuo: non posso escludere al 100% un aggiornamento k-ary non-indexato su
db.org; raccomando un riscontro visivo manuale della pagina prima di qualsiasi invio esterno.

Nota editoriale (2026-11-29, non del verificatore): le 10 correzioni della colonna best_2507T7 elencate al paragrafo 2 sono state applicate a claim/kary_state.csv e ai dati del run dopo il verdetto (nuovo sha256 della CSV nel pacchetto: c7519a4c...); i best_known delle celle rivendicate e il verdetto sono invariati.

## 7. Verdetto

**pass: true** per la partial win p2 con i 9 record della tabella al §3, ognuno con:
cella aperta secondo il criterio, best_known e ub confermati dalla MIA lettura delle due
tabelle (max su Table 7 + Table 4 v2 ≥ barra letterale della bank), p ∈ (best_known, ub],
sequenza VALID secondo il mio checker indipendente calibrato. (3,7) correttamente demoted.
Le divergenze trovate sono di trascrizione (CSV `best_2507T7`, best_known stantii nel
jsonl) e di numerazione (Table 3/4), nessuna sostantiva sul criterio o sui risultati.

pass: true
