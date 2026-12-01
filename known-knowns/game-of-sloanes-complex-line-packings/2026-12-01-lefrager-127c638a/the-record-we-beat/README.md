# The records we compared against

- Live table: `gnikylime/GameofSloanes` `README.md`, row (d, n) = (4, 42): Best Coherence `0.62416041`,
  lower bound `0.58038100`, creator `hlc`, not marked provably or conjecturally optimal.
  Snapshot with fetch time, status, headers and sha256: `live_table_snapshot.txt`.
- The best published packing for this cell that we could find is not the table's file but `4x42_owhs.txt`, submitted by
  owhs in pull request #18 of gnikylime/GameofSloanes, open, coherence `0.624137271719566919289353415527`. This package started from that file (see `../HOW_WE_FOUND_IT.md`). It is
  not copied here: <https://raw.githubusercontent.com/owhs/GameofSloanes/b0f64bccff9751542f9cb0803131542e37cb75e5/SubmittedPackings/4x42_owhs.txt> (sha256 `826a677d7fe7d0f64a487c445551734807ce7529a282c1bad831ef092bb2f934`).
- Every published file for (4, 42) that we found, with its coherence computed from its decimal strings by
  `verify-it-yourself/check_submission.py` (outputs in `verify-it-yourself/RECEIPTS.md`):
- `4x42_owhs.txt` (owhs, pull request #18 of gnikylime/GameofSloanes, open): coherence `0.624137271719566919289353415527`, sha256 `826a677d7fe7d0f64a487c445551734807ce7529a282c1bad831ef092bb2f934`,
  <https://raw.githubusercontent.com/owhs/GameofSloanes/b0f64bccff9751542f9cb0803131542e37cb75e5/SubmittedPackings/4x42_owhs.txt>
- `4x42_bmea.txt` (bmea, pull request #20 of gnikylime/GameofSloanes, open; the same coherence as 4x42_owhs.txt to 1.5e-13): coherence `0.624137271719714270096836890604`, sha256 `f19d82be5d48bbe6cf1beca056a894cea3b26db37544a25479e0f29e2235a117`,
  <https://raw.githubusercontent.com/TheBenMeadows/GameofSloanes/cd4bf5ea596b70c1eb9c65e4cad5903018f3e1ca/SubmittedPackings/4x42_bmea.txt>
- `4x42_hlc.txt` (hlc, the table's current file): coherence `0.624160413735732026248054242749`, sha256 `fb6e6899ea084f162d050470334ee14d64008b965217244a1680a6d02137a364`,
  <https://raw.githubusercontent.com/gnikylime/GameofSloanes/main/CurrentBestPackings/4x42_hlc.txt>
