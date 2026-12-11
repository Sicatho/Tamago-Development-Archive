# 2. A rejected symptom-first remedy

**Starting question:** how did a recorded user-role objection and operator-labeled decision change what an agent was allowed to treat as a fix?

## Intent, proposed action and decision

The process-defect account's S3 and pin report's D1 describe a symptom-first retry-spend/degradation pin, its rejection and removal, and a retained observation. The complete selected user-role message objects to a “hacky fix” and asks for root causes first. The records support this particular rejection; they do not support a blanket conclusion that all retries were abandoned.

- [process-defects](../preview/records/process-defects.txt) — `sha256:e6873b4f15061c2c688e62b4e7d9f203cc22b45ce2aab55a028821bd7f8311a7`

- [pin-report](../preview/records/pin-report.txt) — `sha256:84d654088d4e2bc0dbc52dff15d7c99213df85f1f91f04e304b9b08ee3f4e3a1`

- [message-cf36b85c-b887-4f21-a7fb-693b974fba3c](../preview/records/message-cf36b85c-b887-4f21-a7fb-693b974fba3c.json) — `claude:cf36b85c-b887-4f21-a7fb-693b974fba3c`

## Follow the surviving history

The commit metadata and complete selected text diffs let a reader inspect the recorded test/document changes. The surviving observation `test_the_first_degradation_exit_really_fires_here` appears in the full test source at commit 415dbf36161ed8fd20be2e14a9725f12cbe31303. These commits do not establish the exact deleted draft implementation. We preserve that gap rather than reconstructing it from later code or summaries.

- [commit-a54884a42760b62f7771deab29fb492b6f43539f](../preview/records/commit-a54884a42760b62f7771deab29fb492b6f43539f.txt) — `git:Tamago:a54884a42760b62f7771deab29fb492b6f43539f`

- [diff-a54884a42760b62f7771deab29fb492b6f43539f](../preview/records/diff-a54884a42760b62f7771deab29fb492b6f43539f.txt) — `git-diff:Tamago:a54884a42760b62f7771deab29fb492b6f43539f:a056b986ae82c451`

- [commit-415dbf36161ed8fd20be2e14a9725f12cbe31303](../preview/records/commit-415dbf36161ed8fd20be2e14a9725f12cbe31303.txt) — `git:Tamago:415dbf36161ed8fd20be2e14a9725f12cbe31303`

- [diff-415dbf36161ed8fd20be2e14a9725f12cbe31303](../preview/records/diff-415dbf36161ed8fd20be2e14a9725f12cbe31303.txt) — `git-diff:Tamago:415dbf36161ed8fd20be2e14a9725f12cbe31303:629e26f462f7673a`

- [retained-effectguard-test](../preview/records/retained-effectguard-test.txt) — `sha256:93d9bce9171e90f939fca17bc3e1e82205812d9d9b613349f92f862c0c1782b2`

- [commit-0ef281254e4aa87860423be7bd8f99f1d1cde98b](../preview/records/commit-0ef281254e4aa87860423be7bd8f99f1d1cde98b.txt) — `git:Tamago:0ef281254e4aa87860423be7bd8f99f1d1cde98b`

- [diff-0ef281254e4aa87860423be7bd8f99f1d1cde98b](../preview/records/diff-0ef281254e4aa87860423be7bd8f99f1d1cde98b.txt) — `git-diff:Tamago:0ef281254e4aa87860423be7bd8f99f1d1cde98b:bd0c1b408f97cc32`

## Outcome and research use

The documentary outcome is removal of the proposed pin, preservation of the observation, and deferral of the remedy pending root-fix evidence. This selection does **not** establish a later root fix or accepted deployment. The message-to-decision relationship is a thematic/temporal reconstruction, not a cryptographically proven causal link or authenticated human authorship.

This episode supports studying rejection criteria, the distinction between an observation and a remedy, and how decision documents qualify test work. It cannot measure the rejected approach's performance: the exact abandoned implementation and a corresponding run are not delivered.

[Back to start](../README.md) · [All record IDs](../preview/CATALOG.md)

Presentation note: this is a Markdown rendering of the sealed preview episode. Narrative and source IDs are retained; links lead directly to the same sanitized source records.
