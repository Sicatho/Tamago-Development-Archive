# Tamago Development Archive — selected delivery edition

Private review edition, prepared 2026-11-24 in America/New_York. This is a portable selection of available, inventoried development records. It contains actual sanitized payloads. It is **not** the complete original repository, full private index, or exhaustive recovery of everything ever created.

## What a buyer receives

There are **478,312 included logical records**, **477,978 distinct delivered payloads** (2,375,664,859 UTF-8 bytes), their metadata, source IDs, aliases and evidence links in archive.sqlite. The 478,425 indexed record total also includes 113 withheld placeholders. Metadata summaries are not additional conversation turns. record_manifest.jsonl lists source bindings, delivered hashes and availability; manifest.jsonl verifies package files.

| Section | Included logical records |
|---|---:|
| conversations | 404,371 |
| decisions | 23,489 |
| evaluations | 42,251 |
| history | 4,790 |
| preview | 13 |
| source | 2,114 |
| tests | 1,284 |

The offline archive.py tool searches, displays, describes, exports and follows record IDs using standard Python. A SQLite viewer also works. No private index, account, credentials, original computer or network access is needed. The unchanged **43-record preview** and its three linked episodes are in preview/. FINAL_NOTE.md explains where the project landed.

The selection includes 1,284 deliverable JUnit reports, saved evaluation results, 97 indexed study-attempt summaries, decisions, handoffs, source files, patches, tool calls and receipts. JUnit elements often repeat and are not independent experiments. A saved assessment, a tool request, exit-zero receipt and successful delivered task establish different claims.

The source-history pass verified **2,142 distinct source objects** from 5,306 selected paths. Of these, 2,080 matched the accepted Git tree and **62 differed**; their original bytes matched the inventoried hashes at export, and their delivered payloads are sanitized derivatives. It includes 39 .patch and 40 .diff source files. All **4,569 inventoried Tamago commit messages/metadata records** are retained with ancestry; **4,564 are message-only**, while five have the previously reviewed selected commit diffs. Other first-party repositories are separately identified. This is not a cloneable Git bundle or complete commit-by-commit patch history. Original Git history remains unchanged.

## Dates and conversations

Tamago commit dates run from 2026-04-25 to 2026-11-03. Verified Claude records cover July 15 through October 6, 2026 UTC. The ten requested Codex chats cover 2026-04-26T17:31:03Z through **2026-11-25T00:41:20Z**, still November 24 locally.

The Claude component verified 351,909 project-attributed canonical message/tool-result records across 2,281 source containers, with zero hash mismatches. It represents 29 of 30 Claude session IDs in the broader index. Mixed/unknown-attribution material was generally excluded; specifically selected preview evidence retains its own qualifications.

The Codex snapshot contains **51,293 visible persisted items across all ten sidebar chats**, before credential quarantine. Nine raw rollout files were missing, but their selected SQLite message/tool projections survived. These projections retain row hashes, thread/turn/item IDs and order; they are not raw rollout copies. The active “Rate the project out of 10” chat is bounded at the capture cutoff. Explicit reasoning, compaction/activity-only entries and opaque media were omitted.

Before delivery quarantine, Claude supports **117,668 non-synthetic response groups**. Codex supports **1,121 completed turns with final assistant output** and separately **19,819 distinct visible assistant message items**. The form's **118,789** is a conservative verified response lower bound for the broader private archive, not an exact all-history total. Codex lacks API-response IDs, so its larger message count is not added as model calls. The included delivery retains 117,668 Claude response groups and 1,121 Codex completed turns with final output. Details are in coverage/TURN_COUNT_METHOD.json.

## Counting and evidence links

File SHA-256 IDs identify original source bytes. Claude IDs preserve canonical identities, including conflict variants, with source-container and exact-line hashes. Codex preserves thread/item/turn identities, selected-row hashes and a selected-container binding. Commit IDs preserve repository and original commit SHA. Delivered payload hashes identify sanitized bytes and can differ from source hashes.

