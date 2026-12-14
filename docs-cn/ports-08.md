# comfyui-mixlab-nodes · 接线图册

[返回节点索引](../README.md#catalog)　·　[上一页](ports-07.md)　·　[下一页](ports-09.md)

| 节点接线图 | 工作流 class_type | 必填 / 可选 | 输出类型 |
|:---|:---|---:|:---|
| [Prompt Slide ♾️Mixlab](#node-71) | `PromptSlide` | 2 / 0 | `STRING` |
| [PromptSimplification ♾️Mixlab](#node-72) | `PromptSimplification` | 2 / 0 | `STRING` |
| [Random Prompt ♾️Mixlab](#node-73) | `RandomPrompt` | 4 / 1 | `STRING` |
| [Floating Video ♾️Mixlab](#node-74) | `FloatingVideo` | 1 / 0 | 执行终点 |
| [Screen Share ♾️Mixlab](#node-75) | `ScreenShare` | 2 / 3 | `IMAGE` · `STRING` · `FLOAT` … |
| [Apply VisualStyle Prompting ♾️Mixlab](#node-76) | `ApplyVisualStylePrompting_` | 10 / 0 | `MODEL` · `CONDITIONING` · `LATENT` |
| [StyleAligned Batch Align ♾️Mixlab](#node-77) | `StyleAlignedBatchAlign_` | 4 / 0 | `MODEL` |
| [StyleAligned Reference Sampler ♾️Mixlab](#node-78) | `StyleAlignedReferenceSampler_` | 15 / 0 | `LATENT` |
| [StyleAligned Sample Reference Latents ♾️Mixlab](#node-79) | `StyleAlignedSampleReferenceLatents_` | 10 / 0 | `STEP_LATENTS` · `LATENT` |
| [TESTNODE\_ ♾️Mixlab](#node-80) | `TESTNODE_` | 1 / 0 | `*` |

<a name="node-71"></a>

### Prompt Slide ♾️Mixlab

工作流标识 `PromptSlide`　·　菜单 `♾️Mixlab/Prompt`

```mermaid
flowchart LR
    N["Prompt Slide   Mixlab"]
    A["prompt_keyword · STRING<br/>weight · FLOAT"] -->|必填| N
    N -->|输出| Z["prompt · STRING"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `prompt_keyword` | `STRING` | 文本 |
| 必填 | `weight` | `FLOAT` | -3 ～ 3 |
| 输出 1 | `prompt` | `STRING` | 文本 |

<a name="node-72"></a>

### PromptSimplification ♾️Mixlab

工作流标识 `PromptSimplification`　·　菜单 `♾️Mixlab/Prompt`

```mermaid
flowchart LR
    N["PromptSimplification   Mixlab"]
    A["prompt · STRING<br/>length · INT"] -->|必填| N
    N -->|输出| Z["prompts · STRING"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `prompt` | `STRING` | 文本 |
| 必填 | `length` | `INT` | 1 ～ 100 |
| 输出 1 | `prompts` | `STRING` | 列表 |

可作为工作流执行终点。

<a name="node-73"></a>

### Random Prompt ♾️Mixlab

工作流标识 `RandomPrompt`　·　菜单 `♾️Mixlab/Prompt`

```mermaid
flowchart LR
    N["Random Prompt   Mixlab"]
    A["max_count · INT<br/>mutable_prompt · STRING<br/>immutable_prompt · STRING<br/>random_sample · COMBO"] -->|必填| N
    B["seed · *"] -->|可选| N
    N -->|输出| Z["STRING"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style B fill:#fef3c7,stroke:#d97706,color:#78350f
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `max_count` | `INT` | 1 ～ 1000 |
| 必填 | `mutable_prompt` | `STRING` | 文本 |
| 必填 | `immutable_prompt` | `STRING` | 文本 |
| 必填 | `random_sample` | `COMBO` | 下拉选项 |
| 可选 | `seed` | `*` | 通配类型 |
| 输出 1 | `STRING` | `STRING` | 列表 |

可作为工作流执行终点。

<a name="node-74"></a>

### Floating Video ♾️Mixlab

工作流标识 `FloatingVideo`　·　菜单 `♾️Mixlab/Screen`

```mermaid
flowchart LR
    N["Floating Video   Mixlab"]
    A["image · IMAGE"] -->|必填| N
    N --> Z["执行终点"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `image` | `IMAGE` | 图像批次 |

可作为工作流执行终点。

<a name="node-75"></a>

### Screen Share ♾️Mixlab

工作流标识 `ScreenShare`　·　菜单 `♾️Mixlab/Screen`

```mermaid
flowchart LR
    N["Screen Share   Mixlab"]
    A["image_base64 · CHEESE<br/>refresh_rate · INT"] -->|必填| N
    B["prompt · PROMPT<br/>slide · SLIDE<br/>seed · SEED"] -->|可选| N
    N -->|输出| Z["current frame (image) · IMAGE<br/>prompt · STRING<br/>denoise (float) · FLOAT<br/>seed (int) · INT"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style B fill:#fef3c7,stroke:#d97706,color:#78350f
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `image_base64` | `CHEESE` | — |
| 必填 | `refresh_rate` | `INT` | 整数 |
| 可选 | `prompt` | `PROMPT` | — |
| 可选 | `slide` | `SLIDE` | — |
| 可选 | `seed` | `SEED` | — |
| 输出 1 | `current frame (image)` | `IMAGE` | 图像批次 |
| 输出 2 | `prompt` | `STRING` | 文本 |
| 输出 3 | `denoise (float)` | `FLOAT` | 浮点数 |
| 输出 4 | `seed (int)` | `INT` | 整数 |

<a name="node-76"></a>

### Apply VisualStyle Prompting ♾️Mixlab

工作流标识 `ApplyVisualStylePrompting_`　·　菜单 `♾️Mixlab/Style`

```mermaid
flowchart LR
    N["Apply VisualStyle Prompting   Mixlab"]
    A["reference_image · IMAGE<br/>reference_image_text · STRING<br/>model · MODEL<br/>clip · CLIP<br/>另有 6 项"] -->|必填| N
    N -->|输出| Z["model · MODEL<br/>positive · CONDITIONING<br/>negative · CONDITIONING<br/>latents · LATENT"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `reference_image` | `IMAGE` | 图像批次 |
| 必填 | `reference_image_text` | `STRING` | 文本 |
| 必填 | `model` | `MODEL` | 扩散模型 |
| 必填 | `clip` | `CLIP` | 文本编码器 |
| 必填 | `vae` | `VAE` | 图像编解码器 |
| 必填 | `positive` | `CONDITIONING` | 条件数据 |
| 必填 | `negative` | `CONDITIONING` | 条件数据 |
| 必填 | `enabled` | `BOOLEAN` | 布尔值 |
| 必填 | `denoise` | `FLOAT` | 0.0 ～ 1.0 |
| 必填 | `batch_size` | `INT` | 1 ～ 4096 |
| 输出 1 | `model` | `MODEL` | 扩散模型 |
| 输出 2 | `positive` | `CONDITIONING` | 条件数据 |
| 输出 3 | `negative` | `CONDITIONING` | 条件数据 |
| 输出 4 | `latents` | `LATENT` | 潜空间样本 |

<a name="node-77"></a>

### StyleAligned Batch Align ♾️Mixlab

工作流标识 `StyleAlignedBatchAlign_`　·　菜单 `♾️Mixlab/Style`

```mermaid
flowchart LR
    N["StyleAligned Batch Align   Mixlab"]
    A["model · MODEL<br/>share_norm · COMBO<br/>share_attn · COMBO<br/>scale · FLOAT"] -->|必填| N
    N -->|输出| Z["MODEL"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `model` | `MODEL` | 扩散模型 |
| 必填 | `share_norm` | `COMBO` | 下拉选项 |
| 必填 | `share_attn` | `COMBO` | 下拉选项 |
| 必填 | `scale` | `FLOAT` | 0 ～ 1.0 |
| 输出 1 | `MODEL` | `MODEL` | 扩散模型 |

<a name="node-78"></a>

### StyleAligned Reference Sampler ♾️Mixlab

工作流标识 `StyleAlignedReferenceSampler_`　·　菜单 `♾️Mixlab/Style`

```mermaid
flowchart LR
    N["StyleAligned Reference Sampler   Mixlab"]
    A["ref_latents · STEP_LATENTS<br/>reference_image_text · STRING<br/>model · MODEL<br/>clip · CLIP<br/>另有 11 项"] -->|必填| N
    N -->|输出| Z["output · LATENT<br/>denoised_output · LATENT"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `ref_latents` | `STEP_LATENTS` | — |
| 必填 | `reference_image_text` | `STRING` | 文本 |
| 必填 | `model` | `MODEL` | 扩散模型 |
| 必填 | `clip` | `CLIP` | 文本编码器 |
| 必填 | `positive` | `CONDITIONING` | 条件数据 |
| 必填 | `negative` | `CONDITIONING` | 条件数据 |
| 必填 | `share_norm` | `COMBO` | 下拉选项 |
| 必填 | `share_attn` | `COMBO` | 下拉选项 |
| 必填 | `scale` | `FLOAT` | 0 ～ 2.0 |
| 必填 | `batch_size` | `INT` | 1 ～ 8 |
| 必填 | `seed` | `INT` | 整数 |
| 必填 | `steps` | `INT` | 1 ～ 10000 |
| 必填 | `cfg` | `FLOAT` | 0.0 ～ 100.0 |
| 必填 | `scheduler` | `COMBO` | 下拉选项 |
| 必填 | `denoise` | `FLOAT` | 0.0 ～ 1.0 |
| 输出 1 | `output` | `LATENT` | 潜空间样本 |
| 输出 2 | `denoised_output` | `LATENT` | 潜空间样本 |

<a name="node-79"></a>

### StyleAligned Sample Reference Latents ♾️Mixlab

工作流标识 `StyleAlignedSampleReferenceLatents_`　·　菜单 `♾️Mixlab/Style`

```mermaid
flowchart LR
    N["StyleAligned Sample Reference Latents   Mixlab"]
    A["reference_image · IMAGE<br/>positive · CONDITIONING<br/>negative · CONDITIONING<br/>model · MODEL<br/>另有 6 项"] -->|必填| N
    N -->|输出| Z["ref_latents · STEP_LATENTS<br/>noised_output · LATENT"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `reference_image` | `IMAGE` | 图像批次 |
| 必填 | `positive` | `CONDITIONING` | 条件数据 |
| 必填 | `negative` | `CONDITIONING` | 条件数据 |
| 必填 | `model` | `MODEL` | 扩散模型 |
| 必填 | `vae` | `VAE` | 图像编解码器 |
| 必填 | `seed` | `INT` | 整数 |
| 必填 | `steps` | `INT` | 1 ～ 10000 |
| 必填 | `cfg` | `FLOAT` | 0.0 ～ 100.0 |
| 必填 | `scheduler` | `COMBO` | 下拉选项 |
| 必填 | `denoise` | `FLOAT` | 0.0 ～ 1.0 |
| 输出 1 | `ref_latents` | `STEP_LATENTS` | — |
| 输出 2 | `noised_output` | `LATENT` | 潜空间样本 |

<a name="node-80"></a>

### TESTNODE\_ ♾️Mixlab

工作流标识 `TESTNODE_`　·　菜单 `♾️Mixlab/Test`

```mermaid
flowchart LR
    N["TESTNODE_   Mixlab"]
    A["ANY · *"] -->|必填| N
    N -->|输出| Z["*"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `ANY` | `*` | 通配类型 |
| 输出 1 | `*` | `*` | 列表 |

可作为工作流执行终点。

[返回节点索引](../README.md#catalog)　·　[上一页](ports-07.md)　·　[下一页](ports-09.md)
