# 21. One card finished the coding task sooner

[All notes](README.md)  /  [Box](../engineering/box.md)  /  19 and 20 December 2026  /  [Sources B09 to B12](../reviews/2026-12-20.md)

Muse Glimmer 1.5 IQ4R took **62.05 seconds on one card** and **78.94 seconds on two**.  Splitting the model increased decode speed, but reading the first prompt took 22.58 seconds longer.

![Muse IQ4R prompt and task durations in seconds on one and two cards.](../assets/muse.svg)

## Placement

Both runs used the same IQ4R pack and Radiance 2.10.0.  The initial prompt contained 94,901 tokens.  Each configuration ran once and solved the task.

| Measure | One R9700 | Two R9700s |
|---|---:|---:|
| Load | 8 s | 10 s |
| First prompt | 43.50 s | 66.08 s |
| Median return | 0.923 s | 1.142 s |
| Pooled decode | 56.04 tokens/s | 77.62 tokens/s |
| Whole task | 62.05 s | 78.94 s |
| Peak memory on A / B | 31.49 / 0.07 GiB | 20.57 / 20.52 GiB |

The task clock excludes loading.  After the first prompt, the two-card run saved 5.69 seconds.  That left a 16.89-second advantage for one card on this task.  A longer answer or a shorter prompt could change the result.  This experiment did not isolate the cost of the x4 link.

The one-card run also recovered three facts from one 254,305-token prompt.  The two-card comparison did not repeat that test.  Startup reported a shared cache for 1,474,384 tokens on one card.  Eight available slots therefore cannot all hold 262,144 tokens at once.

## Precision

The 22.44 GiB IQ4R pack saved 11.60 GiB over IQ8R.  The conversion calibrated 364 tensors and kept 897 byte-identical, including the vision and draft tensors.  A separate comparison held both packs on two cards, used the same 8,192-token window and 8-bit cache, and disabled drafting.

| Agreement with the BF16 reference | IQ8R | IQ4R |
|---|---:|---:|
| C++ | 99.05% | 95.95% |
| Documentation | 98.48% | 92.84% |
| Python | 98.31% | 89.20% |
| Synthetic tool arithmetic | 95.70% | 88.67% |
| All 21,646 positions in 11 documents | 97.67% | 91.36% |

Agreement counts positions where both models chose the same most likely next token.  It cannot predict how many coding tasks a model will solve.  The IQ8R task took 104.28 seconds but also used nine tool calls with four execution errors.  The single-card IQ4R run used five with none.  That comparison changes precision, placement, and work performed.

Box kept the two-card IQ8R option and added the one-card IQ4R variants.  A compatible model can use the other card.
