<div align="center">
  <img src="./assets/header-v2.svg" width="100%" alt="jsaki2 — Exploring a closed loop from Android OS and small models to interactive hardware and cloud fleet management" />
</div>

I'm filling in **Android OS, AP, EC, and BIOS** fundamentals first, then learning **on-device small models** and adapting them onto edge devices that interact directly with people — while exploring a **cloud management platform**, **interactive hardware design**, and **embodied intelligence** so these pieces close into a single loop.

<div align="center">
  <img src="./assets/loop-v8.svg" width="100%" alt="A closed loop of four parts: Device and OS, On-device model, Hardware and embodied AI, Cloud management" />
</div>

## Focus areas &amp; what I want to do next

<table width="100%">
  <tr>
    <td width="50%" valign="top">
      <b>01 · Android OS / AP / EC / BIOS</b> &nbsp;<code>now · reading</code><br/>
      Filling in OS-level fundamentals: boot path (Qualcomm XBL/ABL), what the EC / BIOS handles, kernel &amp; drivers, power and thermal behaviour.
    </td>
    <td width="50%" valign="top">
      <b>02 · On-device small models</b> &nbsp;<code>next · building</code><br/>
      Learning quantization and runtimes (LiteRT, llama.cpp, ONNX Runtime) to adapt small models onto edge devices that interact with people directly.
    </td>
  </tr>
  <tr>
    <td width="50%" valign="top">
      <b>03 · Interactive hardware &amp; embodied AI</b> &nbsp;<code>direction</code><br/>
      Studying hardware design for human interaction (voice, sensors, motion) and moving toward embodied intelligence.
    </td>
    <td width="50%" valign="top">
      <b>04 · Cloud management platform</b> &nbsp;<code>direction</code><br/>
      Exploring the cloud side for fleet management, telemetry, evaluation, and model updates — closing the loop with devices in the field.
    </td>
  </tr>
</table>

## Starting from the bottom: the OS layer

An edge model is constrained by the device beneath it, so I'm working upward from boot, power, and kernel layers before scaling up to runtimes and interaction.

<div align="center">
  <img src="./assets/stack-v2.svg" width="100%" alt="Starting from the bottom: Silicon and power, Boot and firmware, Android OS and HAL, Inference runtime, to Model and interaction" />
</div>

## Rough order &amp; why now

<div align="center">
  <img src="./assets/roadmap-v2.svg" width="100%" alt="Rough order: OS layer now, On-device model in 3 months, Interaction in 6 months, Cloud platform in 12 months" />
</div>

At the same time, stronger LLMs and AI-assisted development are dramatically speeding up how fast one person can learn and iterate across layers. This is still a rough, early idea that will keep changing, built on the conviction that advancing models and edge hardware will meaningfully reshape how people work and live.

## Reading

- [llama.cpp / ggml](https://github.com/ggml-org/llama.cpp) — quantization formats, mmap weight layout, and mobile CPU/GPU kernels
- [ExecuTorch](https://pytorch.org/executorch/stable/) — delegate lowering, memory planning, and Qualcomm / XNNPACK backends
- [Android Thermal HAL](https://source.android.com/docs/core/power/thermal-mitigation) — skin-temperature zones, throttling callbacks, and sustained workloads
- [Perfetto](https://perfetto.dev/docs/) — system tracing across CPU frequency, GPU/NPU handoffs, and memory pressure
- [LiteRT](https://ai.google.dev/edge/litert) — on-device runtime and hardware delegate integration on Android

---

If you're exploring any of this, or want to compare notes, [email me](mailto:ahuwxyj@gmail.com).
