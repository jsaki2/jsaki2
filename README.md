### Android · on-device AI

I work on Android apps and the model runtime underneath them — mostly getting quantized
LLMs to run offline on a phone, stream into Compose without dropping frames, and stay
inside the memory and thermal budget. Kotlin/Compose above, LiteRT / llama.cpp / NNAPI below.

There's a small lab at [jsaki2.github.io](https://jsaki2.github.io) where the sliders recompute
weights, KV cache, decode speed and time-to-first-token for a given model, context and
bandwidth — the same arithmetic I use when deciding what actually ships.

Most repos here are private while they're half-finished. Notes and small tools go public
once they're tidy enough to be useful to someone else.

Android internals (Binder, HAL, power/thermal), quantization, token streaming, and log-driven
debugging are the things I'll happily spend an evening on.
