# A 339-row strength-three covering array on 37 five-level factors

## What

The supplied array proves CAN(3, 37, 5) ≤ 339 and meets the full strict-improvement criterion against the live table retrieved on 2026-12-17 at 22:48:01 UTC, the frozen Colbourn value and all applicable bounds identified in the supplied search and comparison data.

## Check it yourself

Run `sh verify-it-yourself/run_checks.sh` from this folder with Python 3. The last line should read `PASS`. The local check took 0.22 seconds. It enumerates all triples, checks the digest and reproduces the file.

## Compared to

The [Smolen CSV](https://raw.githubusercontent.com/chrispbsmolen/ca-tools/main/table/ca_table.csv) on 2026-12-17 at 22:48:01 UTC had a minimum of 344 over all CITED and VERIFIED widths of at least 37. [Go Check Yourself](https://gocheckyourself.org/audits/covering-arrays-2026/) provides a 343-row witness. The present array improves the latter by four rows. See the [record notes](the-record-we-beat/record.md).

## Not claimed

The least possible number of rows remains unknown. This evidence covers one numerical upper bound. It gives no assurance of unpublished priority or acceptance by a table maintainer.

## Credits

- [Raaphorst, Moura and Stevens and Mickael Bergeron's extension](https://rdrr.io/cran/CAs/man/RMScopies.html) supply the projective blocks and shifted-copy method. See also [Bergeron's implementation](https://github.com/MichelBacon/covering-arrays-rms-extension).
- [Christopher Smolen](https://github.com/chrispbsmolen/ca-tools) maintains the comparison table, including [Alexander LaVerdi's 344-row result](https://github.com/chrispbsmolen/ca-tools/tree/main/submissions/laverdi-2026-11) and the comparison arrays by Bai XunDi, Kianoosh Shokri and Lucia Moura, falconcine and Abylay Dospayev. [Sonny](https://gocheckyourself.org/audits/covering-arrays-2026/) published the 343-row comparison.
- [Ulrike Grömping](https://github.com/ugroempi/CAs/blob/main/ColbournTables.md) preserved Charles Colbourn's tables. The historical step credits Torres-Jimenez and Izquierdo-Marquez.
- The repair and search used AI assistance. The accompanying panel records are verbatim local audit reports. Their links to external working directories, raw matrices and the user's screenshot refer to evidence outside this portable folder.
