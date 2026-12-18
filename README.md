### Android · on-device AI

I write Android apps, and spend most of my time one layer down — on the model runtime.
A lot of what's here is me working through that: reading source, running small benchmarks,
keeping notes until something is clear enough to hold on to.

**Areas I'm working through**

| Area | What it means in practice right now | Where I am |
| :-- | :-- | :-- |
| **Android platform** | Compose UI and process death, Coroutines/Flow, Binder & AIDL, HAL, power and thermal behaviour | using daily |
| **On-device inference** | LiteRT, llama.cpp, ONNX Runtime; picking NPU / GPU / CPU delegates by measurement | building, still reading the source |
| **Quantization** | int4 / int8 weight-only, group size, what it costs in accuracy, KV cache in fp16 | learning |
| **Edge retrieval** | RAG over local notes: chunking, index size, and how much fits beside the model | experimenting |
| **Streaming UX** | token-by-token rendering in Compose without jank, cancellation, backpressure | building |
| **Evaluation** | small harnesses for edge models — latency, memory, output quality on real prompts | learning |
| **Agent tooling** | LLM workflows for triage and review; keeping the evidence, not the vibes | using |

**Built while learning**

- [jsaki2.github.io](https://jsaki2.github.io) — a budget calculator for phones: weights, KV cache,
  decode speed and time-to-first-token for a given model, context and memory bandwidth.
- Notes and half-finished tools. They go public when they're useful to somebody else.

**Still reading**

llama.cpp's ggml backend · ExecuTorch delegate docs · Android thermal HAL · Perfetto beyond the basics

If you're further along on any of this, I'd like to hear what you'd do differently —
[email](mailto:jsaki2@users.noreply.github.com) or open an issue anywhere here.
