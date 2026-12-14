# Mixlab Nodes · 接线图册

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

![Prompt Slide ♾️Mixlab · 接线图](art/node-071.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `prompt_keyword` | `STRING` | 文本 |
| 必填 | `weight` | `FLOAT` | -3 ～ 3 |
| 输出 1 | `prompt` | `STRING` | 文本 |

<a name="node-72"></a>

### PromptSimplification ♾️Mixlab

工作流标识 `PromptSimplification`　·　菜单 `♾️Mixlab/Prompt`

![PromptSimplification ♾️Mixlab · 接线图](art/node-072.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `prompt` | `STRING` | 文本 |
| 必填 | `length` | `INT` | 1 ～ 100 |
| 输出 1 | `prompts` | `STRING` | 列表 |

可作为工作流执行终点。

<a name="node-73"></a>

### Random Prompt ♾️Mixlab

工作流标识 `RandomPrompt`　·　菜单 `♾️Mixlab/Prompt`

![Random Prompt ♾️Mixlab · 接线图](art/node-073.svg)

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

![Floating Video ♾️Mixlab · 接线图](art/node-074.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `image` | `IMAGE` | 图像批次 |

可作为工作流执行终点。

<a name="node-75"></a>

### Screen Share ♾️Mixlab

工作流标识 `ScreenShare`　·　菜单 `♾️Mixlab/Screen`

![Screen Share ♾️Mixlab · 接线图](art/node-075.svg)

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

![Apply VisualStyle Prompting ♾️Mixlab · 接线图](art/node-076.svg)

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

![StyleAligned Batch Align ♾️Mixlab · 接线图](art/node-077.svg)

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

![StyleAligned Reference Sampler ♾️Mixlab · 接线图](art/node-078.svg)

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

![StyleAligned Sample Reference Latents ♾️Mixlab · 接线图](art/node-079.svg)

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

![TESTNODE_ ♾️Mixlab · 接线图](art/node-080.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `ANY` | `*` | 通配类型 |
| 输出 1 | `*` | `*` | 列表 |

可作为工作流执行终点。

[返回节点索引](../README.md#catalog)　·　[上一页](ports-07.md)　·　[下一页](ports-09.md)
