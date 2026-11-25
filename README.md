# Tamago Development Archive

Private, standalone delivery of selected Tamago development history, conversations, patches, traces, evaluations, and decision records. Prepared 2026-11-24.

## Download the full data

**[Download the complete archive ZIP](https://github.com/Sicatho/Tamago-Development-Archive/releases/download/tamago-development-archive-2026-11-24/Tamago-Development-Archive-Delivery-2026-11-24.zip)** · [Release and checksums](https://github.com/Sicatho/Tamago-Development-Archive/releases/tag/tamago-development-archive-2026-11-24)

The ZIP is **1,065,586,817 bytes**. It expands to **151 files totaling 5,240,081,981 bytes** (approximately 4.88 GiB). Extract it and open `START_HERE.html`.

For a data-upload service, use the attached ZIP or its extracted contents. The data is a release attachment; cloning this repository, importing its source tree, or choosing GitHub's automatic **Source code** download does not include it. Private downloads require authorized GitHub access.

## Contents

- `archive.sqlite`: searchable sanitized record payloads and index, with stable source IDs, aliases, and qualified evidence links.
- `REPORT.md`, `FINAL_NOTE.md`, coverage receipts, and manifests documenting scope, findings, counting, gaps, exclusions, and public Ticos overlap.
- Three guided research examples, the unchanged 43-record preview, and five representative free-sample packets covering Qwen traces, Tamago v1 runs, Codex development, a patch with focused tests, and a typed failure with evaluation.
- Portable search and verification tools and listing metadata.

The index contains **478,312 included records**, **113 withheld placeholders**, and **477,978 distinct sanitized payloads**. It includes **1,284 JUnit reports** and **97 study-attempt summaries with 95 recorded grade/state bindings**. All ten requested Codex chats are represented within the documented export boundaries.

## Verification

Check the ZIP against [SHA256SUMS.txt](SHA256SUMS.txt). After extraction, run:

```text
python VERIFY.py
python VERIFY.py --deep
```

The first command checks packaged file hashes and index consistency; `--deep` also hashes every distinct stored payload. Python 3.9+ uses only its standard library.

## Scope and privacy

This is the sanitized, deduplicated first-edition delivery from available inventoried records. Exhaustive historical recovery remains incomplete. It is not a runnable reconstruction of every original environment or a complete original Git object database. The original private index, credentials, caches, dependencies, redundant generated copies, and private preparation materials are excluded.

Screening and redaction limits are documented inside; no universal privacy, consent, or authorship certification is implied. Public Ticos code overlaps are disclosed separately from the private development evidence. The private archive has not previously been licensed, per its owner. No new license or ownership transfer is granted by this repository.
