# 23. Giving active replies a turn

[All notes](README.md)  /  [Strix](../engineering/strix.md)  /  13 December 2026  /  [Sources S04 to S07](../reviews/2026-12-20.md)

Two responses were already streaming when a third request arrived with a cold prompt of about 249,000 tokens.  The gufo scheduler let the active responses run more often while it processed the prompt.  The longest pause fell from **2.16 seconds to 0.42 seconds** for both streams.

## The trade

The candidate doubled the number of times prompt processing yielded to the decoders, from 427 to 854.  Both builds used the same Cyber-Frost 35B weights and draft head.

| Measure | Reference | Candidate |
|---|---:|---:|
| First reply during prefill, tokens/s | 8.43 | 14.35 |
| Second reply during prefill, tokens/s | 3.90 | 6.65 |
| First reply, longest gap | 2.1605 s | 0.4250 s |
| Second reply, longest gap | 2.1605 s | 0.4250 s |
| New request, time to first token | 150.23 s | 168.62 s |

The new request missed its 157.74-second limit.  A separate serial test with matched cache counts also failed.  Decode fell from 134.96 to 117.21 tokens/s against a 128.22 floor.  Fresh and returning prompt times passed.

## Decision

The mixed run failed, and a follow-up was incomplete.  The separate serial check established the second miss.  A specific exception accepted both the cold wait and the serial slowdown to favour continuity under load.  The changeover verified a real answer in 36.28 seconds.

Three sessions remain available.  The result applies to this pattern of two active replies and one large new prompt.  A user sending one request at a time experiences a different trade.
