# jsaki2

I want edge devices that can actually interact with people — not a cloud round-trip pretending to
be one. That needs four things to line up: an operating system you understand, a small model that
fits, hardware that feels right, and a cloud side that keeps the fleet honest. So I'm working the loop from the bottom up — operating system first, models second.

The arithmetic behind this lives at [jsaki2.github.io](https://jsaki2.github.io): weights, KV cache, decode speed and time to first token for a phone.

<div align="center">
  <img src="./assets/loop-v5.svg" width="100%" alt="A loop: device and OS → on-device model → embodied hardware → cloud platform" />
</div>

## Where I'm starting: the OS layer

A model is only as good as what it runs on. I'm filling in the layers underneath an Android device —
Android OS on the AP, bootloader (XBL/ABL), EC / BIOS where the device has them, kernel and drivers,
power and thermal behaviour — so the inference path stops being a black box.

## The four parts

- **Device &amp; OS** — Android OS on the AP, bootloader (XBL/ABL), EC / BIOS where present, kernel,
  drivers, power.
- **On-device model** — small models that fit: quantization, KV-cache budget, NPU / GPU delegates,
  token streaming into the UI.
- **Embodied hardware** — sensors, voice, motion, the physical gestures of a conversation.
- **Cloud management** — fleet, telemetry, evaluation, and rolling models back down to devices.

## What I want to build

I'm starting with the OS and on-device inference layers; the hardware and cloud pieces below are
direction rather than current deliverables:

- An interaction device that carries its own small model — voice and screen, offline by default,
  the network as an optimisation rather than a requirement.
- A cloud platform that manages a fleet of them: staged rollout, telemetry, evaluation, rollback.
- Hardware for that interaction, and eventually something closer to embodied intelligence.

These constrain each other: model size decides the hardware, the hardware sets the thermal
envelope, and the thermal envelope limits what the cloud can push down.

## Reference budget (12 GB phone)

| Model | Context | Resident | Decode | First token |
| :--- | :--- | ---: | ---: | ---: |
| 0.5B int4 | 2 048 | 0.71 GB | 39.4 tok/s | 0.18 s |
| 3B int4 | 4 096 | 2.59 GB | 10.8 tok/s | 1.61 s |
| 3B int8 | 4 096 | 4.32 GB | 6.5 tok/s | 1.61 s |
| 7B int4 | 4 096 | 4.66 GB | 6.0 tok/s | 3.69 s |
| 7B int4 | 8 192 | 4.89 GB | 5.7 tok/s | 7.33 s |

Assumes LPDDR5X (51 GB/s) at 55 % efficiency, 45 TOPS NPU at 35 % utilisation + 45 ms setup, 1.15× int4/int8 weight overhead, fp16 KV cache (Qwen2.5-0.5B / Llama-3.2-3B / Qwen2.5-7B), and 45 % of RAM budgeted for the model.

## What I'm learning right now

- **Android / AP / EC / BIOS** — the boot path, what the EC does before the AP is awake, where power
  and thermal decisions actually get made *(reading)*
- **On-device inference** — LiteRT, llama.cpp, ONNX Runtime; picking NPU / GPU / CPU delegates by
  measurement instead of reputation *(building)*
- **Quantization** — int4 / int8 weight-only, group size, and what the accuracy cost looks like
  outside a benchmark table *(learning)*
- **Edge retrieval** — RAG over local notes, and how much of the memory budget it can share with the
  model *(experimenting)*

## Reading

llama.cpp's ggml backend · ExecuTorch delegate docs · Android thermal HAL · Perfetto beyond the basics
