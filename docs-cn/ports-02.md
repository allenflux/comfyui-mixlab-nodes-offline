# comfyui-mixlab-nodes · 接线图册

[返回节点索引](../README.md#catalog)　·　[上一页](ports-01.md)　·　[下一页](ports-03.md)

| 节点接线图 | 工作流 class_type | 必填 / 可选 | 输出类型 |
|:---|:---|---:|:---|
| [CreateSampler\_names ♾️Mixlab](#node-11) | `SamplerNames_` | 1 / 0 | `*` |
| [CreateSeedNode ♾️Mixlab](#node-12) | `Seed_` | 1 / 0 | `INT` |
| [LoraName ♾️Mixlab](#node-13) | `LoraNames_` | 1 / 0 | `*` · `STRING` |
| [ChatGPT &amp; Local LLM ♾️Mixlab](#node-14) | `ChatGPTOpenAI` | 6 / 3 | `STRING` |
| [Json Repair](#node-15) | `JsonRepair` | 2 / 1 | `STRING` |
| [LLM Siliconflow ♾️Mixlab](#node-16) | `SiliconflowLLM` | 7 / 1 | `STRING` |
| [SimulateDevDesignDiscussions ♾️Mixlab Podcast](#node-17) | `SimulateDevDesignDiscussions` | 3 / 3 | `STRING` |
| [Enhance Image ♾️Mixlab](#node-18) | `EnhanceImage` | 2 / 0 | `IMAGE` |
| [Get Image Size ♾️Mixlab](#node-19) | `GetImageSize_` | 1 / 1 | `INT` |
| [GradientImage ♾️Mixlab](#node-20) | `GradientImage` | 4 / 0 | `IMAGE` · `MASK` |

<a name="node-11"></a>

### CreateSampler\_names ♾️Mixlab

工作流标识 `SamplerNames_`　·　菜单 `♾️Mixlab/Experiment`

```mermaid
flowchart LR
    N["CreateSampler_names   Mixlab"]
    A["sampler_names · STRING"] -->|必填| N
    N -->|输出| Z["sampler_names · *"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `sampler_names` | `STRING` | 文本 |
| 输出 1 | `sampler_names` | `*` | 列表 |

<a name="node-12"></a>

### CreateSeedNode ♾️Mixlab

工作流标识 `Seed_`　·　菜单 `♾️Mixlab/Experiment`

```mermaid
flowchart LR
    N["CreateSeedNode   Mixlab"]
    A["seed · INT"] -->|必填| N
    N -->|输出| Z["seed · INT"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `seed` | `INT` | 整数 |
| 输出 1 | `seed` | `INT` | 整数 |

可作为工作流执行终点。

<a name="node-13"></a>

### LoraName ♾️Mixlab

工作流标识 `LoraNames_`　·　菜单 `♾️Mixlab/Experiment`

```mermaid
flowchart LR
    N["LoraName   Mixlab"]
    A["lora_names · STRING"] -->|必填| N
    N -->|输出| Z["lora_names · *<br/>prompt · STRING"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `lora_names` | `STRING` | 文本 |
| 输出 1 | `lora_names` | `*` | 列表 |
| 输出 2 | `prompt` | `STRING` | 列表 |

<a name="node-14"></a>

### ChatGPT &amp; Local LLM ♾️Mixlab

工作流标识 `ChatGPTOpenAI`　·　菜单 `♾️Mixlab/GPT`

```mermaid
flowchart LR
    N["ChatGPT   Local LLM   Mixlab"]
    A["prompt · STRING<br/>system_content · STRING<br/>model · COMBO<br/>seed · INT<br/>另有 2 项"] -->|必填| N
    B["api_key · STRING<br/>custom_model_name · STRING<br/>custom_api_url · STRING"] -->|可选| N
    N -->|输出| Z["text · STRING<br/>messages · STRING<br/>session_history · STRING"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style B fill:#fef3c7,stroke:#d97706,color:#78350f
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `prompt` | `STRING` | 文本 |
| 必填 | `system_content` | `STRING` | 文本 |
| 必填 | `model` | `COMBO` | 下拉选项 |
| 必填 | `seed` | `INT` | 整数 |
| 必填 | `context_size` | `INT` | 0 ～ 30 |
| 必填 | `api_url` | `COMBO` | 下拉选项 |
| 可选 | `api_key` | `STRING` | 接线输入 |
| 可选 | `custom_model_name` | `STRING` | 接线输入 |
| 可选 | `custom_api_url` | `STRING` | 接线输入 |
| 输出 1 | `text` | `STRING` | 文本 |
| 输出 2 | `messages` | `STRING` | 文本 |
| 输出 3 | `session_history` | `STRING` | 文本 |

<a name="node-15"></a>

### Json Repair

工作流标识 `JsonRepair`　·　菜单 `♾️Mixlab/GPT`

```mermaid
flowchart LR
    N["Json Repair"]
    A["json_string · STRING<br/>key · STRING"] -->|必填| N
    B["json_string2 · STRING"] -->|可选| N
    N -->|输出| Z["json_string · STRING<br/>value · STRING"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style B fill:#fef3c7,stroke:#d97706,color:#78350f
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `json_string` | `STRING` | 接线输入 |
| 必填 | `key` | `STRING` | 文本 |
| 可选 | `json_string2` | `STRING` | 接线输入 |
| 输出 1 | `json_string` | `STRING` | 文本 |
| 输出 2 | `value` | `STRING` | 文本 |

<a name="node-16"></a>

### LLM Siliconflow ♾️Mixlab

工作流标识 `SiliconflowLLM`　·　菜单 `♾️Mixlab/GPT`

```mermaid
flowchart LR
    N["LLM Siliconflow   Mixlab"]
    A["api_key · STRING<br/>prompt · STRING<br/>system_content · STRING<br/>model · COMBO<br/>另有 3 项"] -->|必填| N
    B["custom_model_name · STRING"] -->|可选| N
    N -->|输出| Z["text · STRING<br/>messages · STRING<br/>session_history · STRING"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style B fill:#fef3c7,stroke:#d97706,color:#78350f
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `api_key` | `STRING` | 接线输入 |
| 必填 | `prompt` | `STRING` | 文本 |
| 必填 | `system_content` | `STRING` | 文本 |
| 必填 | `model` | `COMBO` | 下拉选项 |
| 必填 | `seed` | `INT` | 整数 |
| 必填 | `context_size` | `INT` | 0 ～ 30 |
| 必填 | `max_tokens` | `INT` | 512 ～ 200000 |
| 可选 | `custom_model_name` | `STRING` | 接线输入 |
| 输出 1 | `text` | `STRING` | 文本 |
| 输出 2 | `messages` | `STRING` | 文本 |
| 输出 3 | `session_history` | `STRING` | 文本 |

<a name="node-17"></a>

### SimulateDevDesignDiscussions ♾️Mixlab Podcast

工作流标识 `SimulateDevDesignDiscussions`　·　菜单 `♾️Mixlab/GPT`

```mermaid
flowchart LR
    N["SimulateDevDesignDiscussions   Mixlab Podcast"]
    A["subject · STRING<br/>model · COMBO<br/>api_url · COMBO"] -->|必填| N
    B["api_key · STRING<br/>custom_model_name · STRING<br/>custom_api_url · STRING"] -->|可选| N
    N -->|输出| Z["text · STRING"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style B fill:#fef3c7,stroke:#d97706,color:#78350f
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `subject` | `STRING` | 文本 |
| 必填 | `model` | `COMBO` | 下拉选项 |
| 必填 | `api_url` | `COMBO` | 下拉选项 |
| 可选 | `api_key` | `STRING` | 接线输入 |
| 可选 | `custom_model_name` | `STRING` | 接线输入 |
| 可选 | `custom_api_url` | `STRING` | 接线输入 |
| 输出 1 | `text` | `STRING` | 文本 |

<a name="node-18"></a>

### Enhance Image ♾️Mixlab

工作流标识 `EnhanceImage`　·　菜单 `♾️Mixlab/Image`

```mermaid
flowchart LR
    N["Enhance Image   Mixlab"]
    A["image · IMAGE<br/>contrast · FLOAT"] -->|必填| N
    N -->|输出| Z["IMAGE"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `image` | `IMAGE` | 图像批次 |
| 必填 | `contrast` | `FLOAT` | 0 ～ 10 |
| 输出 1 | `IMAGE` | `IMAGE` | 列表 |

<a name="node-19"></a>

### Get Image Size ♾️Mixlab

工作流标识 `GetImageSize_`　·　菜单 `♾️Mixlab/Image`

```mermaid
flowchart LR
    N["Get Image Size   Mixlab"]
    A["image · IMAGE"] -->|必填| N
    B["min_width · INT"] -->|可选| N
    N -->|输出| Z["width · INT<br/>height · INT<br/>min_width · INT<br/>min_height · INT"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style B fill:#fef3c7,stroke:#d97706,color:#78350f
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `image` | `IMAGE` | 图像批次 |
| 可选 | `min_width` | `INT` | 1 ～ 2048 |
| 输出 1 | `width` | `INT` | 整数 |
| 输出 2 | `height` | `INT` | 整数 |
| 输出 3 | `min_width` | `INT` | 整数 |
| 输出 4 | `min_height` | `INT` | 整数 |

<a name="node-20"></a>

### GradientImage ♾️Mixlab

工作流标识 `GradientImage`　·　菜单 `♾️Mixlab/Image`

```mermaid
flowchart LR
    N["GradientImage   Mixlab"]
    A["width · INT<br/>height · INT<br/>start_color_hex · STRING<br/>end_color_hex · STRING"] -->|必填| N
    N -->|输出| Z["IMAGE<br/>MASK"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `width` | `INT` | 1 ～ 8192 |
| 必填 | `height` | `INT` | 1 ～ 8192 |
| 必填 | `start_color_hex` | `STRING` | 文本 |
| 必填 | `end_color_hex` | `STRING` | 文本 |
| 输出 1 | `IMAGE` | `IMAGE` | 图像批次 |
| 输出 2 | `MASK` | `MASK` | 遮罩 |

[返回节点索引](../README.md#catalog)　·　[上一页](ports-01.md)　·　[下一页](ports-03.md)