Identical delivered bytes are stored once. **807,595 alias rows** preserve known hashed-copy locations after privacy normalization; unhashed locations are not asserted identical. The preview is an intentional duplicate presentation.

**1,474,823 evidence links** retain relations and confidence. Structural links establish containment, ancestry or matching IDs. Mentions of a commit/path do not establish authorship or causation. Current-snapshot path links do not prove a historical version. The CLI labels excluded/withheld targets explicitly. Example narratives label thematic/timing associations; they do not promote them to proven causal links.

## Public Ticos overlap

The comparison uses saved Tamago commit 663cfe2459a90a430a3a3dda00a5753d8041cf10 and Ticos commit f894b4da94c7c5deb80b51b79739319c4c462f0a, not a live audit of every public release. Of 703 Ticos blob paths, **682 match path/blob exactly, seven share paths but differ, and 14 are Ticos-only**. The private tree has **44,612 paths absent from that Ticos tree**. See coverage/public_ticos_overlap.csv.

The differentiating material is selected conversation, decision, tool/evaluation and failed-attempt history absent from that inspected public tree. This does not prove every item has never appeared elsewhere. Public code is not offered as exclusive private value. The operator chose **non-exclusive** terms and confirmed the private archive has **never been licensed**. No listing, publication or upload was made.

## Three starting links

1. **[Adapter correction](preview/examples/01-adapter-correction.html)** — open this first. Follow authorization, a narrow patch, focused checks and saved rerun outcomes. Research question: when does interface-repair evidence support a bounded claim, and why does it not establish full-task success?
2. **[Rejected remedy](preview/examples/02-rejected-approach.html)** — follow an objection, a proposed pin and the surviving observation. Research question: how do user decisions change acceptance criteria? The exact deleted implementation and a later accepted root fix are not established.
3. **[Ordinary session](preview/examples/03-development-session.html)** — follow user intent, matched tool/result IDs and a documentation commit. Research question: what can that chain establish? Later acceptance/deployment is missing. Selection was deterministic and disclosed, not random.

## Gaps and exclusions

The old exhaustive inventory was stopped, not restarted. Its checkpoint recorded 19,812,010 observed paths, 11,377,932 hashed paths and 425,924 distinct hashed contents; **8,434,064 regular paths remained unhashed**. Enumeration/hash failures remain documented. These are verified checkpoint totals, not estimates of complete project coverage.

This edition excludes dependencies, caches, redundant generated fixtures/worktrees, backup archives, credential/local-settings files, binaries and unselected/unverifiable sources. The bounded source pass excluded files over 2 MiB. The added capture pass selected already-indexed text up to 8 MiB and verified all 36,639 selected source hashes. Three further exact saved call-source files were added for the requested Qwen sample; request/response bytes matched their saved capture hashes and all derivatives were screened. No missing source was reconstructed, candidate code executed or experiment restarted. The stopped study has 97 physical attempts (94 originals plus three supplements), with 95 recorded grade/state bindings; the last two outcomes remain unreviewed.

Identifiers, host paths and credential-shaped values were filtered. **113 candidate-bearing records are withheld conservatively** with IDs/reasons retained. Pattern screening is not universal PII, authorship or consent certification. Privacy transforms can alter code/configuration literals: these are research derivatives, not executable or bit-for-bit reproducible builds. The full private index, original account databases and redaction salt are not supplied.

Counts here are measured from this export or named source receipts. Overall historical coverage remains incomplete. coverage/ and PRIVACY.md distinguish verified counts, bounded selections and unverified claims.


## Compact free sample

[Browse five representative data-type packets](free_sample/INDEX.html): Qwen exchange/outcome, Tamago run evidence, a Codex review turn, patch/test evidence and a retained failure/evaluation. This is handselected variety, not statistical representativeness. The unchanged 43-record preview remains available for longer episode chains.
