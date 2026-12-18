# Hi, I'm jsaki2 👋

Android engineer. I spend most of my time one layer below the app — on the model runtime —
getting quantized LLMs to run offline on a phone: streaming into Compose without dropping a
frame, and staying inside the memory and thermal budget the hardware actually has.
Kotlin/Compose above, LiteRT / llama.cpp / NNAPI below.

### What I'm working through

- **Android platform** — Compose and process death, Coroutines/Flow, Binder & AIDL, HAL, power
  and thermal behaviour. *(daily)*
- **On-device inference** — LiteRT, llama.cpp, ONNX Runtime; picking NPU / GPU / CPU delegates
  by measurement instead of reputation. *(building, still reading the source)*
- **Quantization** — int4 / int8 weight-only, group size, what the accuracy cost actually looks
  like, KV cache in fp16. *(learning)*
- **Edge retrieval** — RAG over local notes: chunking, index size, and how much of the memory
  budget it can share with the model. *(experimenting)*
- **Streaming UX** — token-by-token rendering in Compose without jank; cancellation and
  backpressure. *(building)*
- **Evaluation** — small harnesses for edge models: latency, memory, and output quality on the
  prompts I actually use. *(learning)*

### Reading

llama.cpp's ggml backend · ExecuTorch delegate docs · Android thermal HAL · Perfetto beyond the basics

**Built while learning:** [jsaki2.github.io](https://jsaki2.github.io) — a budget calculator for phones.
Weights, KV cache, decode speed and time-to-first-token for a given model, context and memory bandwidth.

**Repos:** mostly private while they're half-finished. They go public once they're useful to someone else.

**Elsewhere:** [GitHub](https://github.com/jsaki2) · [Email](mailto:jsaki2@users.noreply.github.com) · [Lab](https://jsaki2.github.io)

If you're further along on any of this, I'd like to hear what you'd do differently — email is fine.
