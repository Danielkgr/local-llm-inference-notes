# Box

[Both machines](../CURRENT.md)  /  [Strix](strix.md)  /  [Operations](operations.md)

Two 32 GB cards give Box a choice.  A smaller model can leave a card free for a second job.  Splitting the model gives it access to both cards, at the cost of moving data between them.

## The path to each card

| Card | Host connection | Allocation |
|---|---|---|
| **A** | PCIe 4.0 x16 to the CPU | Single-card Muse or image generation |
| **B** | PCIe 4.0 x4 through the chipset | A smaller text or vision model |
| **A and B** | Both links | One large model, including any draft model and working buffers |

Both R9700s have the same device type.  Placement uses stable device identity.  To check bandwidth, trace each card back to the host bridge.  Both endpoints reported x16, but the second upstream link negotiated only four lanes.  Link width alone cannot explain a timing difference.

The power limit changed from 270 W to 330 W per card on 5 December.  The change also removed the 50 mV undervolt.  The limit describes a setting, not measured consumption.  The 17 December comparison held both settings fixed.

## Model placement

The router grants one reservation per card.  The table groups 14 model configurations by placement.  An extra selector applies a control vector to Flash-Next in its existing process, giving 15 choices.  A control vector changes model behaviour without a second copy of the weights.

| Cards | Model and format | Engine | Choices |
|:--:|---|---|:--:|
| A | Muse Glimmer 1.5 IQ4R, two variants | Radiance | 2 |
| B | Qwen3.8 27B Quark and Swift 1.5 27B | SlyBase Radiance | 2 |
| B | OrcaCyber Nano 1.0 with vision | llama.cpp HIP | 1 |
| A + B | Flash-Next IQ3T and its selector | Radiance | 2 |
| A + B | Swift Qwen4 IQ8R with DFlash2 | Radiance | 1 |
| A + B | Cyber-Frost 35B IQ8R and 3.8 IQ3T | Radiance | 2 |
| A + B | MedGemma 2 26B with DFlash | Radiance | 1 |
| A + B | DeepSeek V4.1 Flash 1214, standard and steered | Maya-XS | 2 |
| A + B | Muse Glimmer 1.5 IQ8R | Radiance | 1 |
| A + B | NemoChonk Nano 95B-A7B Preview | Radiance | 1 |

The standard text configurations target 262,144 tokens, except MedGemma at 204,800.  Context, the number of sessions, and the cache available to concurrent sessions are separate limits.  A configured entry can be idle.  An engine name in a launcher can also outlive the engine it starts.

## From a request to a worker

The client chooses a model.  The router checks whether that model already holds the cards it needs.  A compatible request can use the loaded engine.  A switch must account for in-flight work, then release the previous allocation before the next load.

For supported coding sessions, workers can follow the main model on Box.  The main turn itself occupies one slot while it launches workers.  In the [routing test](../notes/25-parallel-workers.md), six workers joined a seven-slot model and three ran on Strix.  Those slots share an engine.  They are independent of the two card reservations.

## Weight placement and vision

The first DeepSeek comparison allowed 6,144 output tokens.  The incumbent solved four of eight workflows, the Coder pack solved five, and a local mixed pack solved six.  After one larger response on capped tasks, the counts were six, six, and seven.  One Coder answer still hit the limit.

On 18 December, Maya-XS replaced that local pack.  The replacement uses 384 routed experts per layer, a mix of IQ1_S and IQ2_XXS, Q6_K Engram, and a DSpark-XS2 draft.  Five weight shards span three NVMe drives.  The installer checked all 17 files and used hard links within each volume to separate the active names from trial names.  A hard link shares the same data, so a separate copy is still needed for recovery.

The standard variant passed 11 image cases and recovered three facts from one 237,507-token prompt.  Both variants passed chat, streamed tools, and three image cases on each of two client formats after the switch.  The steered variant had no independent full suite.  Changes to experts, precision, draft, and placement prevent a speed comparison with the earlier pack.

## Other work on Box

| Workload | Constraint and check |
|---|---|
| **Image generation** | ComfyUI uses card A.  A request to unload can return before memory becomes available.  Wait for the allocation to fall before starting a competing model.  The [portable helper](../tools/README.md#gpu-handover) has a timeout and cannot guarantee exclusivity. |
| **Search** | WeMM Omni runs on the CPU for explicit searches.  The [search trial](../notes/27-reading-and-finding-pages.md) used public and synthetic material in a separate index. |
| **Large packs** | Include staging space, working buffers, cache, and recovery copies.  The 119.32 GiB Flash estimate was a capacity exercise.  No inference run tested that pack. |

[December sources](../reviews/2026-12-20.md) cover placement, engine changes, and measurements.  [Exceptions](operations.md#deployment-exceptions) stay attached to the relevant runs.
