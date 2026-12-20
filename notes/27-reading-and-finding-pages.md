# 27. Check the page and its numbers

[All notes](README.md)  /  [Strix](../engineering/strix.md)  /  [Box](../engineering/box.md)  /  1 and 13 December 2026  /  [Sources S01 and B04](../reviews/2026-12-20.md)

A faster reader missed more numbers.  A replacement embedding model found the right document just as often but found the right page less often.  Neither result justified a switch.

## Read 24 pages

The Strix trial compared the existing LightOnOCR reference with PaddleOCR-VL using the candidate's recommended prompt.  Higher recall, precision, and numeric scores are better.

| Reader | Time | Recall | Precision | Numeric score |
|---|---:|---:|---:|---:|
| LightOnOCR-3 | 137.21 s | 0.8896 | 0.9455 | 0.7856 |
| PaddleOCR-VL | 85.48 s | 0.8613 | 0.8781 | 0.7024 |

The candidate met the 144.07-second limit but lost on all three quality measures.  Using the existing transcription prompt took 168.78 seconds and four outputs hit their length limit.

## Find the right page

Harrier and Qwen3 Embedding each ranked the expected item first in 48/48 cases.  The fixture repeated 16 queries three times.  The next test built a separate index from 224 chunks and used 20 questions, 18 of them answerable.

| Hybrid search, first eight hits | Qwen3 | Harrier |
|---|---:|---:|
| Correct document | 18/18 | 18/18 |
| Correct page | 15/18 | 14/18 |

That one-page difference gives no reason to re-embed existing collections.  The [earlier runtime test](18-a-passing-embedding-suite-that-could-not-replace-the-index.md) also checks whether new queries still work against old vectors.

## A separate search collection

Box uses WeMM Omni on the CPU for explicit searches.  The audit reconciled 191 manual passages, five public media items, and 14 synthetic entries.  A fixed panel of six manual queries and four synthetic queries returned an answer-bearing first hit every time.

A separate query needed the second result for the relevant instruction.  Some media filters had only one eligible item.  They tested connectivity, with no way to measure ranking quality.  The trial left the existing indexes in place.
