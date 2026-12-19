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
      Personal agents that clarify requirements and coordinate via <b>MCP / A2A</b> before escalating decisions.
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
| **OS &amp; HW** | Android / Linux scheduling, memory bandwidth contention, Thermal HAL, Perfetto, boot &amp; power; **AOSP CHRE** / **Zephyr MCU** only when standby power or real-time timing requires it. |
| **On-device AI** | **Android AICore**, **LiteRT / LiteRT-LM**, **ExecuTorch** (PyTorch Core), `llama.cpp`; swappable small multimodal models (Qwen, Gemma) judged by P95 latency, energy, and sustained heat. |
| **Agents** | **Android AppFunctions**, **MCP** (local tools &amp; user-owned private memory), and **A2A v1.0** (Linux Foundation AAIF — opaque agent-to-agent delegation with human-in-the-loop pause). |
| **Eval &amp; OTA** | Minimal opt-in metrics, failure replay, single-device canary updates, and automatic revert rules when real UX regresses. |

## Roadmap

1. **OS &amp; hardware foundations** — Understand scheduling, thermal throttling, power states, and boot behaviour well enough to debug real edge bottlenecks.
2. **On-device model pipelines** — Keep small models swappable and benchmarked offline on real phones for latency, energy, and sustained heat.
3. **Sensing &amp; personal agents** — Extend to always-on low-power sensing and private-memory agents across outdoor, home/XR, and work workflows.
4. **Eval, rollback &amp; embodied hardware** — Close the loop with versioned metrics and safe rollbacks before moving toward dedicated interactive hardware.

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
