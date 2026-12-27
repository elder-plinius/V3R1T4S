# Deterministic Regeneration Recipe for Tokenized Split & Frozen Masked Tensors (`SEED = 20261031`)

This document records the exact deterministic preprocessing, first-occurrence `id_text` deduplication, pinned dependency versions, intermediate SHA-256 digest, and split/tokenizer/masking commands required to regenerate the composition-disjoint `SLAB-NLP/Akk` split, the 99-slot `MBERT+Akk` tokenizer vocabulary, and the `N = 38,151` frozen masked test positions from upstream `https://github.com/SLAB-NLP/Akk` (commit `dfd2a66d4305cf36981e4fd3fde823a5020161dd`).

## 1. Chronological Pre-Registration Commit Before Training

The split, tokenizer vocabulary, and frozen masked test positions (`SEED = 20261031`, `torch.manual_seed(20261031)`) were generated and pushed to GitHub **before** any model training (`MBERT+Akk` or `CLSS-Akk-v3`) began:

- **Pre-Registration Commit (`Stage I`)**: [`e26fa2cb33964bfe549770d311120ba1f804d81f`](https://github.com/mizopl/V3R1T4S/commit/e26fa2cb33964bfe549770d311120ba1f804d81f) (`2026-10-30T08:24:24Z` on `mizopl/V3R1T4S` branch `submission/2026-10-30-mizopl-akkfresh`)
- **Frozen `MBERT+Akk` Baseline Commit (`Stage II`, before `CLSS-Akk-v3`)**: [`00db937`](https://github.com/mizopl/V3R1T4S/commit/00db937) (`2026-10-30T14:09Z` on `mizopl/V3R1T4S` branch `submission/2026-10-30-mizopl-akkfresh`)

## 2. Verified Dependency Versions

Clean-directory regeneration was verified from scratch with:

- **Python**: `3.13.5` (`macOS-27.3.1-arm64`)
- **Core Python packages**:
  - `numpy==2.2.6`
  - `scikit-learn==1.7.2`
  - `torch==2.14.1`
  - `transformers==4.57.1`
  - `tokenizers==0.22.1`
  - `huggingface-hub==0.36.0`
- **Upstream `SLAB-NLP/Akk` top-level import dependencies** (`preprocessing/scraping.py` imported by `preprocessing/main_preprocess.py`):
  - `beautifulsoup4==4.13.5`
  - `requests==2.32.5`
  - `tqdm==4.67.1`
- **Base Hugging Face tokenizer**: `bert-base-multilingual-cased` (revision `3f076fdb1ab68d5b2880cb87a0886f315b8146f8`)
- **Notes**:
  - Both `stage0_preprocess_dedup.py` and `stage1_freeze_split_and_masks.py` shim `nltk.FreqDist` with stdlib `collections.Counter`, so no external NLTK package or corpus download is required.
  - Both scripts resolve `AKK_WORK_DIR` and `AKK_REPO_DIR` with `os.path.abspath(...)` before importing upstream `preprocessing.main_preprocess`, because upstream `akk_repo/preprocessing/scraping.py:18` calls `os.chdir(parent_dir)` at import time.
  - Upstream `tokenizers==0.22.1` (`BertWordPieceTokenizer.train`) emits its 96 single-character continuation tokens (`##<c>`) in per-process randomized Rust `HashMap` iteration order, which can permute the 4 newly injected continuation slots `5..8` (`##😇`, `##Ŋ`, `##̣`, `##ǵ`; the latter two both have training frequency `3`). `stage1_freeze_split_and_masks.py` deterministically sorts strictly that contiguous single-character `##<c>` block by descending training-corpus non-initial character frequency (tie-broken by first occurrence in `bert_train_clean.txt`), reproducing `main_tokenizer/vocab.txt` (`00bd3cdc...`), `frozen_masked_positions.csv` (`5af36f37...`), `frozen_test_tensors_seed20261031.npz` (`f060ec08...`), and `prereg_split_and_mask_manifest.json` (`06ba9a82...`) identically on every clean-directory run.

## 3. Exact Clean-Directory Regeneration Commands

Starting from an empty working directory (with `PKG_DIR` set to the path of this `2026-10-30-mizopl-akkfresh` package directory):

```sh
PKG_DIR=/path/to/2026-10-30-mizopl-akkfresh
mkdir akk_clean_replay && cd akk_clean_replay
git clone https://github.com/SLAB-NLP/Akk.git akk_repo
git -C akk_repo checkout dfd2a66d4305cf36981e4fd3fde823a5020161dd
AKK_WORK_DIR=. python3 "$PKG_DIR/how-we-built-it/stage0_preprocess_dedup.py"
AKK_WORK_DIR=. python3 "$PKG_DIR/how-we-built-it/stage1_freeze_split_and_masks.py"
wc -l dedup_14430_preprocessed.jsonl
shasum -a 256 \
  akk_repo/data/akk_from_jsons.jsonl \
  dedup_14430_preprocessed.jsonl \
  akk_train_clean.jsonl \
  akk_test_heldout.jsonl \
  bert_train_clean.txt \
  bert_test_heldout.txt \
  main_tokenizer/vocab.txt \
  frozen_masked_positions.csv \
  frozen_test_tensors_seed20261031.npz \
  prereg_split_and_mask_manifest.json
```

What each step does:

1. `how-we-built-it/stage0_preprocess_dedup.py` verifies `akk_repo/data/akk_from_jsons.jsonl` (`23,211` rows, `sha256: b970895b...`), keeps the **first occurrence** of each `id_text` (`14,430` unique texts), runs upstream `preprocessing.main_preprocess.preprocess_text_akkadian(raw_text, remove_hyphens=False, freq_dist=None, remove_missing=False, remove_subs=True, remove_supers=True)`, writes `dedup_14430_preprocessed.jsonl`, and asserts `14,430` records, `122,919,509` bytes, and `sha256: 01f8d9c7b25d2ca0c606eec1b8c032f8bf0282d6ff2b8aaf71f83927397eca53`.
2. `how-we-built-it/stage1_freeze_split_and_masks.py` asserts the same intermediate `dedup_14430_preprocessed.jsonl` digest, executes the `SEED = 20261031` 80/20 split and composition/parallel-exemplar exclusion filter, builds the 99-slot `main_tokenizer/vocab.txt` strictly from `bert_train_clean.txt`, and freezes all `N = 38,151` masked positions at `torch.manual_seed(20261031)`.

*(If run directly inside `2026-10-30-mizopl-akkfresh/`, invoke `AKK_WORK_DIR=. python3 how-we-built-it/stage0_preprocess_dedup.py` followed by `AKK_WORK_DIR=. python3 how-we-built-it/stage1_freeze_split_and_masks.py` without committing the generated `akk_repo/` or intermediate artifacts.)*

## 4. Cryptographic SHA-256 Digests of Raw Input, Intermediate Corpus, Split, Tokenizer, and Tensors

| Artifact | Bytes | SHA-256 Digest | Description |
|---|---:|---|---|
| `akk_repo/data/akk_from_jsons.jsonl` | `21,156,545` | `b970895b8be1ff6dfe8b569110b311d9d6f3b213e60d1a61e6b963da783623a3` | Frozen upstream ORACC Akkadian corpus (`23,211` raw rows, `14,430` unique `id_text`) |
| `dedup_14430_preprocessed.jsonl` | `122,919,509` | `01f8d9c7b25d2ca0c606eec1b8c032f8bf0282d6ff2b8aaf71f83927397eca53` | Intermediate output of `stage0_preprocess_dedup.py` (`14,430` first-occurrence `id_text` records preprocessed with `preprocess_text_akkadian`; generated locally, not committed) |
| `akk_train_clean.jsonl` | `5,869,949` | `44694d90f1d45ad076d25e1a309d69d6d595d5bb788a85f297e3c99bb3ce2a48` | `9,221` composition-disjoint training records with `id_text`, `sub_project_name`, and `bert_input` |
| `akk_test_heldout.jsonl` | `2,016,332` | `df69e90bde80a89c38068f0f78e432eb710966dd9fff2028315d7e0431103c635` | `2,886` held-out 20% test records (`SEED = 20261031`) |
| `bert_train_clean.txt` | `5,231,991` | `4905a304a059533aa39e2204cef1bc0c16ba77e4dc9a701d312db09a80cf4f91` | `9,221` composition-disjoint training documents (`707,197` words; `0` shared `id_text`, `0` shared $\ge 15$-word blocks, max pairwise 8-gram share `0.195122 < 0.20`) |
| `bert_test_heldout.txt` | `1,816,587` | `2813b573c52285d0ed636b41b6e725df66feeb424966653ebcd862e5f69eef14` | `2,886` held-out 20% test documents (`SEED = 20261031`) |
| `main_tokenizer/vocab.txt` | `994,904` | `00bd3cdcd37cd9ad218eb872e61bef64bc19ec0b81d4aedea00c2356266bee3f` | `MBERT+Akk` `vocab.txt` (`119,547` tokens) with 99 top training tokens injected into `[unused1]..[unused99]` |
| `frozen_masked_positions.csv` | `1,273,281` | `5af36f37415efc204cde20cf4be2259abc9abaea88dc31be9b37b0ba72ca325f` | All `N = 38,151` frozen masked word-piece positions (`30,545` `[MASK]`, `3,833` unchanged, `3,773` random) |
| `frozen_test_tensors_seed20261031.npz` | `452,760` | `f060ec0879152b9ab5fa95f9e9db126674d4cce9e6c7abcb1857843c6f8d4234` | Frozen compressed NumPy `input_ids` and `labels` tensors (`shape = (2886, 128)`) at `torch.manual_seed(20261031)` |
| `object/prereg_split_and_mask_manifest.json` | `190,476` | `06ba9a82589d8eeb31433480b275e4821df574938d1104ea607558cc88104877` | Complete pre-registration manifest committed in `e26fa2cb33964bfe549770d311120ba1f804d81f` (identical byte-for-byte to clean-directory `prereg_split_and_mask_manifest.json`) |
| `object/baseline_frozen_manifest.json` | `979` | `b30998900a380114736b025b5e1fc333754af49e59eafae456c8cddb358d82c4` | Stage II frozen baseline prediction manifest committed in `00db937` (`mbert_akk_baseline_top5_predictions.csv` `sha256: cbc4e1803b1933d03c7162c190ae5c077b0cb323f41d82d1016e0c38cc2a4c7e`) |
