# Strix

[Both machines](../CURRENT.md)  /  [Box](box.md)  /  [Operations](operations.md)

The CPU and Radeon 8060S share 64 GB.  The default coding engine and the on-demand model each used about 48 GiB of graphics memory in the installation checks.  They take turns.

## Two engines, one memory pool

| Setting | Default coding and vision | On demand |
|---|---|---|
| **Weights** | Cyber-Frost 35B, Q6_K with a revised multi-token prediction head | NemoChonk Nano 95B-A7B Preview, mixed GGUF |
| **Engine** | gufo with decode priority | llama.cpp Vulkan |
| **Sessions** | 3 at 262,144 tokens each | 1 at 131,072 tokens |
| **Drafting** | Multi-token prediction (MTP) | Off |
| **Vision** | BF16 projector | Q8_0 projector |
| **Loaded allocation** | About 47.5 GiB | About 47.6 GiB |
| **Free RAM at installation** | About 5.4 to 5.8 GiB | About 7.4 to 8.1 GiB |

The 19 December readings describe loaded engines.  The [longer Nano test](../notes/24-serving-nano.md) later recorded just 3.29 GiB free at its lowest point.  The graphics driver can use shared pages beyond the fixed 2 GiB reservation.  Adding the driver's reported allowance to installed RAM would count memory twice.

## What happens on a switch

| Stage | Behaviour |
|---|---|
| **Select** | Keep the session and its supporting requests on the same model.  A title or a worker request for the other model could trigger a swap. |
| **Drain** | The router lets requests finish, then stops the loaded engine.  The supervisor checks that memory has become available. |
| **Load** | The installation tests took about 20 seconds to switch to Nano and 30 seconds to return.  Either engine can stop after 300 idle seconds. |
| **Reuse** | Nano allows 2 GiB of prompt cache in RAM and 6 GiB on disk.  Two rounds of 14 checks passed before a separate probe proved the disk cache survived a swap on the third round. |

The default model gives active replies a turn while it reads a long new prompt.  That [scheduling change](../notes/23-scheduling-a-long-prompt.md) improved continuity and missed two acceptance limits.  The [weight comparison](../notes/22-where-to-spend-the-bits.md) explains how the second model fits.

## Services sharing the host

| Service | Implementation | What to verify |
|---|---|---|
| **Document text** | LightOnOCR-3 0.8B Q8_0 with a BF16 projector, 8,192 tokens | Read the loaded model name.  The service label predates the model.  Check numbers separately from ordinary text. |
| **Embeddings** | Qwen3 Embedding 0.6B Q8_0, last-token pooling, 8,192 tokens | Compare stored vectors and the consumer's page results before changing the index. |
| **Speech input** | Whisper starts on demand | A listening socket can exist while the worker sleeps. |
| **Speech output** | Kokoro on the CPU | An active process alone says nothing about audio quality. |
| **Client and workers** | Web and coding clients select a local model or pass a compatible request to Box. | Check a real routed request, including streamed tool arguments and the following turn. |

The standalone reranker was disabled at review.  The [OCR and embedding trials](../notes/27-reading-and-finding-pages.md) explain why the earlier models stayed in service.  The review did not transcribe audio, synthesise speech, or inspect chat content.

[December sources](../reviews/2026-12-20.md)  /  [Exceptions and recovery](operations.md)
