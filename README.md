<div align="center">

# Local LLM inference notes

### How Box and Strix run local models for coding, vision, and document search

[![Two hosts](https://img.shields.io/badge/hosts-2-0969da?style=for-the-badge)](CURRENT.md) [![27 investigations](https://img.shields.io/badge/notes-27-0969da?style=for-the-badge)](notes/README.md) [![Local inference](https://img.shields.io/badge/inference-local-8250df?style=for-the-badge)](METHOD.md) [![MIT licence](https://img.shields.io/badge/licence-MIT-57606a?style=for-the-badge)](LICENSE)

</div>

<br>

> Box is a workstation that runs large models on two graphics cards.  Strix is a mini PC that handles everyday coding, scanned documents, and speech.  They can **share a coding job** while each model stays on one machine.  These [27 investigations](notes/README.md) measure speed and accuracy as the setup changes.

[![Box has two Radeon AI PRO R9700 cards with 32 GB each.  Strix shares 64 GB between its CPU and integrated Radeon 8060S.](assets/systems.svg)](CURRENT.md)

<br>

## 1. Headline results

| Workload | What the tests showed |
|---|---|
| **Parallel coding** | One session ran [six workers on Box and three on Strix](notes/25-parallel-workers.md#route-real-workers).  All nine returned the expected test response without queuing. |
| **Speed** | On Box, Swift Qwen4 generated [265 tokens/s before an update and 320 after](notes/26-drafting-and-engine-updates.md).  That was a 20.7% gain on the coding task and 6.4% across the full run. |
| **Reply pauses** | Giving active replies priority on Strix cut their longest pause [from 2.16 s to 425 ms](notes/23-scheduling-a-long-prompt.md).  A new request with a long prompt waited 18.38 s longer for its first token. |
| **Long prompts** | On Box, the standard DeepSeek V4.1 Flash build [found all three facts in one 237,507-token prompt](engineering/box.md#weight-placement-and-vision) and passed 11 image tests. |
| **Page search** | Qwen3 and Harrier each found the right document in 18 of 18 cases.  The [right page appeared in the first eight hits](notes/27-reading-and-finding-pages.md#find-the-right-page) 15 times with Qwen3 and 14 with Harrier. |

<br>

## 2. What runs where

Both machines run Ubuntu LTS.  The [20 December 2026 inventory](CURRENT.md) lists the hardware and the models each machine can run.

| Part | [Box](engineering/box.md) | [Strix](engineering/strix.md) |
|---|---|---|
| **CPU** | Intel Core i5-14600KF | Ryzen AI Max+ 395 |
| **RAM** | 96 GB DDR4 | 64 GB shared with graphics |
| **GPU** | Two Radeon AI PRO R9700 cards, 32 GB each | Integrated Radeon 8060S |
| **Models** | [14 setups](engineering/box.md#model-placement) plus a Flash-Next variant | Cyber-Frost 35B by default, NemoChonk Nano 95B-A7B Preview on demand |
| **Engines** | Radiance, SlyBase Radiance, Maya-XS, and llama.cpp HIP | gufo for Cyber-Frost and llama.cpp Vulkan for Nano |
| **Tools** | ComfyUI image generation and WeMM Omni search | LightOnOCR, Qwen3 embeddings, Whisper, and Kokoro |

**Box** can run a smaller model on each card or split a larger one across both.  The router reserves one card for Muse IQ4R and both for DeepSeek or Swift Qwen4.  One card has [16 PCIe lanes to the CPU](engineering/box.md#the-path-to-each-card) and the other has four through the chipset.

**Strix** supports three Cyber-Frost sessions at 262,144 tokens each or one Nano session at 131,072 tokens.  The engines take turns because each uses about 48 GiB when loaded.  [Switching to Nano](engineering/strix.md#what-happens-on-a-switch) took about 20 seconds and switching back took 30.

<br>

## 3. How the machines share a coding job

A coding assistant can divide a job between several **workers**.  In the [routing trial](notes/25-parallel-workers.md#route-real-workers), the request that launched them occupied one of seven Flash-Next slots on Box.  That left six slots for workers.  Strix took the other three workers.

A separate [load test on Box](notes/25-parallel-workers.md#establish-the-load) tried up to eight streams to choose the slot limits.  The chart shows the combined output of all replies over the same period.

[![Combined output at one, two, four, six, and eight streams.  Flash-Next produced 266, 363, 510, 523, and 583 tokens per second.  Swift Qwen4 produced 286, 389, 470, 514, and 501.](assets/streams.svg)](notes/25-parallel-workers.md#establish-the-load)

Flash-Next reached **583 tokens/s in total** with eight streams.  An individual reply can still slow down.  The main Flash-Next reply dropped from 243 to 113 tokens/s while six workers read their prompts.

<br>

## 4. What changed after testing

A model reads the prompt (**prefill**) before it writes the answer (**decode**).  The tests time both stages and check the result.

| Decision | Evidence |
|---|---|
| **Keep both Muse sizes** | The smaller version ran on one card.  It read the prompt 22.58 s faster than on two cards and [finished 16.89 s sooner](notes/21-one-card-or-two.md).  The larger version matched the reference more often. |
| **Compress Nano selectively** | Two [49.2 GB versions](notes/22-where-to-spend-the-bits.md) preserved different weights.  On prose, the version Strix kept predicted the same next token as the original 94.7% of the time.  The other scored 90.4%. |
| **Keep Nano on demand** | On Strix, Nano [passed all 24 coding tasks](notes/24-serving-nano.md#strix) but failed the three-stream cancellation test.  The speed comparison lacked a matched reference. |
| **Keep the page reader** | PaddleOCR-VL read [24 pages in 85.48 s](notes/27-reading-and-finding-pages.md#read-24-pages) against 137.21 s for LightOnOCR.  LightOnOCR scored higher on numbers, 0.7856 against 0.7024. |

<details>
<summary>Box results for four models before and after the engine update</summary>

The [17 December comparison](notes/26-drafting-and-engine-updates.md) timed generation on the coding task using both cards.  Compare each model with its own earlier run.  For Swift Qwen4, the update changed both the engine and the smaller model that suggests tokens.

| Model | Before (tokens/s) | After (tokens/s) |
|---|---:|---:|
| **Cyber-Frost 35B** | 289.6 | 289.8 |
| **Swift Qwen4** | 265.1 | 320.1 |
| **Cyber-Frost 3.8** | 225.0 | 213.4 |
| **Flash-Next** | 247.1 | 237.3 |

All four completed the task.  Cyber-Frost 3.8 missed its speed target and one safety check.  It entered service later by exception.

</details>

<details>
<summary>One card or two for Muse on Box</summary>

In the [placement test](notes/21-one-card-or-two.md#placement), the smaller IQ4R model ran once per layout.  Adding the second card raised decode from 56 to 78 tokens/s but increased task time from 62.05 s to 78.94 s.

The [precision test](notes/21-one-card-or-two.md#precision) kept both versions on two cards.  The larger IQ8R version matched the reference model's next token 97.67% of the time, against 91.36% for IQ4R.  That measures agreement with the reference.  It cannot tell us how many coding tasks either version will solve.

</details>

> [!IMPORTANT]
> A model can enter service with an incomplete or failed test.  The [decision record](engineering/operations.md) lists the missed requirements, the exceptions, and the recovery checks.

<br>

## 5. How to check a result

Match the model, prompt, cache, and hardware before [comparing speeds](METHOD.md).  The [December review](reviews/2026-12-20.md) links the findings to [measurements and source digests](evidence/2026-12-20.json).

The [five portable tools](tools/README.md) grade answers, inspect model files, check context use, coordinate GPU handover, and resume downloads.  Try the [offline checks](tools/README.md#offline-checks) without a GPU.  The [historical client example](harness/README.md) shows how five agents ended up sharing one slot.

<br>

## Investigations

Browse the [full index](notes/README.md) or start with one of these topics.

| Topic | Examples |
|---|---|
| [Memory and model files](notes/README.md#memory-and-model-files) | Weight precision, cache size, and models that fit until the first request |
| [Engines and scheduling](notes/README.md#engines-and-scheduling) | Vulkan and ROCm, speculative decoding, and parallel requests |
| [Evaluation and retrieval](notes/README.md#evaluation-and-retrieval) | Scoring errors, output limits, document search, and index compatibility |
| [Upgrades and recovery](notes/README.md#upgrades-clients-and-recovery) | Operating system changes, local patches, backups, and deployment checks |

<br>

## Environment

The [first Box tests](notes/02-vulkan-vs-rocm.md) used one RX 7900 XTX.  The [7 November review](reviews/2026-11-07.md) covered that card alongside an R9700.  [A second R9700 replaced the XTX](CURRENT.md#what-counts-as-current) on 13 November 2026.  The December review checked configurations and existing results without loading models.

<br>

## Licence

[MIT](LICENSE).  See the [security policy](SECURITY.md) for private reporting.
