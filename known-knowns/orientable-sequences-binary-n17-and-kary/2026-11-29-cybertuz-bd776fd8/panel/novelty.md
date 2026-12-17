# Fact-check barriere k-ary OS_k(n) — run 2026-11-27-1739

context: fresh skeptic session (separate agent context, started only with the claim and the mandate to re-fetch and re-extract the published tables itself and to search for newer sources)

**Verdetto: `pass: false`** — 1 cella del claim invalida (record già noto), 5 celle del CSV lette male dalle fonti.

## 1. Fonti scaricate (curl, User-Agent `V3R1T4S-agent-run`, 2026-11-29 UTC)

| Fonte | URL | Esito |
|---|---|---|
| arXiv 2507.02526 (v1, "New orientable sequences") | https://arxiv.org/html/2507.02526 | OK (984 KB, LaTeXML) |
| arXiv 2603.18646v2 ("Constructing orientable and negative orientable sequences…") | https://arxiv.org/html/2603.18646v2 | OK (751 KB) |
| arXiv 2603.18646v1 (per provenienza errori CSV) | https://arxiv.org/html/2603.18646v1 | OK |
| arXiv 2610.33601v1 ("Searching for binary orientable sequences", 24-10-2026) | https://arxiv.org/html/2610.33601v1 | OK |
| arXiv 2602.04433v3 ("New upper bounds…negative orientable sequence", upd. 22-10-2026) | https://arxiv.org/html/2602.04433v3 | OK |
| arXiv 2603.25286 ("Negative Avoiding Sequences", nov 2026) | https://arxiv.org/html/2603.25286 | OK |
| Mitchell & Wild, talk "Orientable sequences with near optimal period" (feb 2026) | http://chrismitchell.net/Talks/260205.pdf | OK |
| Versione pubblicata di 2507.02526, Acta Informatica (2026), DOI 10.1007/s00236-026-00528-z | https://link.springer.com/article/10.1007/s00236-026-00528-z | OK |

## 2. Tabelle estratte (allineamento per colonna verificato sulle righe raw HTML)

**Table 7 di 2507.02526** (righe = n, colonne = k=3..8; riga tra parentesi = upper bound della stessa colonna):

| n | k=3 | k=4 | k=5 | k=6 | k=7 | k=8 |
|---|---|---|---|---|---|---|
| 4 | 30 (30) | 88 (112) | 280 (280) | 534 (612) | 1134 (1134) | 1800 (1984) |
| 5 | 93 (99) | 372 (452) | 1390 (1450) | 3360 (3684) | 7763 (8085) | 15120 (15896) |
| 6 | 288 (315) | 1608 (1958) | 7160 (7550) | 21150 (23019) | 56056 (58065) | 124320 (130332) |
| 7 | 882 (972) | 7308 (7844) | 36890 (38100) | 135450 (138144) | 403389 (408072) | 1034264 (1042712) |
| 8 | 2691 (3096) | 30300 (32390) | 187980 (193800) | 821940 (837879) | 2844408 (2876496) | 8315496 (8382492) |

**Table 4 di 2603.18646v2** (solo valori; n=4..8, colonne k=3..8):

| n | k=3 | k=4 | k=5 | k=6 | k=7 | k=8 |
|---|---|---|---|---|---|---|
| 4 | 30 | 88 | 280 | 552 | 1134 | 1872 |
| 5 | 93 | 404 | 1420 | 3546 | 8022 | 15640 |
| 6 | 303 | 1744 | 7510 | 22272 | 57981 | 128544 |
| 7 | 954 | 7480 | 37980 | 136848 | 407736 | 1039568 |
| 8 | 3006 | 31000 | 193140 | 830772 | 2874018 | 8359984 |

**Nota sulla premessa del task**: il testo di 2603.18646v2 sez. 6 dice testualmente "the upper bound from [13, Theorem 2.13] is given in brackets beneath the largest known period" — le parentesi di Table 4 **sono** bounds validi (e coincidono colonna per colonna con quelli di Table 7 di 2507.02526), non citazioni della tabella vecchia. La premessa del prompt è quindi errata; ciò non cambia gli esiti sotto.

## 3. Confronto con `data/kary_state.csv` — celle lette male

Tutte le celle `best_2507T7` (30/35) e `ub_2507T7` tranne due, e quasi tutte le `best_2603v2T4`, sono corrette. **5 errori trovati:**

| Cella (k,n) | Colonna CSV | Valore CSV | Valore corretto da fonte | Gravità |
|---|---|---|---|---|
| (3,5) | best_2603v2T4 | 90 | **93** (Table 4 v2, riga n=5, k=3) | bassa |
| (3,7) | best_2603v2T4 | 948 | **954** (Table 4 v2, riga n=7, k=3) | **critica** |
| (4,5) | best_2603v2T4 | 396 | **404** (Table 4 v2, riga n=5, k=4) | media |
| (8,7) | ub_2507T7 | 1046524 | **1042712** (Table 7, bound riga n=7, k=8) | bassa (fuori claim) |
| (8,8) | ub_2507T7 | 8386556 | **8382492** (Table 7, bound riga n=8, k=8) | bassa (fuori claim) |

