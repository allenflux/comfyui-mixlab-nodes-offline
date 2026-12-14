<h1 align="center"><img width="100%" src="docs-cn/art/header.svg" alt="Mixlab Nodes · 交互绘制遮罩并对照局部合成效果"></h1>

<p align="center"><a href="#catalog"><img src="docs-cn/art/catalog.svg" alt="节点索引" width="144"></a>　<a href="#install"><img src="docs-cn/art/setup.svg" alt="安装指南" width="144"></a>　<a href="https://github.com/allenflux/comfyui-workflow-checks/blob/main/workflows/148-mirror-batch.json"><img src="docs-cn/art/example.svg" alt="示例工作流" width="144"></a></p>

把交互式遮罩编辑、图像合成、深度查看和音频分析放进 ComfyUI 工作流。制作预览时可以直接比较两帧，检查局部修改。

## 使用示例

![载入背景与前景 → 交互绘制遮罩 → 合成局部画面 → 并排比较修改效果](docs-cn/art/workflow.svg)

<a name="install"></a>

## 安装与定位

接口参考版本 **0.47.0**　·　**96** 个节点　·　部署基线 **Linux x86_64 / Python 3.12 / ComfyUI 0.48.1**

配置好对应的 Registry 后，执行以下命令。`--no-deps` 会跳过依赖安装，运行时使用镜像和包内提供的依赖。

```bash
comfy node install comfyui-mixlab-nodes-offline@0.47.0 --mode local --no-deps --exit-on-fail
```

重启 ComfyUI 后，在画布上双击并搜索 **App Info ♾️Mixlab**。导入 API 工作流时，用下表中的 `class_type` 核对节点标识。

<a name="catalog"></a>

## 节点索引

点击节点名查看接线图。实线表示必填输入或输出，虚线表示可选输入。`COMBO` 表示下拉选择。端口较多时，图中每组展示前四项，完整顺序见图下方的表格。

