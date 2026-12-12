# Packaging & Hardening Summary — `comfyui-mixlab-nodes-offline`

| Field | Value |
| --- | --- |
| Package Name | `comfyui-mixlab-nodes-offline` |
| Version | `0.46.1` |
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
