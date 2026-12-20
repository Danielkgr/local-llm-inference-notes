# 22. Which weights to compress

[All notes](README.md)  /  [Strix](../engineering/strix.md)  /  19 December 2026  /  [Source S08](../reviews/2026-12-20.md)

Two versions of NemoChonk Nano occupied 49.2 GB each.  Keeping the first half of each expert at its original precision produced **94.7% agreement** with the original model on the prose sample.  Reversing the choice gave 90.4%.

## Memory budget

The lossless conversion took 59.9 GB on disk and about 51.4 GiB of graphics memory when loaded.  The host had about 3.9 GiB of free RAM left.  That left little room for longer prompts and other applications.

An expert expands its input through an up-projection, then reduces it through a down-projection.  The experiment stored dense layers in Q6_K and changed which expert projections kept their original MXFP4 values.

![At 49.2 GB, retaining the up-projection reduced prose divergence from 0.0638 to 0.0165.](../assets/precision.svg)

## Compare against the lossless file

The CPU evaluation used 24 prose chunks and 16 code chunks of 512 tokens.  Top-one agreement counts identical first choices.  Lower Kullback-Leibler divergence (KL) means the predicted probabilities stayed closer to the reference.

| Up / down | File | Prose KL | Prose agreement | Code KL | Code agreement |
|---|---:|---:|---:|---:|---:|
| Q3_K / Q3_K | 44.5 GB | 0.0758 | 89.6% | 0.0586 | 94.0% |
| Q3_K / MXFP4 | 49.2 GB | 0.0638 | 90.4% | Incomplete | Incomplete |
| MXFP4 / Q3_K | 49.2 GB | 0.0165 | 94.7% | 0.0154 | 96.9% |

All three Vulkan builds decoded between 39.4 and 40.1 tokens/s in the installation probes.  Strix kept the MXFP4 up-projection and compressed the down-projection.  The draft head added about 1.4 GiB for a gain ranging from zero to 9%, so the served build leaves it off.

The matched file sizes isolate a useful choice for this model.  The [subsequent workload test](24-serving-nano.md) checked behaviour under a much longer prompt.
