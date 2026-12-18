<div align="center">
  <img src="./assets/header.svg" width="100%" alt="jsaki2 — Android systems and on-device AI, working from the bottom up" />
</div>

<p align="center">
  <img src="https://img.shields.io/badge/Focus-Android_OS_%26_On--Device_AI-b23b1e?style=flat-square&labelColor=1d1c1a" alt="Focus: Android OS and On-Device AI" />
  <img src="https://img.shields.io/badge/Path-AP_%2F_EC_%2F_BIOS_%E2%86%92_LiteRT-4d4f55?style=flat-square&labelColor=1d1c1a" alt="Path: AP / EC / BIOS to LiteRT" />
  <a href="mailto:ahuwxyj@gmail.com">
    <img src="https://img.shields.io/badge/Email-ahuwxyj%40gmail.com-5c5f66?style=flat-square&labelColor=1d1c1a" alt="Email: ahuwxyj@gmail.com" />
  </a>
</p>

I want edge devices that can actually interact with people — not a cloud round-trip pretending to
be one. That needs four things to line up: an operating system you understand, a small model that
fits, hardware that feels right, and a cloud side that keeps the fleet honest. So I'm working the
loop from the bottom up — operating system first, models second.

<div align="center">
  <img src="./assets/loop-v7.svg" width="100%" alt="A loop: device and OS → on-device model → embodied hardware → cloud platform" />
</div>

| Handoff | How each layer constrains the next |
| :--- | :--- |
| **Device &amp; OS → Runtime** | Boot chain, PMIC, Thermal HAL, and CMA / memory limits decide how much sustained power and RAM the runtime gets. |
| **On-device model → Hardware** | Quantized weights and KV-cache footprint decide whether inference stays on NPU/GPU or thrashes RAM and heats up the chassis. |
| **Embodied hardware → Platform** | Sensors, screen, and enclosure thermal envelope set the latency bar and what telemetry matters. |
| **Cloud management → Device** | Field telemetry and evals gate which quantized build can safely roll back down to devices. |

## Where I'm starting: the OS layer

I'm filling in the layers underneath an Android device — Android OS on the AP, bootloader
(Qualcomm XBL/ABL), EC / BIOS where the device has them, kernel and drivers, power and thermal
behaviour — so the inference path stops being a black box.

<div align="center">
  <img src="./assets/stack-layers.svg" width="100%" alt="Bottom-up stack from silicon and power, boot and firmware, Android OS and HAL, inference runtime, to model and UI" />
</div>

## On-device constraints

<div align="center">
  <img src="./assets/constraints.svg" width="100%" alt="On-device constraints: resident memory ceiling and prefill versus decode bottlenecks" />
</div>

## What I'm building vs. where it's headed

<table width="100%">
  <tr>
    <th align="left" width="50%">Now · OS &amp; on-device inference</th>
    <th align="left" width="50%">Direction · hardware &amp; fleet</th>
  </tr>
  <tr>
    <td width="50%" valign="top">
      <ul>
        <li><b>Android boot &amp; power path</b> — tracing ABL/XBL handoff, EC / BIOS behaviour, Thermal HAL zones, and kernel drivers.</li>
        <li><b>Measured runtimes</b> — running LiteRT, llama.cpp, and ONNX Runtime delegates on device instead of picking by reputation.</li>
        <li><b>Weight &amp; RAM budgets</b> — int4/int8 quantization, KV-cache footprint, and local RAG sharing the phone's RAM ceiling.</li>
      </ul>
    </td>
    <td width="50%" valign="top">
      <ul>
        <li><b>Offline-first interaction device</b> — carries its own small model for voice and screen, with the network as an optimisation rather than a requirement.</li>
        <li><b>Fleet cloud platform</b> — staged rollout, telemetry, evaluation, and rollback across devices.</li>
        <li><b>Embodied hardware</b> — purpose-built hardware for that interaction, and eventually something closer to embodied intelligence.</li>
      </ul>
    </td>
  </tr>
</table>

## Rough order

Not a schedule — the order I'd have to do it in, so each step produces something I can show
rather than a topic I've read about.

<div align="center">
  <img src="./assets/roadmap.svg" width="100%" alt="Rough order: OS layer now, on-device model in about 3 months, interaction in 6, platform in 12" />
</div>

These constrain each other: model size decides the hardware, the hardware sets the thermal
envelope, and the thermal envelope limits what the cloud can push down.

## Current tracks

<table width="100%">
  <tr>
    <td width="50%" valign="top">
      <b>Android / AP / EC / BIOS</b> &nbsp;<code>reading</code><br/>
      Boot path, what the EC does before the AP wakes, and where power and thermal decisions get made.
    </td>
    <td width="50%" valign="top">
      <b>On-device inference</b> &nbsp;<code>building</code><br/>
      LiteRT, llama.cpp, ONNX Runtime — picking NPU / GPU / CPU delegates by measurement instead of reputation.
    </td>
  </tr>
  <tr>
    <td width="50%" valign="top">
      <b>Quantization</b> &nbsp;<code>learning</code><br/>
      int4 / int8 weight-only, group size, and what the accuracy cost looks like outside a benchmark table.
    </td>
    <td width="50%" valign="top">
      <b>Edge retrieval</b> &nbsp;<code>experimenting</code><br/>
      RAG over local notes, and how much of the memory budget it can share with the model.
    </td>
  </tr>
</table>

## Engineering notes

1. **Offline first.** The network is an optimisation, not a dependency. Anything that has to work on a plane has to work in the code.
2. **Measure on the device.** Thermal throttling, memory pressure, and delegate fallbacks only show up on real hardware under repeated runs.
3. **Latency is the feature.** Time to first token decides whether people keep using it. Throughput is what you tune afterwards.
4. **Small models, good retrieval.** Local indexing over personal notes keeps context short enough for a 3B model to stay inside the phone's RAM budget.
5. **Privacy is architecture.** Data that never leaves the device cannot leak from a server that never had it.

## Reading

- [llama.cpp / ggml](https://github.com/ggml-org/llama.cpp) — quantization formats, mmap weight layout, and mobile CPU/GPU kernels
- [ExecuTorch](https://pytorch.org/executorch/stable/) — delegate lowering, memory planning, and Qualcomm / XNNPACK backends
- [Android Thermal HAL](https://source.android.com/docs/core/power/thermal-mitigation) — skin-temperature zones, throttling callbacks, and sustained workloads
- [Perfetto](https://perfetto.dev/docs/) — system tracing across CPU frequency, GPU/NPU handoffs, and memory pressure
- [LiteRT](https://ai.google.dev/edge/litert) — on-device runtime and hardware delegate integration on Android

---

If you're further along on any of this, or you've hit the same wall, [email me](mailto:ahuwxyj@gmail.com).
