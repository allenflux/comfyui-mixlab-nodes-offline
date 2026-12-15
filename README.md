# Mixlab Nodes

简体中文 · [English](README.en.md)

## 简介

把交互式遮罩编辑、图像合成、深度查看和音频分析放进 ComfyUI 工作流。

**主要功能**

- 支持直接在图像上编辑遮罩
- 合成时可调整前景位置、缩放比例和正片叠底模式
- 提供修改前后两帧的对照预览

<a name="catalog"></a>

[查看全部 96 个节点及接线图](docs-cn/nodes.md)

## 示例

<details>
<summary>绘制遮罩并对照合成效果</summary>

合成局部画面时，先在预览中画出要替换的区域，再叠加前景。将修改前后的画面并排显示，便于检查遮罩边缘和局部色差。

相关节点　[Edit Mask ♾️Mixlab](docs-cn/ports-06.md#node-54) · [Composite Images ♾️Mixlab](docs-cn/ports-05.md#node-46) · [Comparing Two Frames ♾️Mixlab](docs-cn/ports-07.md#node-63)

![绘制遮罩并对照合成效果](docs-cn/art/workflow.svg)

![Edit Mask ♾️Mixlab 接线图](docs-cn/art/node-054.svg)

</details>

<details>
<summary>批量镜像图像</summary>

将 `batch_size` 设为 `2`，对同一批次中的两张纯色图分别做镜像处理。

示例节点　[MirroredImage ♾️Mixlab](docs-cn/ports-03.md#node-29)

![批量镜像图像](docs-cn/art/node-029.svg)

</details>

<details>
<summary>随机组合场景提示词</summary>

![随机组合场景提示词](assets/randomPrompt.png)

</details>

## ComfyUI 工作流

[批量镜像图像 · API JSON](https://github.com/allenflux/comfyui-workflow-checks/blob/main/workflows/148-mirror-batch.json)

预览图尺寸应为 `96 × 64` 像素。

[手绘蒙版并用 BrushNet 局部重绘 · JSON](workflow/edit-mask-workflow.json)

<a name="install"></a>

## 安装

先安装 [ComfyUI](https://github.com/Comfy-Org/ComfyUI) 和 `comfy-cli`，将 CLI 指向提供此版本的 Registry。

```bash
comfy node install comfyui-mixlab-nodes-offline@0.47.0 --mode local --no-deps --exit-on-fail
```

`--no-deps` 会跳过依赖安装，运行时使用镜像和包中已有的依赖。重启 ComfyUI 后，双击画布搜索 `Composite Images ♾️Mixlab`。

参考环境为 Linux x86_64、Python 3.12 和 ComfyUI 0.48.1。

---

[打包说明](PACKAGING.md) · [许可协议](LICENSE)

<a name="original"></a>

<details>
<summary>展开查看原有文档、来源与版本说明</summary>

# comfyui-mixlab-nodes-offline

Offline-ready, memory-guarded repackaging of [comfyui-mixlab-nodes](https://github.com/shadowcz007/comfyui-mixlab-nodes) (`unknown`) for air-gapped ComfyUI deployments and memory-bounded containers.

## Offline & Stability Hardening

- **Preflight RAM/VRAM OOM protection (`_offline_memory.py`)**: Guards large (`>= 64 MiB`) tensor allocations, concatenations, upscales, and batch repeats inside ComfyUI node classes (`36` guarded call sites) via ComfyUI's `comfy.memory_management.check_cpu_allocation` (with cgroup v2/v1 fallback) and GPU free VRAM budget.
- **Zero startup/runtime pip installs**: Removed `install.py` / `requirements.txt` (`dependencies = []` in `pyproject.toml`) and neutralized `5` runtime pip call(s).
- **Offline-first model loading**: Enforced signature-safe `local_files_only=True` on `22` HuggingFace loader/download call(s) (overridable with `COMFYUI_OFFLINE_ALLOW_DOWNLOAD=1`).
- **CPU-only & headless safety**: Guarded `2` `torch.cuda.empty_cache()` call(s) and `0` top-level `PromptServer.instance` reference(s).
- **Local static assets**: web/javascript/ui_mixlab.js, webApp/custom.html, webApp/her.html, webApp/index.html, webApp/p5_export/p5-widget/p5-widget.html; stripped `0` remote `<img>` tag(s) from node descriptions.
- **Built-in offline fallbacks**: none required.


</details>
