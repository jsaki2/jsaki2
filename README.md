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

1. **Android OS &amp; hardware foundations** — Deepening Android / Linux scheduling, memory bandwidth contention, Thermal HAL, power states, boot chains (`XBL / ABL`), and Perfetto tracing.
2. **On-device small models &amp; runtimes** — Building reproducible benchmarks and swappable model pipelines across **Android AICore**, **LiteRT / LiteRT-LM**, **ExecuTorch**, and `llama.cpp` under real RAM, latency, and thermal budgets.
3. **Local sensing &amp; personal agents** — Extending from phones to always-on **AOSP CHRE** / **Zephyr MCU** sensing and local-memory personal agents (**Android AppFunctions**, **MCP**, **A2A v1.0**) for outdoor, home/XR, and work workflows.
4. **Versioned eval, safe rollback &amp; embodied hardware** — Closing the loop with per-version device metrics, failure replay, and rollback-safe updates, then moving toward dedicated interactive hardware and safe physical actuators.

*Stronger LLMs accelerate reading code, wiring integrations, and writing evals across these layers — while power, heat, latency, and real usefulness stay verified on hardware.*

## Reading

- [Android AICore &amp; LiteRT](https://ai.google.dev/edge/litert) — system-managed on-device AI and GPU/NPU runtimes on Android
- [ExecuTorch](https://pytorch.org/executorch/stable/) — PyTorch Core edge runtime, delegate lowering, and memory planning
- [Android Thermal HAL](https://source.android.com/docs/core/power/thermal-mitigation) &amp; [CHRE](https://source.android.com/docs/core/interaction/contexthub) — thermal mitigation and always-on low-power sensor coprocessor
- [Perfetto](https://perfetto.dev/docs/) — system tracing across CPU/GPU/NPU handoffs, memory bandwidth, and jank
- [llama.cpp / ggml](https://github.com/ggml-org/llama.cpp) — quantization formats, mmap weight layout, and mobile kernels
- [MCP](https://modelcontextprotocol.io/) &amp; [A2A v1.0](https://github.com/a2aproject/A2A) — AAIF protocols for local tool/memory binding and opaque agent-to-agent delegation

---

If you're exploring any of this, or want to compare notes, [email me](mailto:ahuwxyj@gmail.com).
