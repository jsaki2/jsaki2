<div align="center">
  <img src="./assets/header-v4.svg" width="100%" alt="jsaki2 — Exploring local sensing, small models, and personal agents across outdoor, home, and work, offline and controllable" />
</div>

I'm exploring how local sensing, small models, and personal agents can make everyday tasks easier —
reliably, offline, and under the user's control. Across **active outdoor gear**, **calm home / XR
spaces**, and **work** — where personal agents with user-owned local memory can clarify fuzzy
requirements and coordinate agent-to-agent before bringing real decisions back to humans — the real
bottleneck still lives close to the hardware. I work from **Android OS, power, and thermal
behaviour** up into swappable on-device models, using stronger LLMs as cross-layer leverage while
measuring everything on real devices.

<div align="center">
  <img src="./assets/loop-v10.svg" width="100%" alt="Two nested loops: a fast offline local interaction loop across outdoor, home, and personal work agent handoffs, inside a slow versioned evaluation and safe rollback loop" />
</div>

## Focus areas

<table width="100%">
  <tr>
    <td width="50%" valign="top">
      <b>01 · OS &amp; hardware constraints</b><br/>
      Android / Linux scheduling, memory bandwidth contention, Thermal HAL, power states, and Qualcomm boot chains — dug into whenever real workloads expose a bottleneck.
    </td>
    <td width="50%" valign="top">
      <b>02 · Swappable on-device models</b><br/>
      Treating small models (Qwen, Gemma, LiteRT, ExecuTorch, llama.cpp) as replaceable components benchmarked on real devices for accuracy, P95 latency, energy, and heat.
    </td>
  </tr>
  <tr>
    <td width="50%" valign="top">
      <b>03 · Outdoor, home &amp; work interaction</b><br/>
      Low-friction voice, sensor fusion, and cancel / retry UX for outdoor wearables and home / XR spaces, plus personal work agents with user-owned local memory that distill requirements and coordinate agent-to-agent (A2A) before escalating decisions to humans.
    </td>
    <td width="50%" valign="top">
      <b>04 · Versioned eval &amp; safe rollback</b><br/>
      Opt-in failure replays, per-version metrics, single-device canary updates, and automatic revert rules when user experience degrades.
    </td>
  </tr>
</table>

## System map

System layers are not a reading syllabus — I start from a measurable bottleneck on a device and trace downward into whichever layer owns it.

<div align="center">
  <img src="./assets/system-map.svg" width="100%" alt="System map separating the main Android AP execution path from optional low-power MCU or CHRE nodes and board-specific EC, BIOS, or Yocto Linux hardware" />
</div>

## Milestone roadmap

<div align="center">
  <img src="./assets/roadmap-v3.svg" width="100%" alt="Outcome-gated milestone roadmap: 00 Need, 01 Baseline, 02 Tune, then 03 Interact and 04 Update in parallel" />
</div>

Instead of guessing months, each step is gated by real evidence: start with **one concrete task** compared against a simple non-AI baseline (`00 Need`), build an offline reproducible baseline on a real phone (`01 Baseline`), tune OS scheduling and models only against observed bottlenecks (`02 Tune`), and then run real-world interaction UX (`03 Interact`) in parallel with versioned evaluation and rollback (`04 Update`). Moving toward dedicated low-power nodes or physical actuators comes later, only when a scene is proven, controllable, and clearly lighter for the person using it. Stronger LLMs speed up reading code, wiring adapters, and writing evals along the way — while thermal limits, ambient noise, and daily retention still have to be earned on real devices.

## Reading

- [llama.cpp / ggml](https://github.com/ggml-org/llama.cpp) — quantization formats, mmap weight layout, and mobile CPU/GPU kernels
- [ExecuTorch](https://pytorch.org/executorch/stable/) — delegate lowering, memory planning, and Qualcomm / XNNPACK backends
- [Android Thermal HAL](https://source.android.com/docs/core/power/thermal-mitigation) — skin-temperature zones, throttling callbacks, and sustained workloads
- [AOSP Context Hub (CHRE)](https://source.android.com/docs/core/interaction/contexthub) — always-on low-power sensor coprocessor architecture alongside the AP
- [Perfetto](https://perfetto.dev/docs/) — system tracing across CPU frequency, GPU/NPU handoffs, and memory pressure
- [LiteRT](https://ai.google.dev/edge/litert) — on-device runtime and hardware delegate integration on Android
- [Agent2Agent (A2A) Protocol](https://github.com/a2aproject/A2A) — open protocol for opaque agent-to-agent task delegation and human-in-the-loop pauses

---

If you're exploring any of this, or want to compare notes, [email me](mailto:ahuwxyj@gmail.com).
