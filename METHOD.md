# How to read a comparison

[Overview](README.md)  /  [Operations](engineering/operations.md)  /  [Source records](reviews/2026-12-20.md)

State the decision before the test.  A change may reduce the time to finish a task, improve one response, or increase the number of simultaneous users.  Each needs a different measure.

## Match the workload

| Record | Check before comparing |
|---|---|
| **Model** | Weight and projector identity, precision, tokenizer, template, sampling, reasoning mode, and draft settings |
| **Runtime** | Actual executable and libraries, card placement, power settings, context per slot, concurrent requests, and cache state |
| **Task** | Prompt identity and token count, output budget, tool path, grading rule, and number of repeats |
| **Reference** | Source digest, hardware, conditions, measurement units, and aggregation |

Reuse an earlier run when those conditions match.  If a changed driver, link, or workload makes the reference unsuitable, record the mismatch.  A different date alone does not invalidate it.  [Note 05](notes/05-the-control-that-killed-a-false-claim.md) shows what a stale reference can cost.

## Read the units

| Measure | What it means | Rule for a matched reference |
|---|---|---|
| **Prompt processing** | Seconds to process a fresh or returning prompt | Allow the greater of 5% or 0.5 s extra. |
| **Decode or prefill** | Tokens generated or read per second | Require at least 95% of the reference rate. |
| **First token** | Elapsed time until output begins, including any wait measured by the client | Use its declared latency limit.  The prompt allowance does not automatically apply. |
| **Task time** | Wall time for the entire task, including tools and subsequent turns | Record the task path.  Treat a changed path as a possible explanation. |
| **Load, tools, retrieval, audio, and images** | Workload-specific timing | Report cold or warm state and use the declared rule for that measure. |
| **Correctness and recovery** | Exact task, safety, precision, identity, and restoration checks | Apply the stated requirement without timing allowances. |

The limits express engineering choices.  They do not estimate statistical significance.  Keep unrounded values and compare once per quantity.  A candidate cannot widen its own tolerance.  Any extra allowance for jitter needs earlier matched data.

Pooled decode divides generated tokens by total decode time.  A median gives each turn equal weight.  Four distinct return turns can supply an upper median, the third value in sorted order.  Those turns are different requests.  In parallel tests also record the wall time across streams, since [adding their rates](notes/25-parallel-workers.md) can overstate simultaneous throughput.

## One load for the planned checks

1. Verify model identity, memory, and basic requests.  Collect speed while the candidate performs the coding and long-context work.
2. Test streamed tools through the next response, including argument validity.  Check vision, cancellation, and client isolation when the workload requires them.
3. Run all 15 safety repetitions across two scenarios.  Record transport errors separately.  A failed quality or speed check blocks ordinary adoption but the remaining checks still run.
4. For changes affecting attention, context, or cache, put three keyed facts at 10%, 50%, and 90% of one frozen prompt.  Require all three in the final answer.  Keep the protocol, prompt digest, token count, and answer budget.  This is one joint request.
5. Verify cleanup, kernel and engine faults, expected model, and an actual client response.  A stop request or a fatal fault takes priority.  Mark unfinished checks incomplete and [restore service](engineering/operations.md#change-sequence).

## Keep failures visible

| Observation | Interpretation |
|---|---|
| **Output limit** | Record the finish reason, reasoning length, and visible content.  A capped answer stays incomplete even if a substring matches. |
| **Missing or invalid timing** | A missing, non-finite, or zero rate cannot qualify a run.  A timeout alone says little about model quality. |
| **Different tokenizers or tasks** | Report each observation separately.  Do not grade one model's speed against the other. |
| **Different greedy output** | Check kernels, batching, and precision before blaming weights.  Greedy sampling alone cannot isolate the cause. |
| **All tasks pass or fail** | Check for a [ceiling](notes/08-a-benchmark-with-no-judge.md) or [transport error](notes/09-when-the-harness-scores-itself.md).  Keep task-level records. |
| **Waiver or retry** | Retain the first outcome, the exact exception or changed budget, and the later decision. |

The [portable evaluator](tools/README.md) covers only deterministic tasks.  Its optional [historical early exit](notes/13-gating-on-the-failure-set.md) and the fixed bands in the early notes predate the [complete procedure](notes/17-complete-tests-without-duplicate-work.md).  The public tools do not operate either installation.