I valori errati (90, 948, 396) non provengono da 2603.18646v1 (identico alla v2): sono errori di trascrizione puri. La colonna `best_known` eredita gli errori di `best_2603v2T4` (948 e 396 invece di 954 e 404).

## 4. Verifica per cella del claim (con best_known CORRETTO dalle fonti)

| Cella (k,n) | best dichiarato (CSV) | best estratto (fonti) | ub estratto | period claim | best_known < period ≤ ub ? | Esito |
|---|---|---|---|---|---|---|
| (4,4) | 88 | 88 (T7 e T4v2) | 112 | 106 | 88 < 106 ≤ 112 ✓ | PASS |
| (3,6) | 303 | 303 (T4v2) | 315 | 309 | 303 < 309 ≤ 315 ✓ | PASS |
| (3,7) | 948 | **954** (T4v2) | 972 | 954 | 954 < 954 **FALSO** | **FAIL — non è un record** |
| (3,8) | 3006 | 3006 (T4v2) | 3096 | 3030 | 3006 < 3030 ≤ 3096 ✓ | PASS |
| (5,5) | 1420 | 1420 (T4v2) | 1450 | 1430 | 1420 < 1430 ≤ 1450 ✓ | PASS |
| (4,5) | 396 | **404** (T4v2) | 452 | 441 | 404 < 441 ≤ 452 ✓ | PASS |
| (6,4) | 552 | 552 (T4v2) | 612 | 562 | 552 < 562 ≤ 612 ✓ | PASS |
| (4,6) | 1744 | 1744 (T4v2) | 1958 | 1825 | 1744 < 1825 ≤ 1958 ✓ | PASS |
| (8,4) | 1872 | 1872 (T4v2) | 1984 | 1952 | 1872 < 1952 ≤ 1984 ✓ | PASS |
| (6,5) | 3546 | 3546 (T4v2) | 3684 | 3602 | 3546 < 3602 ≤ 3684 ✓ | PASS |

**Fallimento critico (3,7)**: 2603.18646v2 Table 4 pubblica già un OS_3(7) di periodo **954** (bold, uguale a quanto emerge anche dal talk di Mitchell del 05-02-2026). Il claim di 954 come "nuovo record" confligge con il best pubblicato: il valore 948 nel CSV è un errore di lettura che ha fatto sembrare 954 un record. Il claim per (3,7) è quindi **non nuovo** (al più un tie).

Per (4,5) l'errore CSV (396) non cambia l'esito: con il best corretto 404, il periodo 441 resta un record valido e dentro il bound 452.

## 5. Novità — ricerca fonti più recenti (effettuata 2026-11-29, UA `V3R1T4S-agent-run`)

Query arXiv API:
- `http://export.arxiv.org/api/query?search_query=all:%22orientable%20sequence%22&max_results=50&sortBy=submittedDate&sortOrder=descending` → 19 risultati; il più recente è 2610.33601 (24-10-2026).

Risultati post-ottobre 2026 esaminati:
- **2610.33601 "Searching for binary orientable sequences"** (24-10-2026): solo binario; nessuna occorrenza di "k-ary", copre OS_2(n). Non tocca le celle del claim né OS_4(4).
- **2602.04433v3 "New upper bounds for the period of a negative orientable sequence"** (aggiornato 22-10-2026): riguarda NOS_k(n) (negative orientable), oggetto diverso; le sue tabelle sono NOS, non modificano i best-known OS.
- **2603.25286 "Negative Avoiding Sequences"** (nov 2026): oggetto diverso (negative avoiding), nessuna tabella largest-known per OS_k(n).

Ricerca web (Brave, via connector `connector_web_search`, 4 query su "orientable sequence" k-ary / OS_4(4) / record 2026):
- Nessuna fonte che dichiari un periodo >88 per OS_4(4); il valore 106 non compare in nessuna fonte pubblica trovata. debruijnsequence.org/db/orientable copre solo il caso binario.
- Il talk Mitchell (feb 2026) e la versione Acta Informatica (2026) di 2507.02526 riportano le stesse tabelle; il testo Springer cita esplicitamente OS_3(6)=288, OS_3(7)=882, OS_3(8)=2691 come valori di quel paper, coerenti con Table 7.
- La versione v1 di 2603.18646 ha Table 4 identica alla v2: i best-known usati come barriere sono aggiornati a marzo 2026.

Limite: la versione pubblicata Springer è accessibile solo in parte (nessuna tabella completa visibile nel HTML free); la Table 7 arXiv resta la riferimento. Google Scholar / DBLP full-text non interrogati direttamente.

## 6. Verdetto finale

**pass: false**

