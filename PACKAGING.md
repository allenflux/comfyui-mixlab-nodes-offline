# Packaging & Hardening Summary — `comfyui-mixlab-nodes-offline`

| Field | Value |
| --- | --- |
| Package Name | `comfyui-mixlab-nodes-offline` |
| Version | `0.46.2` |
| PublisherId | `thirdparty` |
| Upstream Source | `https://github.com/shadowcz007/comfyui-mixlab-nodes` (`unknown`) |
| Python Files Modified | `23` / `87` |
| OOM Preflight Call Sites Guarded | `36` |
| HuggingFace Calls Hardened (`local_files_only=True`) | `22` |
| Runtime `pip` Calls Neutralized | `5` |
| `torch.cuda.empty_cache()` Guarded | `2` |
| Top-Level `PromptServer.instance` Guarded | `0` |
| Remote Web Assets Localized | `web/javascript/ui_mixlab.js, webApp/custom.html, webApp/her.html, webApp/index.html, webApp/p5_export/p5-widget/p5-widget.html` |
| Built-in Offline Fallbacks | `none required` |
| Non-Runtime Bloat / Cache Files Stripped | `1` |
| Syntax Check (`compile` all `.py`) | **PASS** (`0` compiled, `0` pre-existing upstream non-Py3 skipped) |
| Public Safety Scan | **PASS** (0 internal paths/domains/tokens) |
| Live ComfyUI Acceptance | Deferred to batch real-GPU-host verification |

## Vendored frontend assets

Mixlab now loads p5.js 1.10.0, Draco 1.5.6, Basis Universal 2021-04-15-ba1c3e4,
and the Three.js r149 Lottie loader from local frontend files. The asset licenses
sit beside their runtime files. The p5.js package provides the complete
corresponding [v1.10.0 source](/third_party/p5.js/p5-source-v1.10.0.tar.gz).
The only change to the Three.js Lottie loader is to resolve its two ES imports
locally. Each row records the SHA-256 of the original downloaded artifact.

| Original file | SHA-256 |
| --- | --- |
| `LottieLoader.js` | `580d880e622dece0aab5b18eb703e1de3ec0aafffe0e84470ff3d418bc32c657` |
| `basis/LICENSE` | `c71d239df91726fc519c6eb72d318ec65820627232b2f796219e87dcf35d0ab4` |
| `basis/basis_transcoder.js` | `48a0ef319a28bf0224ee88ded34f74eaf97c175bba9eb18b47fb9720510ad6c4` |
| `basis/basis_transcoder.wasm` | `79ae97d781e10a566659c689b7bb1de91726453f55f9f5e3bcc07a4e3904070f` |
| `draco/LICENSE` | `d3709b0fb4b8a94bbb1d02b8a2e484f258b0d9c5c5a01f940391f3fe662cd1a4` |
| `draco/draco_decoder.js` | `30e4d486fa020737af10e3c56197693e5b904bdc05b8bfa5d7b06751dec6da04` |
| `draco/draco_decoder.wasm` | `c55a594e8ffd18426d36b27fea9618af3df5e173640a3e56d46f09d76f0574f2` |
| `draco/draco_wasm_wrapper.js` | `e8049906ef3f8f75d3456c22a3f31bfdfe5b5b5bd09ccdec613b9e9a49d554d8` |
| `lottie-LICENSE.md` | `9d8d4d8b4bb99572ee8b51025a30b8493d949798cac465c6c15b1b29420bcb06` |
| `lottie_canvas.module.js` | `ffb3eeb4abf8b26fc7f173489e60bb3a8edb2de6b3934a2aeee92250ce9b93da` |
| `p5-LICENSE.txt` | `eb2f25f8f165d5f20682c1ce7e99ce69144ecfd80fbed8c17dfd327ecd8b6cb6` |
| `p5-source-v1.10.0.tar.gz` | `5d98391f1420e1c7e138e7f822500cd6fce104cc7c5db5da2208f1b0889ba1b6` |
| `p5.js` | `786b3d3b9cab85396f389d572b20496365550bc2e6f483918d75cd61260ab0f8` |
| `three-LICENSE.txt` | `852e0e8699169bf9f6fdc6bda3e682d078dcbc738b5d33e74df594721bff271d` |
| `three-r149.module.js` | `450d60513f2a2148c9648d89418c5507908455458b191747be2492262791693c` |

## 本轮复核（2026-12-12）

- Hugging Face 本地模型缺失时提示配置路径、文件、缓存与修复步骤，保留原异常类型。
- 内置 p5.js、Draco、Basis/KTX2 解码器与 Lottie 资源，随附对应许可证。
- ZIP 候选版本为 `0.46.2`。此候选包尚缺目标镜像生成的节点清单。完整工作流、GPU 和 OOM 验收等待实测。
