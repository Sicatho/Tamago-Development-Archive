# 1. A bounded adapter correction

**Start here.** This is the strongest of the three evidence chains: authorization, a recorded patch, focused checks and saved run outcomes. It supports studying how narrow interface repairs were gated and why passing compatibility tests did not guarantee task success.

## Intent and decision

The recorded operator authorization was to fix two adapter mismatches, then rerun the identical 20 sealed tasks on L, v0 and v1 (60 fresh outcomes), keeping the original 20 native-T controls. The changes addressed a fallback notice classification and the inherited 16-call ceiling. This is documented authority; the selected evidence does not independently authenticate a human identity.

- [adapter-ledger](../view/adapter-ledger.html) — `sha256:605dee5e803b76f7b4491616ea15b5aecd60a7dc7885340c66c344b1a1b6a98f`
- [test-request](../view/test-request.html) — `sha256:69e4060c7eae9ceeb583c57e63a3b4883ea2cab616b9d0e5b045dd3e1e4deae1`
- [adapter-patch-report](../view/adapter-patch-report.html) — `sha256:8f12101c3641f34278c0601e326716c7c32165da3330f124088181a5d50c8c9e`
- [adapter-formal-report](../view/adapter-formal-report.html) — `sha256:c52a69519d72a274536362efdd64e043bbc1753089da40ad1c0799def88ef7b7`

## Agent work and focused evidence

Read the complete patch and independent compatibility report, then the actual suite source and receipts. The saved focused JUnit has **30 cases, all passing**, across the reported 11 functions. Its historical command and test source are included as inert text; do not execute stored commands. Mutation A/B/C conclusions are in the report, but only the selected C receipt is delivered. Missing raw A/B receipts cannot be recreated from the narrative.

- [adapter-patch](../view/adapter-patch.html) — `sha256:11b8aa8061e5fb089a4a889e65b0ec022d2f7e3880d27bd659e65c00c664eb9c`
- [focused-report](../view/focused-report.html) — `sha256:da334bac03e7303ff3b2c9dfd0d100befb10189454261e6b8e62d7570ecb59d9`
- [focused-test-source](../view/focused-test-source.html) — `sha256:5c6804938d327a95d7f57b76a2c2c2d43bec80615d40a25504ffb47a1d7363bd`
- [focused-command](../view/focused-command.html) — `sha256:d591f62d0721f400d722919da8986007920b5a5aafbde0d63065e4a677151391`
- [focused-junit](../view/focused-junit.html) — `sha256:4adce279948f980ee8aca944c4a7ae1d1c916fd7ec7d958e6ad4a3f0e3a0ebac`
- [focused-stdout](../view/focused-stdout.html) — `sha256:b8fd9e0bf9ce0741c828f88e12f8902639bcfab4a5a16d5211b5dadd246a9a34`
- [focused-hash-receipt](../view/focused-hash-receipt.html) — `sha256:f4e33079804fea290face5af7ae320c3887edc965d36588bfc534c8a3be7fd4d`
- [mutant-c-receipt](../view/mutant-c-receipt.html) — `sha256:c6efb2e375d22d4135ef2ada0bf72d3fee8d0de8c1fa18226b17eb83b42603bd`

## What happened afterward

The complete saved results file contains **80 rows: 60 rerun rows plus 20 retained T controls**, not 80 new runs. In F203, two selected model responses each request 18 tool calls. Their ordered name/argument signatures match unique contiguous segments of their respective saved loop results: L calls 13–30 and v1 calls 53–70 (one-based). Each matched tool outcome is `ok: true`. This supports removal of the call truncation for those observations, not correctness of the whole task or general reliability.

No live fallback notice occurred in the rerun. Fallback handling is supported by the focused/replay checks, not a live notice observation. The report retains partial/failure outcomes and remaining request/interface defects; this package does not repair or rerun them.

- [rerun-results](../view/rerun-results.html) — `sha256:7608c634ddb302f7ced525df5984dbc7343e6101c9fbf45deda2890b94b0fd31`
- [f203-l-response](../view/f203-l-response.html) — `sha256:953448136e48b4ef188cfd749f1364fc10ff0232d67e1463194e918e3cddfd57`
- [f203-l-loop](../view/f203-l-loop.html) — `sha256:987d2fac12aa302921bc53aa1ae3fe58ad1edbf6635a48e64a15394e26a20ae8`
- [f203-v1-response](../view/f203-v1-response.html) — `sha256:e18969179efe0a5b0041f3cda0988358c7a92fe2d2491e0ecdad15f046645417`
- [f203-v1-loop](../view/f203-v1-loop.html) — `sha256:8f99af6218ab6679639ebc922bdd952f3654bd1dc476b70c08123eb9a4115267`
- [rerun-observations](../view/rerun-observations.html) — `sha256:f129e43a12c5d8d3737c7a8df0a072a7c5af7acdfc7505527e944a84199f8f7f`
- [evidence-audit](../view/evidence-audit.html) — `sha256:fb0430a0cca65de6516e7b74cf1220e0c1bae201d30a36b182fb00ce7db15de1`
- [runtime-health](../view/runtime-health.html) — `sha256:b6d0f78efa3e0992ebb7c69c99a70af2d24333c48e068cc19a35c7fa649da877`

## Separate regression evidence and preservation

The separate regression JUnit contains **150 cases: 146 passing, 3 failures, 1 skipped**. It must not be merged with the 30-case focused result or described as an all-green regression run. Commit 822af95b364c322c6a819dc0bfaf5bf68b34f4e7 records report/recovery preservation, not proof that the adapter patch itself was separately committed. Its selected report diff is delivered; the broader recovery ZIP and backup manifest are excluded.

- [regression-junit](../view/regression-junit.html) — `sha256:c395d5cab73f241e3e8c5a56e6653dc83847d2fbdedd7ee44fc79796911be027`
- [regression-review](../view/regression-review.html) — `sha256:af0be458424bccb0766beabbc5a2e7da470d311da19a1764bde26feb1b6bb765`
- [commit-822af95b364c322c6a819dc0bfaf5bf68b34f4e7](../view/commit-822af95b364c322c6a819dc0bfaf5bf68b34f4e7.html) — `git:Tamago:822af95b364c322c6a819dc0bfaf5bf68b34f4e7`
- [diff-822af95b364c322c6a819dc0bfaf5bf68b34f4e7](../view/diff-822af95b364c322c6a819dc0bfaf5bf68b34f4e7.html) — `git-diff:Tamago:822af95b364c322c6a819dc0bfaf5bf68b34f4e7:e525ff02ca4ce604`

**Research limits:** fixed tasks, reused controls, stochastic execution and partly informed grading limit causal attribution of score changes. Full raw captures for the other 58 rerun observations and 20 controls are outside this selection; the 80-row results file is a saved assessment, not a substitute for those captures.

[Back to start](../START_HERE.html) · [All record IDs](../CATALOG.md)
