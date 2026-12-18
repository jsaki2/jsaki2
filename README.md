# jsaki2

I want edge devices that can actually interact with people — not a cloud round-trip pretending to
be one. That needs four things to line up: an operating system you understand, a small model that
fits, hardware that feels right, and a cloud side that keeps the fleet honest. So I'm working the
loop from the bottom up — operating system first, models second.

<div align="center">
  <img src="./assets/loop.svg?v=2" width="100%" alt="A loop: device and OS → on-device model → embodied hardware → cloud platform" />
</div>

## Where I'm starting: the OS layer

A model is only as good as what it runs on. I'm filling in the layers underneath an Android device —
AP, EC, BIOS and the boot path, kernel and drivers, power and thermal behaviour — so the inference
path stops being a black box and starts being something I can reason about at 3 a.m.

## The four parts

- **Device &amp; OS** — Android OS, AP, EC, BIOS; kernel, drivers, boot, power. The substrate
  everything else is measured against.
- **On-device model** — small models that fit: quantization, KV-cache budget, NPU / GPU delegates,
  token streaming into the UI.
- **Embodied hardware** — sensors, voice, motion, the physical gestures of a conversation. The part a
  person actually touches.
- **Cloud management** — fleet, telemetry, evaluation, and rolling models back down to devices. The
  loop closes here, and the next iteration starts.

## What I want to build

- An interaction device that carries its own small model — voice and screen, offline by default,
  the network as an optimisation rather than a requirement.
- A cloud platform that manages a fleet of them: staged rollout, telemetry, evaluation, rollback.
- Hardware for that interaction, and eventually something closer to embodied intelligence — a device
  that reads a room instead of a prompt.

These constrain each other. A model that is 1 GB too large decides the hardware; the hardware decides
the thermal envelope; the thermal envelope decides what the cloud may send. That coupling is the
interesting part, and it's why I'd rather learn the whole loop than one link of it.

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

## Why it's worth the time

Models get better every few months, and they make the building itself faster — the loop shrinks as the
tools improve. I'd rather be the person who understands the whole path than the one who only knows
where to call the API.

*This is still a rough sketch of a plan. It will change; that's the point of writing it down.*
