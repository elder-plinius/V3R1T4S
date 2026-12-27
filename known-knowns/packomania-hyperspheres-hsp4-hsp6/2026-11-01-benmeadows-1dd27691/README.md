# hsp4 N = 213: 213 equal balls in the unit 4-ball

## What

213 centres in R^4 (object/hsp4_N213.txt) whose feasible radius in the unit 4-ball, r* = 0.20405661952173254774, exceeds the Packomania hsp4 table value 0.204053178162 for N = 213 (radius.txt fetched 2026-11-01T14:32Z) by 3.441e-06 and the Moki & Julio MANIFEST.csv value 0.204053178414775663236279 by 3.441e-06; the configuration is not isometric to the posted hsp4-213.txt, its r* exceeds every panel polish of that posted file by more than 1e-9, and it was found from non-posted starts.

Conditions recorded by the panel gate: queue caveat: the 26-Sep-2026 'Moki & Julio *many* 4666 candidates' bundle on Packomania's pending list is category-unspecified and cannot be resolved; N = 213 must be re-checked against the live table once that bundle disappears from the pending list. No email submission was made.

## Status note (added 2026-12-27, after maintainer review of PR #892)

The comparison value 0.204053178162 is the value the Packomania hsp4 table posted for N = 213 on 1 November 2026 (radius.txt fetched 2026-11-01T14:32Z, sha256 f3ddaa944aac014718bc9f5438700698abedac0189266198df8bb60772ac569f). The sentences above and the files in panel/ are unchanged and describe the sources as read on that date. The current table already lists this result, rounded to 12 decimals. Both files were re-fetched on 2026-12-27 (HTTP 200 after a redirect from http to https, Last-Modified Sat, 26 Dec 2026 22:53:39 GMT):

- https://www.packomania.com/hsp4/txt/radius.txt, retrieved 2026-12-27T19:40:55Z, sha256 ae6e95c860a7b9ffc0268b56daa1580c37689986b032d8aacdcbae51166f25e5: row `213 0.204056619522`, which is r* = 0.20405661952173... rounded to 12 decimals.
- https://www.packomania.com/hsp4/txt/author.txt, retrieved 2026-12-27T19:40:56Z, sha256 ba1db6449c634d9bc48ab904de60575e3fbd292bdda55c5fbd2e7b81b678e1fd: row `213 Benjamin Meadows`.

## Check it yourself

From this folder, Python 3 standard library only (about 1 second on a laptop):

    sh verify-it-yourself/run_checks.sh

Expected last line: `PASS`. The checker reads the coordinates as exact decimals, computes squared distances and inner
products exactly with `fractions`, and takes square roots with `decimal` at 50 digits, with no tolerance.

## Compared to

- Table: Packomania, section "hyperspheres in a hypersphere", d = 4 (E. Specht), https://packomania.com/hsp4/hsp4.html
- Cell: N = 213, file https://packomania.com/hsp4/txt/radius.txt, row `213 0.204053178162` (12 decimals)
- Fetched: 2026-11-01T14:32Z (sha256 f3ddaa944aac014718bc9f5438700698abedac0189266198df8bb60772ac569f).
- Our value: r* = 0.20405661952173254773567268004122093725499478795627 (50 digits, from object/hsp4_N213.txt), gain 0.00000344135973254773567268004122093725499478795627 over the posted 12-decimal value.
- Prior public claim: Moki & Julio collection, MANIFEST.csv row hsp4 N = 213, new_radius 0.204053178414775663236279; our r* is higher.
- Posted packing hsp4-213.txt: not isometric to ours, and our r* exceeds the panel's own polishes of it by more than
  1e-9 (numbers in panel/novelty.md and panel/criterion.md).

## Not claimed

Not optimality, and nothing about any other N or about hsp5/hsp6. No email submission to Packomania was made.
Queue caveat (bank QUEUE RULE): the 26-Sep-2026 'Moki & Julio *many* 4666 candidates' bundle on
https://packomania.com/pending-requests.html is category-unspecified and cannot be resolved; N = 213 must be re-checked
against the live table once that bundle disappears from the pending list. The table, history and queue pages were
read from copies fetched at 2026-11-01T14:32Z, not re-fetched by the machine that built this package.

## Credits

- Eckard Specht, Packomania (https://packomania.com/), author of the table and of row N = 213 and its posted packing.
- Moki & Julio, https://github.com/Hashirama1337s/moki-julio-circle-packing (MANIFEST.csv), prior public claims compared against.
- Bank target and criterion: V3R1T4S, `packomania-hyperspheres-hsp4-hsp6` (https://github.com/elder-plinius/V3R1T4S).
- Contributor: benmeadows.
