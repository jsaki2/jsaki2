<!--
  jsaki2 · GitHub profile README
  Theme: Android × on-device AI
  Live site: https://jsaki2.github.io
  Personalise: grep "@@CONFIG@@"
-->

<div align="center">
  <a href="https://jsaki2.github.io">
    <img src="./assets/hero.svg" width="100%" alt="jsaki2 — Android · on-device AI · edge inference" />
  </a>
</div>

<p align="center">
  <img alt="Android" src="https://img.shields.io/badge/Android-3DDC84?style=flat-square&logo=android&logoColor=06131f" />
  <img alt="Kotlin" src="https://img.shields.io/badge/Kotlin-7C5CFF?style=flat-square&logo=kotlin&logoColor=ffffff" />
  <img alt="Jetpack Compose" src="https://img.shields.io/badge/Compose-4285F4?style=flat-square&logo=jetpackcompose&logoColor=ffffff" />
  <img alt="LiteRT" src="https://img.shields.io/badge/LiteRT-0b1222?style=flat-square&logo=tensorflow&logoColor=5EE7FF" />
  <img alt="C++" src="https://img.shields.io/badge/C%2B%2B-00599C?style=flat-square&logo=cplusplus&logoColor=ffffff" />
  <img alt="Python" src="https://img.shields.io/badge/Python-3776AB?style=flat-square&logo=python&logoColor=ffffff" />
</p>

<p align="center">
  <sub>Offline-first Android, with the inference stack underneath it.</sub>
</p>

## Lab · on-device inference budget

What fits a 12 GB phone, and how fast it actually decodes. Roofline estimate — weights are
exact, decode assumes a memory-bandwidth-bound kernel at 55 % efficiency (LPDDR5X, 51 GB/s),
KV cache in fp16 with 28 layers × 8 KV heads × 128 head-dim, 3 GB reserved for the OS.

<div align="center">
  <img src="./assets/roofline.svg" width="100%" alt="Decode throughput by model and precision at 51 GB/s" />
</div>

| Model | Precision | Context | Resident | Decode | First token |
| :-- | :-- | --: | --: | --: | --: |
| 0.5B | `int4` | 2 048 | 0.88 GB | **31.7 tok/s** | 0.18 s |
| 3B | `int4` | 4 096 | 2.37 GB | **11.8 tok/s** | 1.61 s |
| 3B | `int8` | 4 096 | 3.87 GB | 7.2 tok/s | 1.61 s |
| 7B | `int4` | 4 096 | 4.37 GB | 6.4 tok/s | 3.69 s |
| 7B | `int4` | 8 192 | 4.84 GB | 5.8 tok/s | 7.33 s |

The two numbers that decide the product: **decode ≈ bandwidth × efficiency ÷ resident bytes**,
and **first token ≈ context ÷ prefill rate**. 7B at 4K is ~3× slower to answer than 3B at 4K,
most of it before the first token — that gap is where the UX lives.

<sub>These numbers come from the same model that runs live at <a href="https://jsaki2.github.io/#lab">jsaki2.github.io</a>, where you can change parameters, context, precision, bandwidth and device memory and watch it recompute.</sub>

---

## Focus

**Android platform** — `Kotlin` · `Jetpack Compose` · `AOSP`<br/>
Compose surfaces held to a frame budget. Coroutines/Flow architectures that survive
process death. Comfortable below the app layer: Binder, HAL, power and thermal behaviour.

**On-device inference** — `LiteRT` · `ONNX Runtime` · `llama.cpp`<br/>
int4/int8 quantization and KV-cache sizing, warm starts instead of cold ones, NPU/GPU
delegates chosen by measurement. Token streaming into UI with cancellation and backpressure.

**Measurement & tooling** — `Perfetto` · `eval harnesses` · `agent workflows`<br/>
Latency and memory budgets tracked per build, eval harnesses so a release is a number and
not an opinion, and small sharp tools that shorten the loop.


## Details

<details>
<summary><b>Stack</b></summary>

<br/>

| Layer | What I reach for |
| :-- | :-- |
| **Android** | Kotlin · Jetpack Compose · Coroutines/Flow · Room · WorkManager · Gradle/AGP · Perfetto |
| **Below the app** | AOSP internals · Binder/AIDL · HAL · kernel and driver reading · power and thermal behaviour |
| **On-device AI** | LiteRT (TFLite) · ONNX Runtime Mobile · llama.cpp · MediaPipe · ExecuTorch |
| **Model work** | int4/int8 quantization · LoRA fine-tuning · KV-cache budgeting · speculative decoding · token streaming |
| **Runtimes &amp; HW** | NPU (Hexagon / NNAPI / vendor delegates) · GPU delegates · CPU NEON paths · memory and thermal profiling |
| **Tooling** | Python · C/C++ · TypeScript · Docker · Git worktrees · LLM-agent workflows and MCP |

</details>

<details>
<summary><b>Principles</b></summary>

<br/>

```
01  offline by default        the network is an optimisation, never a dependency
02  measure on the device     desktop benchmarks lie about phones
03  latency is a feature      time to first token beats total throughput
04  small models, sharp tools a well-fed 3B beats a starved 70B
05  privacy is architecture   data that never leaves the device cannot leak
```

</details>


<!-- uncomment once public repos exist: stats cards light up
<div align="center">
  <img height="150" src="https://github-readme-stats.vercel.app/api?username=jsaki2&show_icons=true&hide_border=true&theme=tokyonight&count_private=true" alt="stats" />
  <img height="150" src="https://github-readme-stats.vercel.app/api/top-langs/?username=jsaki2&layout=compact&hide_border=true&theme=tokyonight" alt="top languages" />
</div>
-->

<div align="center">
  <a href="https://jsaki2.github.io"><img src="https://img.shields.io/badge/Live_profile-jsaki2.github.io-0b1222?style=flat-square&logo=githubpages&logoColor=4ade80" alt="live profile" /></a>
  <a href="https://github.com/jsaki2?tab=repositories"><img src="https://img.shields.io/badge/Repositories-0b1222?style=flat-square&logo=github&logoColor=5EE7FF" alt="repositories" /></a>
  <a href="mailto:jsaki2@users.noreply.github.com"><img src="https://img.shields.io/badge/Email-0b1222?style=flat-square&logo=maildotru&logoColor=8B7CFF" alt="email" /></a>
</div>
