# Box and Strix

**20 December 2026**  /  [Overview](README.md)  /  [Evidence and limits](reviews/2026-12-20.md)

Box spends dedicated graphics memory on large models and parallel work.  Strix shares one memory pool across inference and the applications that use it.  The two hosts exchange requests.  They do not split a single model across the network.

![Two independent GPU allocations on Box and one shared memory pool on Strix.](assets/systems.svg)

## Hardware

| Component | [Box](engineering/box.md) | [Strix](engineering/strix.md) |
|---|---|---|
| **Platform** | ASRock B760 Pro RS/D4 | GMKtec EVO-X2 |
| **CPU** | Intel Core i5-14600KF, 14 cores, 20 threads | AMD Ryzen AI Max+ 395, 16 cores, 32 threads |
| **Memory** | 96 GB DDR4 at 3,200 MT/s | 64 GB shared at 8,000 MT/s |
| **Graphics** | Two Radeon AI PRO R9700 cards, 32 GB each | Integrated Radeon 8060S |
| **GPU path** | PCIe 4.0 x16 direct and x4 through the chipset | Shared system memory, 2 GiB fixed graphics allocation |
| **Local storage** | Three NVMe drives, 500 GB, 1 TB, and 2 TB | One 2 TB NVMe drive |
| **System** | Ubuntu LTS | Ubuntu LTS |

The memory and disk figures use nominal capacities.  The fixed graphics allocation on Strix forms part of its 64 GB.  Box can also hold weights in system memory, but transferring them carries a cost.

## Which machine does the work

| Request | Execution |
|---|---|
| **Large model** | The Box scheduler reserves one or both cards.  A two-card request needs both free. |
| **Coding session** | Strix can run three sessions on its default model.  A compatible Box model can share the worker load. |
| **Alternative model** | Strix drains the active engine before loading Nano for one session. |
| **Images and documents** | Box handles image generation and optional CPU search.  Strix handles OCR, embeddings, and voice. |

## What counts as current

The [Box catalogue](engineering/box.md#model-placement) covers 14 configurations and one additional selector.  The [Strix catalogue](engineering/strix.md#two-engines-one-memory-pool) covers the default and on-demand engines.  Configured, loaded, and qualified describe different states.  The review checked settings and prior results without loading models.

| Period in 2026 | Hardware or software change |
|---|---|
| **Early tests** | Box ran one 24 GB RX 7900 XTX.  The [backend comparison](notes/02-vulkan-vs-rocm.md) applies to that card. |
| **7 November** | The [mixed-card review](reviews/2026-11-07.md) covered the XTX and one 32 GB R9700.  Strix used HaloBox for coding. |
| **13 November** | A second R9700 replaced the XTX.  The two host links still have different widths. |
| **5 to 13 December** | Box changed its power settings.  Strix changed its default weights, draft head, and scheduling policy. |
| **16 to 20 December** | Box changed its large-model packs and worker routing.  Strix added a second engine on demand. |

See [operations and exceptions](engineering/operations.md) for upgrade, storage, and recovery checks.  The [measurement rules](METHOD.md) explain how to read the results.
