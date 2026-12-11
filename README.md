# Tamago Development Archive

A public record of building, testing and directing an agent-assisted software project: conversations, technical decisions, patches, tool receipts, evaluation runs and failures.

Tamago explored agent orchestration, runtime behavior and evaluation through development of the full Tamago project and its Lite variants. This archive makes selected development history available for prospective employers, collaborators and researchers. The public code project is [Ticos](https://github.com/Sicatho/Ticos); this repository adds evidence of how the work developed and how its results were assessed.

## Start with one concrete example

**[Read the adapter correction](examples/01-adapter-correction.md).** Follow the authorization, actual patch, 30 passing focused test cases and saved rerun results. It shows a bounded improvement and explains why that improvement did not establish overall task reliability.

| Work you can inspect | Starting point |
|---|---|
| Debugging an interface and checking the result against saved execution evidence | [Adapter correction](examples/01-adapter-correction.md) |
| Rejecting a proposed remedy while preserving the underlying failure observation | [Rejected approach](examples/02-rejected-approach.md) |
| Following a development request through matched tool calls, receipts and a documentation commit | [Ordinary development session](examples/03-development-session.md) |

This was human-directed, agent-assisted work. The records distinguish operator decisions, agent actions, test receipts and assessments. They do not imply that every line of code was written manually, or that every recorded action was accepted or deployed.

## Browse a small sample

The [43-record catalog](preview/CATALOG.md) provides longer evidence chains. The [five sample packets](free_sample/README.md) show a mix of data without requiring the full database:

- [Qwen request, response, usage and outcome context](free_sample/01-qwen-trace-and-outcome.json)
- [Tamago v1 response and saved tool-loop result](free_sample/02-tamago-v1-run.json)
- [Codex development review with command receipts](free_sample/03-codex-development-turn.json)
- [Adapter patch and focused tests](free_sample/04-patch-and-focused-tests.json)
- [Retained failure and evaluation](free_sample/05-failure-and-evaluation.json)

The examples preserve source IDs and link to the actual selected sanitized records. The sample is handselected variety, not an estimate of average performance. HTML viewers also work locally after cloning or downloading the repository.

## Download the full archive

**[Download the archive ZIP](https://github.com/Sicatho/Tamago-Development-Archive/releases/download/tamago-development-archive-2026-11-24/Tamago-Development-Archive-Delivery-2026-11-24.zip)** · [Release and checksum](https://github.com/Sicatho/Tamago-Development-Archive/releases/tag/tamago-development-archive-2026-11-24)

The ZIP is **1,065,586,817 bytes** (about 1.07 GB). It expands to **151 files totaling 5,240,081,981 bytes** (about 4.88 GiB). Extract it and open `START_HERE.html`.

The full package includes a searchable SQLite database with **478,312 included logical records**, **113 withheld placeholders**, **477,978 distinct sanitized payloads**, **807,595 source-path aliases** and **1,474,823 qualified evidence links**. It contains 1,284 JUnit reports, 4,569 Tamago commit metadata/message records, and 97 study-attempt summaries with 95 recorded grade/state bindings. These are different units; records and repeated test reports are not all turns or independent experiments.

The complete data is the release ZIP. Cloning this repository provides the overview and samples. GitHub's automatic **Source code** downloads contain the repository snapshot at the referenced tag. Neither includes the full database.

After extracting the full ZIP, Python 3.9+ and its standard library are enough:

```sh
python archive.py stats
python archive.py search "adapter"
python VERIFY.py
```

`python VERIFY.py --deep` additionally checks every distinct payload. [SHA256SUMS.txt](SHA256SUMS.txt) verifies the ZIP itself.

## Scope, lessons and limits

Read the [research report](REPORT.md) for dates, counting methods, exclusions, public-code overlap and coverage gaps, and the [final project note](FINAL_NOTE.md) for what the work taught us. The evidence spans selected April–November 2026 history; exact source-specific dates are in the report.

The recurring lesson is practical: a plausible explanation, a passing focused test and a successful delivered result establish different things. Failures and rejected approaches stay visible. The study stopped at 97 physical attempts; this is not a completed 1,800-attempt benchmark or a general model ranking.

This is a selected, sanitized research archive, not exhaustive recovery, a complete Git object database or a runnable reconstruction of every environment. Public Ticos overlaps with some source code. Detected credential candidates were withheld; original account databases, the original private index, dependencies, caches and private preparation materials are excluded. [Privacy notes](PRIVACY.md) explain the screening and its limits.

**Publication note — December 11, 2026:** the owner authorized public release for portfolio and research use. The sealed November 24 package and copied source documents retain historical “private review,” sale and “not uploaded” wording from preparation. Those statements describe that earlier stage; this repository and its release are now public. No new blanket license or ownership transfer is granted by publication, and existing source licenses remain applicable.