| 节点接线图 | 工作流 class_type | 必填 / 可选 | 输出类型 |
|:---|:---|---:|:---|
| [App Info ♾️Mixlab](docs-cn/ports-01.md#node-1) | `AppInfo` | 3 / 8 | 执行终点 |
| [3DImage ♾️Mixlab](docs-cn/ports-01.md#node-2) | `3DImage` | 1 / 1 | `IMAGE` · `MASK` |
| [Depth Viewer ♾️Mixlab](docs-cn/ports-01.md#node-3) | `DepthViewer` | 2 / 1 | `IMAGE` |
| [Analyze Audio ♾️Mixlab](docs-cn/ports-01.md#node-4) | `AnalyzeAudio` | 1 / 0 | `*` |
| [Preview Audio ♾️Mixlab](docs-cn/ports-01.md#node-5) | `AudioPlay` | 1 / 0 | 执行终点 |
| [SpeechRecognition ♾️Mixlab](docs-cn/ports-01.md#node-6) | `SpeechRecognition` | 1 / 1 | `STRING` |
| [SpeechSynthesis ♾️Mixlab](docs-cn/ports-01.md#node-7) | `SpeechSynthesis` | 1 / 0 | `STRING` |
| [Color Input ♾️MixlabApp](docs-cn/ports-01.md#node-8) | `Color` | 1 / 0 | `STRING` · `INT` · `FLOAT` |
| [Image Color Transfer ♾️Mixlab](docs-cn/ports-01.md#node-9) | `ImageColorTransfer` | 3 / 0 | `IMAGE` |
| [CreateCkptNames ♾️Mixlab](docs-cn/ports-01.md#node-10) | `CkptNames_` | 1 / 0 | `*` |
| [CreateSampler\_names ♾️Mixlab](docs-cn/ports-02.md#node-11) | `SamplerNames_` | 1 / 0 | `*` |
| [CreateSeedNode ♾️Mixlab](docs-cn/ports-02.md#node-12) | `Seed_` | 1 / 0 | `INT` |
| [LoraName ♾️Mixlab](docs-cn/ports-02.md#node-13) | `LoraNames_` | 1 / 0 | `*` · `STRING` |
| [ChatGPT &amp; Local LLM ♾️Mixlab](docs-cn/ports-02.md#node-14) | `ChatGPTOpenAI` | 6 / 3 | `STRING` |
| [Json Repair](docs-cn/ports-02.md#node-15) | `JsonRepair` | 2 / 1 | `STRING` |
| [LLM Siliconflow ♾️Mixlab](docs-cn/ports-02.md#node-16) | `SiliconflowLLM` | 7 / 1 | `STRING` |
| [SimulateDevDesignDiscussions ♾️Mixlab Podcast](docs-cn/ports-02.md#node-17) | `SimulateDevDesignDiscussions` | 3 / 3 | `STRING` |
| [Enhance Image ♾️Mixlab](docs-cn/ports-02.md#node-18) | `EnhanceImage` | 2 / 0 | `IMAGE` |
| [Get Image Size ♾️Mixlab](docs-cn/ports-02.md#node-19) | `GetImageSize_` | 1 / 1 | `INT` |
| [GradientImage ♾️Mixlab](docs-cn/ports-02.md#node-20) | `GradientImage` | 4 / 0 | `IMAGE` · `MASK` |
| [Image Batch To List ♾️Mixlab](docs-cn/ports-03.md#node-21) | `ImageBatchToList_` | 1 / 0 | `IMAGE` |
| [Image List To Batch ♾️Mixlab](docs-cn/ports-03.md#node-22) | `ImageListToBatch_` | 1 / 0 | `IMAGE` |
| [ImageCropByAlpha ♾️Mixlab](docs-cn/ports-03.md#node-23) | `ImageCropByAlpha` | 2 / 0 | `IMAGE` · `MASK` · `INT` |
| [LaMaInpainting ♾️Mixlab](docs-cn/ports-03.md#node-24) | `LaMaInpainting` | 2 / 0 | `IMAGE` |
| [Load Images From Path ♾️Mixlab](docs-cn/ports-03.md#node-25) | `LoadImagesFromPath` | 1 / 7 | `IMAGE` · `MASK` · `STRING` |
| [Load Images From URL ♾️Mixlab](docs-cn/ports-03.md#node-26) | `LoadImagesFromURL` | 1 / 1 | `IMAGE` · `MASK` |
| [Load Images(base64) ♾️Mixlab](docs-cn/ports-03.md#node-27) | `LoadImagesToBatch` | 1 / 0 | `IMAGE` |
| [MiniCPM VQA Simple](docs-cn/ports-03.md#node-28) | `MiniCPM_VQA_Simple` | 6 / 0 | `STRING` |
| [MirroredImage ♾️Mixlab](docs-cn/ports-03.md#node-29) | `MirroredImage` | 1 / 0 | `IMAGE` |
| [NoiseImage ♾️Mixlab](docs-cn/ports-03.md#node-30) | `NoiseImage` | 4 / 0 | `IMAGE` |
| [Resize Image ♾️Mixlab](docs-cn/ports-04.md#node-31) | `ResizeImageMixlab` | 3 / 4 | `IMAGE` · `STRING` · `MASK` |
| [Svg Image ♾️Mixlab](docs-cn/ports-04.md#node-32) | `SvgImage` | 1 / 0 | `IMAGE` · `LAYER` |
| [Text Image ♾️Mixlab](docs-cn/ports-04.md#node-33) | `TextImage` | 11 / 0 | `IMAGE` · `MASK` |
| [TextToImage Siliconflow ♾️Mixlab](docs-cn/ports-04.md#node-34) | `SiliconflowTextToImageNode` | 6 / 1 | `IMAGE` |
| [TransparentImage ♾️Mixlab](docs-cn/ports-04.md#node-35) | `TransparentImage` | 4 / 1 | `STRING` · `IMAGE` · `RGBA` |
| [API Key Input ♾️Mixlab](docs-cn/ports-04.md#node-36) | `KeyInput` | 1 / 0 | `STRING` |
| [Float Slider Input ♾️Mixlab](docs-cn/ports-04.md#node-37) | `FloatSlider` | 4 / 0 | `FLOAT` |
| [Font Input ♾️Mixlab](docs-cn/ports-04.md#node-38) | `Font` | 1 / 0 | `STRING` |
| [Grid Input ♾️Mixlab](docs-cn/ports-04.md#node-39) | `GridInput` | 2 / 2 | `_GRID` · `STRING` · `IMAGE` |
| [Images Input ♾️Mixlab](docs-cn/ports-04.md#node-40) | `ImagesPrompt_` | 2 / 0 | `IMAGE` · `STRING` |
| [Int Input ♾️Mixlab](docs-cn/ports-05.md#node-41) | `IntNumber` | 4 / 0 | `INT` |
| [LimitNumber Input ♾️Mixlab](docs-cn/ports-05.md#node-42) | `LimitNumber` | 3 / 0 | `*` |
| [P5 Input ♾️Mixlab for test](docs-cn/ports-05.md#node-43) | `P5Input` | 1 / 0 | `IMAGE` |
| [Text Input ♾️Mixlab](docs-cn/ports-05.md#node-44) | `TextInput_` | 1 / 0 | `STRING` |
| [Center Image ♾️Mixlab](docs-cn/ports-05.md#node-45) | `CenterImage` | 5 / 0 | `_GRID` · `MASK` |
| [Composite Images ♾️Mixlab](docs-cn/ports-05.md#node-46) | `CompositeImages_` | 3 / 3 | `IMAGE` |
| [Grid Display And Save ♾️Mixlab](docs-cn/ports-05.md#node-47) | `GridDisplayAndSave` | 4 / 0 | 执行终点 |
| [Grid Output ♾️Mixlab](docs-cn/ports-05.md#node-48) | `GridOutput` | 1 / 1 | `INT` · `MASK` |
| [Merge Layers ♾️Mixlab](docs-cn/ports-05.md#node-49) | `MergeLayers` | 2 / 1 | `IMAGE` · `MASK` |
| [New Layer ♾️Mixlab](docs-cn/ports-05.md#node-50) | `NewLayer` | 7 / 3 | `LAYER` |
| [Show Layer ♾️Mixlab](docs-cn/ports-06.md#node-51) | `ShowLayer` | 7 / 1 | 无输出端口 |
| [Split Image ♾️Mixlab](docs-cn/ports-06.md#node-52) | `SplitImage` | 3 / 0 | `_GRID` · `MASK` |
| [Area To Mask ♾️Mixlab](docs-cn/ports-06.md#node-53) | `AreaToMask` | 1 / 0 | `MASK` |
| [Edit Mask ♾️Mixlab](docs-cn/ports-06.md#node-54) | `EditMask` | 1 / 1 | `IMAGE` · `MASK` |
| [Face To Mask ♾️Mixlab](docs-cn/ports-06.md#node-55) | `FaceToMask` | 1 / 0 | `MASK` |
| [Feathered Mask ♾️Mixlab](docs-cn/ports-06.md#node-56) | `FeatheredMask` | 3 / 0 | `MASK` |
| [MaskList to Mask ♾️Mixlab](docs-cn/ports-06.md#node-57) | `MaskListMerge_` | 1 / 0 | `MASK` |
| [Outline Mask ♾️Mixlab](docs-cn/ports-06.md#node-58) | `OutlineMask` | 3 / 0 | `MASK` |
| [Preview Mask ♾️Mixlab](docs-cn/ports-06.md#node-59) | `PreviewMask_` | 1 / 0 | 执行终点 |
| [Remove Background ♾️Mixlab](docs-cn/ports-06.md#node-60) | `RembgNode_Mix` | 2 / 0 | `MASK` · `IMAGE` · `RGBA` |
| [Smooth Mask ♾️Mixlab](docs-cn/ports-07.md#node-61) | `SmoothMask` | 2 / 0 | `MASK` |
| [Splitting a long image into sections](docs-cn/ports-07.md#node-62) | `SplitLongMask` | 2 / 0 | `MASK` |
| [Comparing Two Frames ♾️Mixlab](docs-cn/ports-07.md#node-63) | `ComparingTwoFrames_` | 2 / 0 | 执行终点 |
| [Create Json](docs-cn/ports-07.md#node-64) | `CreateJsonNode` | 3 / 1 | `STRING` |
| [Output Prompt and Image ♾️Mixlab](docs-cn/ports-07.md#node-65) | `PromptImage` | 3 / 0 | `STRING` |
| [Save Image Output ♾️Mixlab](docs-cn/ports-07.md#node-66) | `SaveImageAndMetadata_` | 3 / 0 | 执行终点 |
| [Save Image To Local ♾️Mixlab](docs-cn/ports-07.md#node-67) | `SaveImageToLocal` | 2 / 0 | 执行终点 |
| [Clip Interrogator ♾️Mixlab](docs-cn/ports-07.md#node-68) | `ClipInterrogator` | 3 / 0 | `STRING` |
| [Embedding Prompt ♾️Mixlab](docs-cn/ports-07.md#node-69) | `EmbeddingPrompt` | 2 / 0 | `STRING` |
| [GLIGEN TextBox Apply ♾️Mixlab](docs-cn/ports-07.md#node-70) | `GLIGENTextBoxApply_Advanced` | 8 / 1 | `CONDITIONING` · `STRING` |
| [Prompt Slide ♾️Mixlab](docs-cn/ports-08.md#node-71) | `PromptSlide` | 2 / 0 | `STRING` |
| [PromptSimplification ♾️Mixlab](docs-cn/ports-08.md#node-72) | `PromptSimplification` | 2 / 0 | `STRING` |
| [Random Prompt ♾️Mixlab](docs-cn/ports-08.md#node-73) | `RandomPrompt` | 4 / 1 | `STRING` |
| [Floating Video ♾️Mixlab](docs-cn/ports-08.md#node-74) | `FloatingVideo` | 1 / 0 | 执行终点 |
| [Screen Share ♾️Mixlab](docs-cn/ports-08.md#node-75) | `ScreenShare` | 2 / 3 | `IMAGE` · `STRING` · `FLOAT` … |
| [Apply VisualStyle Prompting ♾️Mixlab](docs-cn/ports-08.md#node-76) | `ApplyVisualStylePrompting_` | 10 / 0 | `MODEL` · `CONDITIONING` · `LATENT` |
| [StyleAligned Batch Align ♾️Mixlab](docs-cn/ports-08.md#node-77) | `StyleAlignedBatchAlign_` | 4 / 0 | `MODEL` |
| [StyleAligned Reference Sampler ♾️Mixlab](docs-cn/ports-08.md#node-78) | `StyleAlignedReferenceSampler_` | 15 / 0 | `LATENT` |
| [StyleAligned Sample Reference Latents ♾️Mixlab](docs-cn/ports-08.md#node-79) | `StyleAlignedSampleReferenceLatents_` | 10 / 0 | `STEP_LATENTS` · `LATENT` |
| [TESTNODE\_ ♾️Mixlab](docs-cn/ports-08.md#node-80) | `TESTNODE_` | 1 / 0 | `*` |
| [TESTNODE\_TOKEN ♾️Mixlab](docs-cn/ports-09.md#node-81) | `TESTNODE_TOKEN` | 2 / 0 | `STRING` |
| [Character In Text](docs-cn/ports-09.md#node-82) | `CharacterInText` | 3 / 0 | `INT` |
| [JoinWithDelimiter](docs-cn/ports-09.md#node-83) | `JoinWithDelimiter` | 2 / 0 | `STRING` |
| [Show Text ♾️MixlabApp](docs-cn/ports-09.md#node-84) | `ShowTextForGPT` | 1 / 1 | `STRING` |
| [Text Split By Delimiter](docs-cn/ports-09.md#node-85) | `TextSplitByDelimiter` | 5 / 0 | `STRING` |
| [TextToNumber](docs-cn/ports-09.md#node-86) | `TextToNumber` | 3 / 1 | `INT` |
| [DynamicDelayByText ♾️Mixlab](docs-cn/ports-09.md#node-87) | `DynamicDelayProcessor` | 1 / 5 | `*` |
| [List Switch By Index ♾️Mixlab](docs-cn/ports-09.md#node-88) | `SwitchByIndex` | 2 / 2 | `*` · `INT` |
| [Math Operation ♾️Mixlab](docs-cn/ports-09.md#node-89) | `MultiplicationNode` | 3 / 0 | `FLOAT` · `INT` |
| [Split List ♾️Mixlab](docs-cn/ports-09.md#node-90) | `ListSplit_` | 3 / 1 | `*` |
| [Create Incrementing Number List ♾️Mixlab](docs-cn/ports-10.md#node-91) | `IncrementingListNode_` | 4 / 1 | `INT` · `FLOAT` |
| [Kling Video Generation @fal](docs-cn/ports-10.md#node-92) | `VideoGenKlingNode` | 5 / 1 | `STRING` |
| [Load Video from URL](docs-cn/ports-10.md#node-93) | `LoadVideoFromURL` | 8 / 0 | `IMAGE` · `INT` · `VHS_VIDEOINFO` |
| [Luma Dream Machine @fal](docs-cn/ports-10.md#node-94) | `VideoGenLumaDreamMachineNode` | 3 / 2 | `STRING` |
| [MaskList Replace ♾️Mixlab](docs-cn/ports-10.md#node-95) | `MaskListReplace_` | 5 / 0 | `MASK` |
| [Runway Gen3 Image-to-Video @fal](docs-cn/ports-10.md#node-96) | `VideoGenRunwayGen3Node` | 5 / 0 | `STRING` |

## 参考资料

[打包说明](PACKAGING.md)　 / 　[许可协议](LICENSE)　 / 　[原版说明](#original)

<a name="original"></a>

## 原版说明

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
