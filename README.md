# jsaki2

I want edge devices that can actually interact with people — not a cloud round-trip pretending to
be one. That needs four things to line up: an operating system you understand, a small model that
fits, hardware that feels right, and a cloud side that keeps the fleet honest. So I'm working the
loop from the bottom up — operating system first, models second.

<div align="center">
  <img src="./assets/loop-v4.svg" width="100%" alt="A loop: device and OS → on-device model → embodied hardware → cloud platform" />
</div>

## Where I'm starting: the OS layer

A model is only as good as what it runs on. I'm filling in the layers underneath an Android device —
Android OS on the AP, bootloader (XBL/ABL), EC / BIOS where the device has them, kernel and drivers,
power and thermal behaviour — so the inference path stops being a black box.

## The four parts

- **Device &amp; OS** — Android OS on the AP, bootloader (XBL/ABL), EC / BIOS where present, kernel,
  drivers, power. The substrate everything else is measured against.
- **On-device model** — small models that fit: quantization, KV-cache budget, NPU / GPU delegates,
  token streaming into the UI.
- **Embodied hardware** — sensors, voice, motion, the physical gestures of a conversation. The part a
  person actually touches.
- **Cloud management** — fleet, telemetry, evaluation, and rolling models back down to devices. The
  loop closes here, and the next iteration starts.

## What I want to build

I'm starting with the OS and on-device inference layers; the hardware and cloud pieces below are
direction rather than current deliverables:

- An interaction device that carries its own small model — voice and screen, offline by default,
  the network as an optimisation rather than a requirement.
- A cloud platform that manages a fleet of them: staged rollout, telemetry, evaluation, rollback.
- Hardware for that interaction, and eventually something closer to embodied intelligence.

These constrain each other: model size decides the hardware, the hardware sets the thermal
envelope, and the thermal envelope limits what the cloud can push down. That coupling is why I'd
rather learn the whole loop than one link of it.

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
