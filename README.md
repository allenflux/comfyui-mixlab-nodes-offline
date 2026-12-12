# comfyui-mixlab-nodes-offline

Offline-ready, memory-guarded repackaging of [comfyui-mixlab-nodes](https://github.com/shadowcz007/comfyui-mixlab-nodes) (`unknown`) for air-gapped ComfyUI deployments and memory-bounded containers.

## Offline & Stability Hardening

- **Preflight RAM/VRAM OOM protection (`_offline_memory.py`)**: Guards large (`>= 64 MiB`) tensor allocations, concatenations, upscales, and batch repeats inside ComfyUI node classes (`36` guarded call sites) via ComfyUI's `comfy.memory_management.check_cpu_allocation` (with cgroup v2/v1 fallback) and GPU free VRAM budget.
- **Zero startup/runtime pip installs**: Removed `install.py` / `requirements.txt` (`dependencies = []` in `pyproject.toml`) and neutralized `5` runtime pip call(s).
- **Offline-first model loading**: Enforced signature-safe `local_files_only=True` on `22` HuggingFace loader/download call(s) (overridable with `COMFYUI_OFFLINE_ALLOW_DOWNLOAD=1`).
- **CPU-only & headless safety**: Guarded `2` `torch.cuda.empty_cache()` call(s) and `0` top-level `PromptServer.instance` reference(s).
- **Local static assets**: web/javascript/ui_mixlab.js, webApp/custom.html, webApp/her.html, webApp/index.html, webApp/p5_export/p5-widget/p5-widget.html; stripped `0` remote `<img>` tag(s) from node descriptions.
- **Built-in offline fallbacks**: none required.

## 前端离线资源

p5.js 预览内置版本为 `1.10.0`。使用其它版本时，把相应的 `p5.js` 放到
`webApp/p5_export/p5-widget/p5-versions/<版本>/p5.js`，并通过页面的
`data-p5-version` 属性选择版本。内置库按 LGPL-2.1 分发，可替换同路径的 JavaScript。
Three.js Draco、KTX2 和 Lottie 查看器依赖也可直接从包中加载。
