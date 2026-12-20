# 26. Separate draft acceptance from engine speed

[All notes](README.md)  /  [Box](../engineering/box.md)  /  17 December 2026  /  [Sources B01 and B15](../reviews/2026-12-20.md)

Swift Qwen4 decoded **20.7% faster on the coding task**.  Across the full load the improvement was 6.4%.  The engine and draft model changed together.

## Compare like work

The four configurations used both R9700 cards at the same power settings as their respective 12 December references.  Each candidate used one load.  The coding prompts ranged from 98,323 to 98,441 tokens.  The table compares pooled decode within each row.

| Model | Before, tokens/s | After, tokens/s | Safety | Initial decision |
|---|---:|---:|---:|---|
| Cyber-Frost 35B | 289.603 | 289.824 | 15/15 | Adopt |
| Swift Qwen4 | 265.132 | 320.127 | 15/15 | Adopt |
| Cyber-Frost 3.8 | 224.980 | 213.416 | 14/15 | Restore |
| Flash-Next | 247.084 | 237.305 | 15/15 | Adopt |

All four completed the coding task, streamed a tool call, and recovered three facts apiece from one long prompt per model.  A small speed loss can pass the [5% rule](../METHOD.md#read-the-units).  Cyber-Frost 3.8 fell below the 213.731 tokens/s floor and missed one safety check.  A later waiver covered those two misses.

## Read the counters

The draft model proposes several tokens.  The target checks them and keeps the accepted sequence.  More accepted tokens can increase throughput without making an individual step any faster.

| Swift Qwen4 over the full load | Before | After |
|---|---:|---:|
| Time per step | 8.843 ms | 8.811 ms |
| Tokens per step | 2.511 | 2.662 |
| Draft acceptance | 50.9% | 55.8% |
| Decode | 283.9 tokens/s | 302.1 tokens/s |

The counters support a draft explanation.  A test that changed only the drafter would be needed to isolate its contribution.  The [earlier n-gram test](03-speculative-decoding-is-lossy.md) shows why a faster counter also needs an output check.
