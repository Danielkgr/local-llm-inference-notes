# 25. How many workers fit

[All notes](README.md)  /  [Box](../engineering/box.md)  /  19 and 20 December 2026  /  [Sources B05 and B06](../reviews/2026-12-20.md)

A seven-slot model took six workers while a four-slot model took three.  The request launching the workers still occupied a slot.  Strix accepted the other three workers in each trial.

## Establish the load

The first experiment ran one to eight streams on each Box model.  Each stream returned its own marker and none returned another stream's marker.  The rates below count all generated tokens over the time between the first and last output across streams.

| Concurrent streams | Swift Qwen4, tokens/s | Flash-Next, tokens/s |
|---:|---:|---:|
| 1 | 286 | 266 |
| 2 | 389 | 363 |
| 4 | 470 | 510 |
| 6 | 514 | 523 |
| 8 | 501 | 583 |

Adding the individual rates at eight streams gives 848 and 693 tokens/s.  Those sums hide staggered starts.  The cache reused prefixes only to a 2,048-token boundary.  All eight streams decoded together for only 26% of the measured interval on Swift and 65% on Flash-Next.

The predeclared rule chose four and seven slots.  The measurements do not establish hard engine limits.  With six workers reading roughly 85,000 tokens between them, the main stream fell from 265 to 129 tokens/s on Swift and from 243 to 113 on Flash-Next.

## Route real workers

A fixed worker model can need the same cards as the main session.  For eligible models, the router now follows the main request's choice.  A worker cannot change it by requesting another model.

| Trial | Box workers | Strix workers | Markers returned | Routing checks |
|---|---:|---:|---:|---:|
| Flash-Next | 6 | 3 | 9/9 | 9/9 |
| Swift Qwen4 | 3 | 3 | 6/6 | 8/9 |

The second trial failed the rule against any conflict event.  The last model poll still showed the previous model during the switch.  That state cleared before dispatch.  Neither trial recorded a queue wait.  Changing partners with workers in flight and queuing beyond both hosts' capacity had only unit coverage.
