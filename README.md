# jsaki2

Android engineer working one layer below the app — on the model runtime. Quantized LLMs that run
offline on a phone: streaming into Compose without dropping a frame, and staying inside the memory
and thermal budget the hardware actually has.

| [GitHub](https://github.com/jsaki2) | [Email](mailto:jsaki2@users.noreply.github.com) | [Lab](https://jsaki2.github.io) |
| :-- | :-- | :-- |

## What fits a phone

The numbers I run before committing to a model size. Weights and KV cache are exact; decode speed
assumes a bandwidth-bound kernel at 55 % efficiency on LPDDR5X (51 GB/s), KV cache in fp16,
3 GB of a 12 GB device left to the OS.

| Model | Precision | Context | Resident | Decode | First token |
| :-- | :-- | --: | --: | --: | --: |
| 0.5B | int4 | 2 048 | 0.88 GB | 31.7 tok/s | 0.18 s |
| 3B | int4 | 4 096 | 2.37 GB | 11.8 tok/s | 1.61 s |
| 3B | int8 | 4 096 | 3.87 GB | 7.2 tok/s | 1.61 s |
| 7B | int4 | 4 096 | 4.37 GB | 6.4 tok/s | 3.69 s |
| 7B | int4 | 8 192 | 4.84 GB | 5.8 tok/s | 7.33 s |

`decode ≈ bandwidth × efficiency ÷ resident bytes` ·
`first token ≈ context ÷ prefill rate`

7B at 4K answers roughly three times slower than 3B at 4K, and most of that wait happens before
the first token — which is the part people actually notice.

## What I'm building

**A budget calculator for phones** — the same arithmetic as above, with sliders for parameters,
context, precision, device memory and bandwidth. It recomputes resident memory, decode speed and
time-to-first-token as you move them; the table above is one setting of it.

The rest sits in private repos while it's half-finished. Areas it touches:

- **Android platform** — Compose and process death, Coroutines/Flow, Binder & AIDL, HAL, power and thermal *(daily)*
- **Streaming UX** — token-by-token rendering in Compose without jank; cancellation and backpressure *(building)*
- **Evaluation** — small harnesses for edge models: latency, memory, output quality on real prompts *(building)*

## What I'm learning

- **On-device inference** — LiteRT, llama.cpp, ONNX Runtime; picking NPU / GPU / CPU delegates by
  measurement instead of reputation, and reading the runtime source when the numbers don't add up
- **Quantization** — int4 / int8 weight-only, group size, and what the accuracy cost looks like
  outside a benchmark table
- **Edge retrieval** — RAG over local notes: chunking, index size, and how much of the memory budget
  it can share with the model

## Reading

llama.cpp's ggml backend · ExecuTorch delegate docs · Android thermal HAL · Perfetto beyond the basics

<!-- when repos go public, list them here, one line each:
- **[repo-name](https://github.com/jsaki2/repo-name)** — what it does, `Kotlin`
-->

If you're further along on any of this, I'd like to hear what you'd do differently.
