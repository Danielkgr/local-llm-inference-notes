# Investigation index

[Overview](../README.md)  /  [Inventory](../CURRENT.md)  /  [Measurement rules](../METHOD.md)

The 27 notes follow the problem each experiment addressed.  Notes 01 to 16 use the original procedures.  Notes 17 to 20 cover the October and November review.  Notes 21 to 27 report December work.

<br>

## Memory and model files

| Note | Question tested | Finding |
|:--:|---|---|
| 21 | [One card or two](21-one-card-or-two.md) | One card completed the task 16.89 seconds sooner. |
| 22 | [Where to spend the bits](22-where-to-spend-the-bits.md) | Two 49.2 GB packs differed by 4.3 percentage points on prose agreement. |
| 04 | [A suspect weight file](04-diagnosing-a-broken-quant.md) | A 4-bit model repeated one token even after a template correction and greedy decoding. |
| 05 | [Cache precision](05-the-control-that-killed-a-false-claim.md) | A smaller cache freed 1.96 GiB at 65,536 tokens.  The apparent speed gain fell to 3.4% against a matched reference. |
| 11 | [Context compaction](11-a-guard-that-trusts-its-own-number.md) | A client scheduled compaction at 222,822 tokens against a 131,072-token server limit. |
| 19 | [Draft memory and cancellation](19-a-draft-that-fit-until-the-first-batch.md) | Two Strix draft attempts exhausted memory.  A smaller context loaded and then crashed on cancellation. |

<br>

## Engines and scheduling

| Note | Question tested | Finding |
|:--:|---|---|
| 23 | [Scheduling a long prompt](23-scheduling-a-long-prompt.md) | Shorter pauses for two replies cost a third request 18.38 seconds. |
| 24 | [Serving Nano](24-serving-nano.md) | The two hosts exposed different retrieval and cancellation limits. |
| 25 | [Parallel workers](25-parallel-workers.md) | The main turn used a slot while launching workers. |
| 26 | [Drafting and engine changes](26-drafting-and-engine-updates.md) | The coding task gained 20.7% and the whole load gained 6.4%. |
| 01 | [ROCm on the 7900 XTX](01-rocm-714-evaluation.md) | ROCm 7.14 gave no material llama.cpp gain.  PyTorch loaded but failed real GPU operations. |
| 02 | [Vulkan and ROCm](02-vulkan-vs-rocm.md) | Vulkan raised chat decode from 92 to 148 tokens/s on the 7900 XTX.  Two workloads initially stayed on ROCm. |
| 03 | [N-gram speculation](03-speculative-decoding-is-lossy.md) | The fastest setting gained 58% on the counter and returned only 213 of 300 tokens. |
| 14 | [Six engine updates](14-six-upstream-bumps-rejected.md) | Six successive candidates failed to justify replacing the active build. |

<br>

## Evaluation and retrieval

| Note | Question tested | Finding |
|:--:|---|---|
| 27 | [Reading and finding pages](27-reading-and-finding-pages.md) | The faster reader lost accuracy and an equal document score hid a missed page. |
| 08 | [Grading without a model judge](08-a-benchmark-with-no-judge.md) | Models reached the ceiling on both the 23-task and 50-task suites. |
| 09 | [Two misleading scores](09-when-the-harness-scores-itself.md) | A malformed model name produced 0/50.  Six capped answers made another run look like 44/50. |
| 12 | [Sampling profiles](12-four-sampling-profiles-three-rankings.md) | Four profiles changed rank across three repeats.  The small lead did not justify a switch. |
| 13 | [Comparing failure sets](13-gating-on-the-failure-set.md) | Two candidates kept the existing passes.  An apparent recovery came from a capped reference answer. |
| 15 | [Output budgets](15-the-same-false-negative-five-times.md) | Four harnesses produced five false capability findings, including one at 16,000 tokens. |
| 17 | [One load per candidate](17-complete-tests-without-duplicate-work.md) | The November Strix suite covered 16 checks with one engine start and no reference reload. |
| 18 | [Embedding compatibility](18-a-passing-embedding-suite-that-could-not-replace-the-index.md) | All 48 ranking cases passed.  The original index and consumer still rejected the change. |

<br>

## Upgrades, clients, and recovery

| Note | Question tested | Finding |
|:--:|---|---|
| 06 | [Operating system migration](06-migrating-under-a-written-go-no-go.md) | A staged upgrade resolved the kernel hang and exposed a change in NVMe numbering. |
| 07 | [Backup coverage](07-when-the-verifier-is-wrong.md) | A check for a Git directory skipped the active worktree.  Its `.git` entry was a file. |
| 10 | [Maintaining local patches](10-carrying-a-patch-against-upstream.md) | A tensor type fix merged upstream.  A vision fix and a request-default change still needed local checks. |
| 16 | [Coding client permissions](16-the-approval-gate-that-blocked-its-own-linter.md) | Five agents shared one slot and the approval rules blocked the Python linter. |
| 20 | [Deployment and qualification](20-serving-is-not-qualification.md) | The November Strix service passed its initial health checks but failed its later full suite. |
