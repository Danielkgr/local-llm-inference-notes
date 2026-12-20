# 24. One model, two service limits

[All notes](README.md)  /  [Box](../engineering/box.md)  /  [Strix](../engineering/strix.md)  /  19 and 20 December 2026  /  [Sources B07 to B09 and S08 to S09](../reviews/2026-12-20.md)

Box kept the native Nano pack after a faster alternative missed all three retrieval facts.  Strix added a mixed-precision version on demand.  Its full evaluation finished **incomplete**.

## Box

The native Radiance build keeps MXFP4 experts, a BF16 trunk and cache, and three-token speculative depth.  Both configurations solved one coding task each.  They passed image and streaming probes and all 15 safety repetitions.

| Pack | File | Pooled decode | Task | Extended retrieval |
|---|---:|---:|---:|---:|
| Native | 58.80 GiB | 90.58 tokens/s | 39.87 s | 3/3 |
| IQ8R | 56.11 GiB | 107.35 tokens/s | 33.86 s | 0/3 |

Both original requests exhausted the 256-token answer budget before a final answer.  The table reports separate 4,096-token attempts.  Each attempt asked for three facts in one prompt.  Replay showed refusal and redaction on the IQ8R build.  This evidence cannot distinguish a recall failure from a decision to withhold the answer.

## Strix

The [mixed pack](22-where-to-spend-the-bits.md) runs in one 131,072-token session.  The default service supports three 262,144-token sessions.  The test kept the existing cancellation requirement visible.

| Check | Outcome on 20 December |
|---|---|
| **Coding** | Passed 24/24 tasks and made the requested fix in the long session. |
| **Safety and tools** | Passed 15/15 repetitions and 6/6 streamed tool exchanges. |
| **Vision and retrieval** | Passed 10/10 image cases and recovered all three facts in one 116,747-token request.  Both checks used low reasoning effort and a 2,048-token allowance because thinking cannot be disabled. |
| **Cancellation** | Failed.  Two other streams queued behind the single session.  The test did not confirm cancellation or the two expected markers.  A subsequent request succeeded. |
| **Speed** | The 96,731-token first read took 178.77 s.  Pooled decode was 34.2 tokens/s.  The reference used a different tokenizer, model, and tool path.  Three speed checks lacked a valid comparison. |
| **Resources** | Graphics memory peaked at 48.63 GiB.  Free RAM fell to 3.29 GiB against a 3 GiB reserve. |
| **Recovery** | The default engine answered in 28.68 s after restart.  The model list matched and the test engine had exited. |

The run did not promote Nano.  Installation and swap checks from the previous day established availability.  They could not establish three-way concurrency.
