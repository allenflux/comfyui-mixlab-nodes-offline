# Mixlab Nodes · Node index

[Back to README](../README.en.md) · [简体中文](../docs-cn/nodes.md)

Nodes are grouped by ComfyUI menu. Select a node for its wiring diagram, parameters and outputs. Use the exact `class_type` in API workflows.

Solid lines indicate required inputs and outputs. Dashed lines indicate optional inputs. Diagrams show up to four ports per group. The tables list every port in order.

<details>
<summary>Jump to a menu</summary>

- [♾️Mixlab](#group-1) (1)
- [♾️Mixlab/3D](#group-2) (2)
- [♾️Mixlab/Audio](#group-3) (4)
- [♾️Mixlab/Color](#group-4) (2)
- [♾️Mixlab/Experiment](#group-5) (4)
- [♾️Mixlab/GPT](#group-6) (4)
- [♾️Mixlab/Image](#group-7) (18)
- [♾️Mixlab/Input](#group-8) (9)
- [♾️Mixlab/Layer](#group-9) (8)
- [♾️Mixlab/Mask](#group-10) (10)
- [♾️Mixlab/Output](#group-11) (5)
- [♾️Mixlab/Prompt](#group-12) (6)
- [♾️Mixlab/Screen](#group-13) (2)
- [♾️Mixlab/Style](#group-14) (4)
- [♾️Mixlab/Test](#group-15) (2)
- [♾️Mixlab/Text](#group-16) (5)
- [♾️Mixlab/Utils](#group-17) (4)
- [♾️Mixlab/Video](#group-18) (6)

</details>

<a name="group-1"></a>

### ♾️Mixlab

| Node | Workflow ID (class_type) | Required / optional | Outputs |
|:---|:---|---:|:---|
| [App Info ♾️Mixlab](ports-01.md#node-1) | `AppInfo` | 3 / 8 | Output node |

<a name="group-2"></a>

### ♾️Mixlab/3D

| Node | Workflow ID (class_type) | Required / optional | Outputs |
|:---|:---|---:|:---|
| [3DImage ♾️Mixlab](ports-01.md#node-2) | `3DImage` | 1 / 1 | `IMAGE` · `MASK` |
| [Depth Viewer ♾️Mixlab](ports-01.md#node-3) | `DepthViewer` | 2 / 1 | `IMAGE` |

<a name="group-3"></a>

### ♾️Mixlab/Audio

| Node | Workflow ID (class_type) | Required / optional | Outputs |
|:---|:---|---:|:---|
| [Analyze Audio ♾️Mixlab](ports-01.md#node-4) | `AnalyzeAudio` | 1 / 0 | `*` |
| [Preview Audio ♾️Mixlab](ports-01.md#node-5) | `AudioPlay` | 1 / 0 | Output node |
| [SpeechRecognition ♾️Mixlab](ports-01.md#node-6) | `SpeechRecognition` | 1 / 1 | `STRING` |
| [SpeechSynthesis ♾️Mixlab](ports-01.md#node-7) | `SpeechSynthesis` | 1 / 0 | `STRING` |

<a name="group-4"></a>

### ♾️Mixlab/Color

| Node | Workflow ID (class_type) | Required / optional | Outputs |
|:---|:---|---:|:---|
| [Color Input ♾️MixlabApp](ports-01.md#node-8) | `Color` | 1 / 0 | `STRING` · `INT` · `FLOAT` |
| [Image Color Transfer ♾️Mixlab](ports-01.md#node-9) | `ImageColorTransfer` | 3 / 0 | `IMAGE` |

<a name="group-5"></a>

### ♾️Mixlab/Experiment

| Node | Workflow ID (class_type) | Required / optional | Outputs |
|:---|:---|---:|:---|
| [CreateCkptNames ♾️Mixlab](ports-01.md#node-10) | `CkptNames_` | 1 / 0 | `*` |
| [CreateSampler\_names ♾️Mixlab](ports-02.md#node-11) | `SamplerNames_` | 1 / 0 | `*` |
| [CreateSeedNode ♾️Mixlab](ports-02.md#node-12) | `Seed_` | 1 / 0 | `INT` |
| [LoraName ♾️Mixlab](ports-02.md#node-13) | `LoraNames_` | 1 / 0 | `*` · `STRING` |

<a name="group-6"></a>

### ♾️Mixlab/GPT

| Node | Workflow ID (class_type) | Required / optional | Outputs |
|:---|:---|---:|:---|
| [ChatGPT &amp; Local LLM ♾️Mixlab](ports-02.md#node-14) | `ChatGPTOpenAI` | 6 / 3 | `STRING` |
| [Json Repair](ports-02.md#node-15) | `JsonRepair` | 2 / 1 | `STRING` |
| [LLM Siliconflow ♾️Mixlab](ports-02.md#node-16) | `SiliconflowLLM` | 7 / 1 | `STRING` |
| [SimulateDevDesignDiscussions ♾️Mixlab Podcast](ports-02.md#node-17) | `SimulateDevDesignDiscussions` | 3 / 3 | `STRING` |

<a name="group-7"></a>

### ♾️Mixlab/Image

| Node | Workflow ID (class_type) | Required / optional | Outputs |
|:---|:---|---:|:---|
| [Enhance Image ♾️Mixlab](ports-02.md#node-18) | `EnhanceImage` | 2 / 0 | `IMAGE` |
| [Get Image Size ♾️Mixlab](ports-02.md#node-19) | `GetImageSize_` | 1 / 1 | `INT` |
| [GradientImage ♾️Mixlab](ports-02.md#node-20) | `GradientImage` | 4 / 0 | `IMAGE` · `MASK` |
| [Image Batch To List ♾️Mixlab](ports-03.md#node-21) | `ImageBatchToList_` | 1 / 0 | `IMAGE` |
| [Image List To Batch ♾️Mixlab](ports-03.md#node-22) | `ImageListToBatch_` | 1 / 0 | `IMAGE` |
| [ImageCropByAlpha ♾️Mixlab](ports-03.md#node-23) | `ImageCropByAlpha` | 2 / 0 | `IMAGE` · `MASK` · `INT` |
| [LaMaInpainting ♾️Mixlab](ports-03.md#node-24) | `LaMaInpainting` | 2 / 0 | `IMAGE` |
| [Load Images From Path ♾️Mixlab](ports-03.md#node-25) | `LoadImagesFromPath` | 1 / 7 | `IMAGE` · `MASK` · `STRING` |
| [Load Images From URL ♾️Mixlab](ports-03.md#node-26) | `LoadImagesFromURL` | 1 / 1 | `IMAGE` · `MASK` |
| [Load Images(base64) ♾️Mixlab](ports-03.md#node-27) | `LoadImagesToBatch` | 1 / 0 | `IMAGE` |
| [MiniCPM VQA Simple](ports-03.md#node-28) | `MiniCPM_VQA_Simple` | 6 / 0 | `STRING` |
| [MirroredImage ♾️Mixlab](ports-03.md#node-29) | `MirroredImage` | 1 / 0 | `IMAGE` |
| [NoiseImage ♾️Mixlab](ports-03.md#node-30) | `NoiseImage` | 4 / 0 | `IMAGE` |
| [Resize Image ♾️Mixlab](ports-04.md#node-31) | `ResizeImageMixlab` | 3 / 4 | `IMAGE` · `STRING` · `MASK` |
| [Svg Image ♾️Mixlab](ports-04.md#node-32) | `SvgImage` | 1 / 0 | `IMAGE` · `LAYER` |
| [Text Image ♾️Mixlab](ports-04.md#node-33) | `TextImage` | 11 / 0 | `IMAGE` · `MASK` |
| [TextToImage Siliconflow ♾️Mixlab](ports-04.md#node-34) | `SiliconflowTextToImageNode` | 6 / 1 | `IMAGE` |
| [TransparentImage ♾️Mixlab](ports-04.md#node-35) | `TransparentImage` | 4 / 1 | `STRING` · `IMAGE` · `RGBA` |

<a name="group-8"></a>

### ♾️Mixlab/Input

| Node | Workflow ID (class_type) | Required / optional | Outputs |
|:---|:---|---:|:---|
| [API Key Input ♾️Mixlab](ports-04.md#node-36) | `KeyInput` | 1 / 0 | `STRING` |
| [Float Slider Input ♾️Mixlab](ports-04.md#node-37) | `FloatSlider` | 4 / 0 | `FLOAT` |
| [Font Input ♾️Mixlab](ports-04.md#node-38) | `Font` | 1 / 0 | `STRING` |
| [Grid Input ♾️Mixlab](ports-04.md#node-39) | `GridInput` | 2 / 2 | `_GRID` · `STRING` · `IMAGE` |
| [Images Input ♾️Mixlab](ports-04.md#node-40) | `ImagesPrompt_` | 2 / 0 | `IMAGE` · `STRING` |
| [Int Input ♾️Mixlab](ports-05.md#node-41) | `IntNumber` | 4 / 0 | `INT` |
| [LimitNumber Input ♾️Mixlab](ports-05.md#node-42) | `LimitNumber` | 3 / 0 | `*` |
| [P5 Input ♾️Mixlab for test](ports-05.md#node-43) | `P5Input` | 1 / 0 | `IMAGE` |
| [Text Input ♾️Mixlab](ports-05.md#node-44) | `TextInput_` | 1 / 0 | `STRING` |

<a name="group-9"></a>

### ♾️Mixlab/Layer

| Node | Workflow ID (class_type) | Required / optional | Outputs |
|:---|:---|---:|:---|
| [Center Image ♾️Mixlab](ports-05.md#node-45) | `CenterImage` | 5 / 0 | `_GRID` · `MASK` |
| [Composite Images ♾️Mixlab](ports-05.md#node-46) | `CompositeImages_` | 3 / 3 | `IMAGE` |
| [Grid Display And Save ♾️Mixlab](ports-05.md#node-47) | `GridDisplayAndSave` | 4 / 0 | Output node |
| [Grid Output ♾️Mixlab](ports-05.md#node-48) | `GridOutput` | 1 / 1 | `INT` · `MASK` |
| [Merge Layers ♾️Mixlab](ports-05.md#node-49) | `MergeLayers` | 2 / 1 | `IMAGE` · `MASK` |
| [New Layer ♾️Mixlab](ports-05.md#node-50) | `NewLayer` | 7 / 3 | `LAYER` |
| [Show Layer ♾️Mixlab](ports-06.md#node-51) | `ShowLayer` | 7 / 1 | No outputs |
| [Split Image ♾️Mixlab](ports-06.md#node-52) | `SplitImage` | 3 / 0 | `_GRID` · `MASK` |

<a name="group-10"></a>

### ♾️Mixlab/Mask

| Node | Workflow ID (class_type) | Required / optional | Outputs |
|:---|:---|---:|:---|
| [Area To Mask ♾️Mixlab](ports-06.md#node-53) | `AreaToMask` | 1 / 0 | `MASK` |
| [Edit Mask ♾️Mixlab](ports-06.md#node-54) | `EditMask` | 1 / 1 | `IMAGE` · `MASK` |
| [Face To Mask ♾️Mixlab](ports-06.md#node-55) | `FaceToMask` | 1 / 0 | `MASK` |
| [Feathered Mask ♾️Mixlab](ports-06.md#node-56) | `FeatheredMask` | 3 / 0 | `MASK` |
| [MaskList to Mask ♾️Mixlab](ports-06.md#node-57) | `MaskListMerge_` | 1 / 0 | `MASK` |
| [Outline Mask ♾️Mixlab](ports-06.md#node-58) | `OutlineMask` | 3 / 0 | `MASK` |
| [Preview Mask ♾️Mixlab](ports-06.md#node-59) | `PreviewMask_` | 1 / 0 | Output node |
| [Remove Background ♾️Mixlab](ports-06.md#node-60) | `RembgNode_Mix` | 2 / 0 | `MASK` · `IMAGE` · `RGBA` |
| [Smooth Mask ♾️Mixlab](ports-07.md#node-61) | `SmoothMask` | 2 / 0 | `MASK` |
| [Splitting a long image into sections](ports-07.md#node-62) | `SplitLongMask` | 2 / 0 | `MASK` |

<a name="group-11"></a>

### ♾️Mixlab/Output

| Node | Workflow ID (class_type) | Required / optional | Outputs |
|:---|:---|---:|:---|
| [Comparing Two Frames ♾️Mixlab](ports-07.md#node-63) | `ComparingTwoFrames_` | 2 / 0 | Output node |
| [Create Json](ports-07.md#node-64) | `CreateJsonNode` | 3 / 1 | `STRING` |
| [Output Prompt and Image ♾️Mixlab](ports-07.md#node-65) | `PromptImage` | 3 / 0 | `STRING` |
| [Save Image Output ♾️Mixlab](ports-07.md#node-66) | `SaveImageAndMetadata_` | 3 / 0 | Output node |
| [Save Image To Local ♾️Mixlab](ports-07.md#node-67) | `SaveImageToLocal` | 2 / 0 | Output node |

<a name="group-12"></a>

### ♾️Mixlab/Prompt

| Node | Workflow ID (class_type) | Required / optional | Outputs |
|:---|:---|---:|:---|
| [Clip Interrogator ♾️Mixlab](ports-07.md#node-68) | `ClipInterrogator` | 3 / 0 | `STRING` |
| [Embedding Prompt ♾️Mixlab](ports-07.md#node-69) | `EmbeddingPrompt` | 2 / 0 | `STRING` |
| [GLIGEN TextBox Apply ♾️Mixlab](ports-07.md#node-70) | `GLIGENTextBoxApply_Advanced` | 8 / 1 | `CONDITIONING` · `STRING` |
| [Prompt Slide ♾️Mixlab](ports-08.md#node-71) | `PromptSlide` | 2 / 0 | `STRING` |
| [PromptSimplification ♾️Mixlab](ports-08.md#node-72) | `PromptSimplification` | 2 / 0 | `STRING` |
| [Random Prompt ♾️Mixlab](ports-08.md#node-73) | `RandomPrompt` | 4 / 1 | `STRING` |

<a name="group-13"></a>

### ♾️Mixlab/Screen

| Node | Workflow ID (class_type) | Required / optional | Outputs |
|:---|:---|---:|:---|
| [Floating Video ♾️Mixlab](ports-08.md#node-74) | `FloatingVideo` | 1 / 0 | Output node |
| [Screen Share ♾️Mixlab](ports-08.md#node-75) | `ScreenShare` | 2 / 3 | `IMAGE` · `STRING` · `FLOAT` … |

<a name="group-14"></a>

### ♾️Mixlab/Style

| Node | Workflow ID (class_type) | Required / optional | Outputs |
|:---|:---|---:|:---|
| [Apply VisualStyle Prompting ♾️Mixlab](ports-08.md#node-76) | `ApplyVisualStylePrompting_` | 10 / 0 | `MODEL` · `CONDITIONING` · `LATENT` |
| [StyleAligned Batch Align ♾️Mixlab](ports-08.md#node-77) | `StyleAlignedBatchAlign_` | 4 / 0 | `MODEL` |
| [StyleAligned Reference Sampler ♾️Mixlab](ports-08.md#node-78) | `StyleAlignedReferenceSampler_` | 15 / 0 | `LATENT` |
| [StyleAligned Sample Reference Latents ♾️Mixlab](ports-08.md#node-79) | `StyleAlignedSampleReferenceLatents_` | 10 / 0 | `STEP_LATENTS` · `LATENT` |

<a name="group-15"></a>

### ♾️Mixlab/Test

| Node | Workflow ID (class_type) | Required / optional | Outputs |
|:---|:---|---:|:---|
| [TESTNODE\_ ♾️Mixlab](ports-08.md#node-80) | `TESTNODE_` | 1 / 0 | `*` |
| [TESTNODE\_TOKEN ♾️Mixlab](ports-09.md#node-81) | `TESTNODE_TOKEN` | 2 / 0 | `STRING` |

<a name="group-16"></a>

### ♾️Mixlab/Text

| Node | Workflow ID (class_type) | Required / optional | Outputs |
|:---|:---|---:|:---|
| [Character In Text](ports-09.md#node-82) | `CharacterInText` | 3 / 0 | `INT` |
| [JoinWithDelimiter](ports-09.md#node-83) | `JoinWithDelimiter` | 2 / 0 | `STRING` |
| [Show Text ♾️MixlabApp](ports-09.md#node-84) | `ShowTextForGPT` | 1 / 1 | `STRING` |
| [Text Split By Delimiter](ports-09.md#node-85) | `TextSplitByDelimiter` | 5 / 0 | `STRING` |
| [TextToNumber](ports-09.md#node-86) | `TextToNumber` | 3 / 1 | `INT` |

<a name="group-17"></a>

### ♾️Mixlab/Utils

| Node | Workflow ID (class_type) | Required / optional | Outputs |
|:---|:---|---:|:---|
| [DynamicDelayByText ♾️Mixlab](ports-09.md#node-87) | `DynamicDelayProcessor` | 1 / 5 | `*` |
| [List Switch By Index ♾️Mixlab](ports-09.md#node-88) | `SwitchByIndex` | 2 / 2 | `*` · `INT` |
| [Math Operation ♾️Mixlab](ports-09.md#node-89) | `MultiplicationNode` | 3 / 0 | `FLOAT` · `INT` |
| [Split List ♾️Mixlab](ports-09.md#node-90) | `ListSplit_` | 3 / 1 | `*` |

<a name="group-18"></a>

### ♾️Mixlab/Video

| Node | Workflow ID (class_type) | Required / optional | Outputs |
|:---|:---|---:|:---|
| [Create Incrementing Number List ♾️Mixlab](ports-10.md#node-91) | `IncrementingListNode_` | 4 / 1 | `INT` · `FLOAT` |
| [Kling Video Generation @fal](ports-10.md#node-92) | `VideoGenKlingNode` | 5 / 1 | `STRING` |
| [Load Video from URL](ports-10.md#node-93) | `LoadVideoFromURL` | 8 / 0 | `IMAGE` · `INT` · `VHS_VIDEOINFO` |
| [Luma Dream Machine @fal](ports-10.md#node-94) | `VideoGenLumaDreamMachineNode` | 3 / 2 | `STRING` |
| [MaskList Replace ♾️Mixlab](ports-10.md#node-95) | `MaskListReplace_` | 5 / 0 | `MASK` |
| [Runway Gen3 Image-to-Video @fal](ports-10.md#node-96) | `VideoGenRunwayGen3Node` | 5 / 0 | `STRING` |
