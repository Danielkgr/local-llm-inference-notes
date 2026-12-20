# Portable tools

[Overview](../README.md)  /  [Measurement rules](../METHOD.md)

These five tools work independently.  The Python scripts require Python 3.8 or later.  Only the context reader needs PyYAML.  The offline tests use synthetic data and loopback servers.

| Task | Tool | Limit |
|---|---|---|
| **Grade a run** | [run-eval.py](model-eval/run-eval.py) | Deterministic tasks cover only part of the host checks. |
| **Identify a model** | [gguf-arch.py](gguf-arch.py) | Reads the header without loading tensors. |
| **Hand over a GPU** | [gpu-mutex-guard.sh](gpu-mutex-guard.sh) | Bounded wait, no exclusive lock. |
| **Check context use** | [context-readout.py](context-readout.py) | Reads counts and identifiers from a local chat database. |
| **Resume a download** | [resume-dl.py](resume-dl.py) | Checks ranges and size.  Verify the source digest separately. |

<br>

## Offline checks

From the repository root, preview task selection without contacting a model.

```sh
python3 tools/model-eval/run-eval.py --dry-run
python3 tools/model-eval/run-eval.py --tier legal --dry-run
```

<details>
<summary>Run the local test suite with Python 3.13</summary>

```sh
python3.13 -m venv .venv
.venv/bin/python -m pip install -r requirements-dev.txt
.venv/bin/ruff check .
.venv/bin/ruff format --check .
.venv/bin/mypy
.venv/bin/pytest -q
bash -n tools/gpu-mutex-guard.sh
.venv/bin/shellcheck tools/gpu-mutex-guard.sh
.venv/bin/python tools/model-eval/gen-hard-tasks.py
.venv/bin/python tools/model-eval/gen-legal-tasks.py
git diff --exit-code -- tools/model-eval/tasks-hard.json tools/model-eval/tasks-legal.json
```

The [workflow](../.github/workflows/ci.yml) runs the tests and regenerates both task files on Python 3.8 and 3.13.  Shell checks cover syntax and static analysis.  The tests exercise no real GPU handover.

</details>

<br>

## Model evaluation

Supply a chat completions endpoint with a compatible model list.  Name the model explicitly to limit the run.  Without `--models`, the evaluator can send tasks to every model the server advertises.

```sh
python3 tools/model-eval/run-eval.py --endpoint "$MODEL_EVAL_ENDPOINT" \
  --models "$MODEL" --tier core --category code
```

| Selection | Cases | Source |
|---|---:|---|
| `--tier core` | 23 | [Core tasks](model-eval/tasks.json) |
| `--tier hard` | 27 | [Generator](model-eval/gen-hard-tasks.py) and [tasks](model-eval/tasks-hard.json) |
| `--tier all` | 50 | Core and hard, the default |
| `--tier legal` | 12 | [Generator](model-eval/gen-legal-tasks.py) and [synthetic tasks](model-eval/tasks-legal.json) |

Graders check text, regular expressions, numeric tolerances, exact words, word counts, or JSON keys.  The synthetic legal tier checks extraction, definitions, cross-references, and whether an answer is absent.  It publishes no model scores and makes no statements about the law.

Each run records resolved sampling, budget, task selection and hash, finish reasons, reasoning length, and timings.  The default output budget is 16,000 tokens.  A capped response remains incomplete even if it contains the expected text.  See [budget failures](../notes/15-the-same-false-negative-five-times.md).

<details>
<summary>Compare a baseline and inspect the historical early-exit option</summary>

```sh
cd tools/model-eval
./run-eval.py --models "$MODEL" --baseline previous.json
./run-eval.py --baseline previous.json --gate passed --dry-run
./run-eval.py --models "$MODEL" --baseline previous.json \
  --gate passed --order baseline-slowest --gate-stop-after 2
./run-eval.py --models "$MODEL" --baseline previous.json --gate failed
```

Compare matching tasks and settings.  A percentage cannot make distinct workloads comparable.  The [historical gate](../notes/13-gating-on-the-failure-set.md) retries a new failure once.  Transport failures, empty replies, and capped outputs remain incomplete and cannot trigger a content-failure stop.  The results include the selection and `complete_suite`.  Early exit requires one job.

Box and Strix now [finish the planned suite](../notes/17-complete-tests-without-duplicate-work.md) after a failed speed or quality check.  A portable score cannot qualify a deployment.

</details>

<br>

## Model files

```sh
python3 tools/gguf-arch.py model.gguf --all
python3 tools/resume-dl.py "$URL" model.gguf --expect "$BYTES"
```

The header reader reports architecture and optional shape fields.  The downloader checks the response range, offset, length, total, and encoding before appending.  It checks the file signature at completion.  A replacement file of the same size still needs an independent digest check.  Network errors, server errors, 408, and 429 trigger retries.

<br>

## GPU handover

```sh
bash tools/gpu-mutex-guard.sh /path/to/llama-server --model model.gguf
```

The wrapper waits for an active render, requests an unload, and waits for the driver to release memory.  It needs curl and Python.  On AMD it uses `rocm-smi` or sysfs.

> [!WARNING]
> The server still starts after a timeout.  A failed queue query can look empty, and an unload can fail.  Use a separate scheduler when exclusive access matters.

The settings are `COMFY_URL`, `COMFY_UNIT`, `VRAM_FREE_BYTES`, `RENDER_WAIT_SECS`, `VRAM_WAIT_SECS`, and `PRE_EXEC_HOOK`.  Use only trusted commands for the hook.

<br>

## Context use

```sh
python3 tools/context-readout.py --chats 400 --config config.yaml --db webui.db
```

SQLite parses stored chat JSON and returns only model identifiers and prompt counts to Python.  The reader compares usage against per-slot limits from direct context and parallel flags.  It reports unknown limits when it cannot resolve them.  It cannot interpret arbitrary launch scripts, proxies, or macros.  Keep the database and identifying output private.
