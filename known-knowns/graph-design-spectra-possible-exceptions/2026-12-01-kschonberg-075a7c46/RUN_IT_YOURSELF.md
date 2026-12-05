From a fresh shell in the package folder:

```sh
sh verify-it-yourself/run_checks.sh
```

Expected last line: `PASS`. Python standard library only. A single honest HTTPS request retrieves the pinned 1105-byte source census; blocked access or changed bytes cause failure, without retries.

Rebuild all authored objects from the public source:

```sh
python3 how-we-built-it/rebuild.py --out regenerated
```

Compare regenerated/n10-tree.cnf and regenerated/n10-tree.lrat with object/, and regenerated/cases.jsonl and tree.jsonl with the decompressed object files. Their SHA256 values are respectively 075a7c4615eb4412d64945e2a2f05d7850c75818533a983fde91159ae4d23187, 6f5c337cbca5ce267297a370b4d52a6149a93d8aa0740cff43a8239b61e405f8, 635518a97a4b4c63166f6c5bc6753beb2ab68bab672a02ba8b60056724169257, and 8fd2106c99f5bd69f2f5f165b770127be85058f28586b3623bef40083a8e1d33. An optional --source-cache argument accepts an already downloaded file only if its pinned SHA256 matches. The connected-cubic count theorem remains a cited mathematical input; the independent checker validates every representative and the full disconnected completion.