- 9 delle 10 celle del claim sono verificate come record validi dentro i bound corretti.
- **(3,7) 954 NON è un nuovo record**: il periodo 954 è già il best published in 2603.18646v2 Table 4; il CSV lo faceva apparire nuovo per un errore di trascrizione (948).
- Correggere `kary_state.csv`: (3,5) best_2603v2T4 90→93; (3,7) best_2603v2T4/best_known 948→954; (4,5) best_2603v2T4/best_known 396→404; (8,7) ub_2507T7 1046524→1042712; (8,8) ub_2507T7 8386556→8382492.

---

# Updated verdict — 2026-11-29 (rivérifica del claim CORRETTO)

Contesto: il claim è stato corretto secondo la prescrizione del fact-check del 2026-11-29 (stesso giorno, prima parte): CSV riscritto, cella (3,7) 954 demotata, cella (4,4) 106 aggiunta. Oggetto corretto: `outbox/2026-11-28-cybertuz-37079e74/object/kary_records.jsonl` (9 record).

## Verifiche effettuate (2026-11-29, UA `V3R1T4S-agent-run`)

1. **CSV corretto**: `data/kary_state.csv` e copia nel pacchetto `outbox/.../claim/kary_state.csv` sono identici (sha256 `dab70a10c7836c2ffab86c914dde4b93a02b8e62046150868ab3f3c2a44c41d5`). Tutte le 30 righe combaciano ora con le estrazioni fatte da me da Table 7 di 2507.02526 e Table 4 di 2603.18646v2, incluse le 5 correzioni (3,5)=93, (3,7)=954, (4,5)=404, (8,7) ub=1042712, (8,8) ub=8382492. Nessuna cella più letta male.
2. **Oggetto**: sha256 di `outbox/2026-11-28-cybertuz-37079e74/object/kary_records.jsonl` = `37079e74bbc83170e3ec87c71b72e3f414ad416ac44bf8bd61cf4a19287f23d9` — combacia con quello dichiarato. 9 record, senza (3,7), con (4,4) 106. Le sequenze hanno lunghezza = periodo dichiarato e alfabeto corretto per ogni record.
3. **Novità**: valgono le verifiche post-ottobre 2026 già documentate sopra (arXiv API "orientable sequence", 19 risultati; 2610.33601 solo binario; 2602.04433v3 solo NOS; 2603.25286 oggetto diverso; talk Mitchell 02-2026 e versione Acta Informatica 2026 coerenti con le tabelle). Nessuna fonte con periodo >88 per OS_4(4) e nessun best k-ary superiore ai valori estratti. Nessun refetch necessario: le estrazioni precedenti fanno fede.

## Verifica per cella — 9 record (best = max delle mie estrazioni T7/T4v2; ub = Table 7 di 2507.02526)

| Cella (k,n) | best estratto | ub estratto | period oggetto | best < period ≤ ub ? | Esito |
|---|---|---|---|---|---|
| (4,4) | 88 | 112 | 106 | 88 < 106 ≤ 112 ✓ | PASS |
| (3,6) | 303 | 315 | 309 | 303 < 309 ≤ 315 ✓ | PASS |
| (3,8) | 3006 | 3096 | 3030 | 3006 < 3030 ≤ 3096 ✓ | PASS |
| (4,5) | 404 | 452 | 441 | 404 < 441 ≤ 452 ✓ | PASS |
| (4,6) | 1744 | 1958 | 1825 | 1744 < 1825 ≤ 1958 ✓ | PASS |
| (5,5) | 1420 | 1450 | 1430 | 1420 < 1430 ≤ 1450 ✓ | PASS |
| (6,4) | 552 | 612 | 562 | 552 < 562 ≤ 612 ✓ | PASS |
| (6,5) | 3546 | 3684 | 3602 | 3546 < 3602 ≤ 3684 ✓ | PASS |
| (8,4) | 1872 | 1984 | 1952 | 1872 < 1952 ≤ 1984 ✓ | PASS |

Tutti i 9 periodi sono strettamente sopra il best pubblicato corretto e dentro l'upper bound di Table 7. La cella (3,7) 954 è correttamente assente dall'oggetto (954 = best pubblicato in 2603.18646v2 Table 4, non è un record).

## Caveat di packaging (non invalidano la novità, da sistemare)

- **`runs/2026-11-27-1739/pkg_object/kary_records.jsonl` è STALE**: sha256 `26fe36f18394786ff9c7dce5ced1f6f8de29c6a82929efbff6854d5963c280e5`; contiene ancora 10 record, inclusa la (3,7) 954 demotata, e manca la (4,4) 106. Sostituirla con l'oggetto corretto di `outbox/` prima dello shipping.
- Il record (4,5) nell'oggetto corretto riporta il metadato `"best_known": 396` (valore vecchio; corretto: 404). Non cambia l'esito (441 > 404), ma il campo va aggiornato per coerenza.

## Verdetto finale (claim corretto, 9 record)

pass: true
