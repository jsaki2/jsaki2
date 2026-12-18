<div align="center">
  <img src="./assets/banner-v5.svg" width="100%" alt="jsaki2 — Local sensing, swappable small models, and personal agents for outdoor, home, and work, offline and controllable" />
</div>

> Building toward practical edge devices and personal agents — grounded in Android OS, power, and thermal limits, verified on real hardware.

## Scenarios

<table width="100%">
  <tr>
    <td width="33%" valign="top">
      <b>Outdoor</b><br/>
      Hands-free capture, wearable sensing, and assisted mobility under real battery &amp; heat limits.
    </td>
    <td width="33%" valign="top">
      <b>Home &amp; XR</b><br/>
      Calm, offline-first ambient help and spatial spaces with user-owned local memory.
    </td>
    <td width="34%" valign="top">
      <b>Work</b><br/>
      Personal agents that clarify fuzzy requirements and coordinate via <b>MCP / A2A</b> before escalating real decisions to humans.
    </td>
  </tr>
</table>

## System loop

<div align="center">
  <img src="./assets/loop-v12.svg" width="100%" alt="Two coupled loops bridged by the edge device: a fast offline human-device interaction loop on the left and a slow versioned evaluation and rollback loop on the right" />
</div>

## Stack

| Layer | 2026 focus |
| :--- | :--- |
| **OS &amp; hardware** | Android / Linux scheduling, memory bandwidth contention, Thermal HAL, Perfetto, boot &amp; power; **AOSP CHRE** / **Zephyr MCU** only when standby power or real-time timing requires it. |
| **On-device AI** | **Android AICore**, **LiteRT / LiteRT-LM**, **ExecuTorch** (PyTorch Core), `llama.cpp`; swappable small multimodal models (Qwen, Gemma) judged by P95 latency, energy, and sustained heat. |
| **Personal agents** | **Android AppFunctions**, **MCP** (local tools &amp; user-owned private memory), and **A2A v1.0** (Linux Foundation AAIF — opaque agent-to-agent delegation with human-in-the-loop pause). |
| **Eval &amp; rollback** | Minimal opt-in metrics, failure replay, single-device canary updates, and automatic revert rules when real UX regresses. |

## Roadmap

<div align="center">
  <img src="./assets/roadmap-v3.svg" width="100%" alt="Outcome-gated milestone roadmap: 00 Need, 01 Baseline, 02 Tune, then 03 Interact and 04 Update in parallel" />
</div>

Outcome-gated instead of calendar guesses: prove one narrow task beats a simple non-AI baseline (`00`), lock an offline phone benchmark (`01`), tune from measured bottlenecks (`02`), then run UX (`03`) and safe rollback (`04`) in parallel. Stronger LLMs speed up code, glue, and evals — physical heat, noise, and daily retention stay measured on hardware.

## Reading

- [Android AICore &amp; LiteRT](https://ai.google.dev/edge/litert) — system-managed on-device AI and GPU/NPU runtimes on Android
- [ExecuTorch](https://pytorch.org/executorch/stable/) — PyTorch Core edge runtime, delegate lowering, and memory planning
- [Android Thermal HAL](https://source.android.com/docs/core/power/thermal-mitigation) &amp; [CHRE](https://source.android.com/docs/core/interaction/contexthub) — thermal mitigation and always-on low-power sensor coprocessor
- [Perfetto](https://perfetto.dev/docs/) — system tracing across CPU/GPU/NPU handoffs, memory bandwidth, and jank
- [llama.cpp / ggml](https://github.com/ggml-org/llama.cpp) — quantization formats, mmap weight layout, and mobile kernels
- [MCP](https://modelcontextprotocol.io/) &amp; [A2A v1.0](https://github.com/a2aproject/A2A) — AAIF protocols for local tool/memory binding and opaque agent-to-agent delegation

---

If you're exploring any of this, or want to compare notes, [email me](mailto:ahuwxyj@gmail.com).
