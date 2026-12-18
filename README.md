# jsaki2

Android engineer working one layer below the app — on the model runtime. Quantized LLMs that run
offline on a phone: streaming into Compose without dropping a frame, and staying inside the memory
and thermal budget the hardware actually has.

| [Lab](https://jsaki2.github.io) | [GitHub](https://github.com/jsaki2) | [Email](mailto:jsaki2@users.noreply.github.com) |
| :-- | :-- | :-- |

## What I'm building

**[jsaki2.github.io](https://jsaki2.github.io)** — a budget calculator for phones. Weights, KV cache,
decode speed and time-to-first-token for a given model, context and memory bandwidth: the same
arithmetic I run before committing to a model size.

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
