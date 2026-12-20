<div align="center">

# Local LLM inference notes

### How Box and Strix run local models with dedicated and shared memory

![Two hosts](https://img.shields.io/badge/hosts-2-0969da?style=for-the-badge) ![27 investigations](https://img.shields.io/badge/notes-27-0969da?style=for-the-badge) ![Local inference](https://img.shields.io/badge/inference-local-8250df?style=for-the-badge) ![MIT licence](https://img.shields.io/badge/licence-MIT-57606a?style=for-the-badge)

</div>

<br>

> On Box, splitting Muse across two GPUs raised generation speed from 56 to 78 tokens per second.  A single GPU still finished the coding task **16.89 seconds sooner** because it read the prompt faster.

[![Box has two separate 32 GB Radeon cards. Strix shares 64 GB between the CPU and integrated graphics.](assets/systems.svg)](CURRENT.md)

<br>

## 1. Two ways to fit a model

[Box](engineering/box.md) can put a model on each card or split one across both.  [Strix](engineering/strix.md) shares memory with its operating system and swaps between two large models.  The [20 December 2026 inventory](CURRENT.md) lists the engines, model variants, and exceptions on both hosts.

<br>

## 2. Where time goes

A model first reads the prompt (**prefill**), then writes the answer (**decode**).  A coding task can repeat both steps every time the model calls a tool.  In the [Muse comparison](notes/21-one-card-or-two.md), two cards spent an extra 22.58 seconds on the initial prompt alone.

![Muse IQ4R read the first prompt in 43.50 seconds on one card and 66.08 on two. The full task took 62.05 and 78.94 seconds respectively.](assets/muse.svg)

<br>

## 3. How to compare runs

Match the weights, prompt, cache, and hardware before comparing speeds.  Check the work itself, then test whether a real request succeeds after the change.  The [measurement rules](METHOD.md) explain what counts as a pass and when the evidence cannot support a comparison.

<br>

## 4. Tools you can run

The [five portable tools](tools/README.md) grade answers, inspect model files, check context use, coordinate GPU handover, and resume downloads.  Start with the [offline checks](tools/README.md#offline-checks) to run the tests without a GPU.  The [historical harness](harness/README.md) illustrates a client configuration error.

<br>

## 5. What changed

| Decision | Evidence |
|---|---|
| **Keep both Muse sizes** | The smaller pack frees a card.  The larger pack matched the reference prediction more often, [97.67% against 91.36%](notes/21-one-card-or-two.md). |
| **Choose which weights to compress** | Two 49.2 GB builds on Strix agreed with the original on [94.7% and 90.4%](notes/22-where-to-spend-the-bits.md) of next tokens in one sample. |
| **Protect active replies** | Giving replies more turns cut the longest pause from [2.16 s to 0.42 s](notes/23-scheduling-a-long-prompt.md).  The new request waited longer. |

> [!IMPORTANT]
> A model can be in use with a failed or incomplete test.  The [decision record](engineering/operations.md) separates test results, exceptions, and recovery.

<br>

## Investigations

The [index of all 27 notes](notes/README.md) groups the experiments by problem.  The seven newest cover both machines.

| Note | Finding |
|:--:|---|
| [21](notes/21-one-card-or-two.md) | One card finished the job sooner despite slower decode. |
| [22](notes/22-where-to-spend-the-bits.md) | The position of the compressed weights mattered at the same file size. |
| [23](notes/23-scheduling-a-long-prompt.md) | Smoother replies cost more time on a cold prompt. |
| [24](notes/24-serving-nano.md) | One model needed different tests on the two hosts. |
| [25](notes/25-parallel-workers.md) | The request launching the workers used a slot of its own. |
| [26](notes/26-drafting-and-engine-updates.md) | A faster draft model helped one workload more than the whole run. |
| [27](notes/27-reading-and-finding-pages.md) | Faster text extraction lost digits.  Finding a document could still miss the page. |

<br>

## Environment

The [current build](CURRENT.md) uses two Radeon AI PRO R9700 cards on Box and a Radeon 8060S on Strix.  The [November review](reviews/2026-11-07.md) and the earlier single-card tests cover different hardware.  The [December review](reviews/2026-12-20.md) identifies the records behind the new measurements.

<br>

## Licence

[MIT](LICENSE).  See the [security policy](SECURITY.md) for private reporting.
