# comfyui-mixlab-nodes · 接线图册

[返回节点索引](../README.md#catalog)　·　[上一页](ports-06.md)　·　[下一页](ports-08.md)

| 节点接线图 | 工作流 class_type | 必填 / 可选 | 输出类型 |
|:---|:---|---:|:---|
| [Smooth Mask ♾️Mixlab](#node-61) | `SmoothMask` | 2 / 0 | `MASK` |
| [Splitting a long image into sections](#node-62) | `SplitLongMask` | 2 / 0 | `MASK` |
| [Comparing Two Frames ♾️Mixlab](#node-63) | `ComparingTwoFrames_` | 2 / 0 | 执行终点 |
| [Create Json](#node-64) | `CreateJsonNode` | 3 / 1 | `STRING` |
| [Output Prompt and Image ♾️Mixlab](#node-65) | `PromptImage` | 3 / 0 | `STRING` |
| [Save Image Output ♾️Mixlab](#node-66) | `SaveImageAndMetadata_` | 3 / 0 | 执行终点 |
| [Save Image To Local ♾️Mixlab](#node-67) | `SaveImageToLocal` | 2 / 0 | 执行终点 |
| [Clip Interrogator ♾️Mixlab](#node-68) | `ClipInterrogator` | 3 / 0 | `STRING` |
| [Embedding Prompt ♾️Mixlab](#node-69) | `EmbeddingPrompt` | 2 / 0 | `STRING` |
| [GLIGEN TextBox Apply ♾️Mixlab](#node-70) | `GLIGENTextBoxApply_Advanced` | 8 / 1 | `CONDITIONING` · `STRING` |

<a name="node-61"></a>

### Smooth Mask ♾️Mixlab

工作流标识 `SmoothMask`　·　菜单 `♾️Mixlab/Mask`

```mermaid
flowchart LR
    N["Smooth Mask   Mixlab"]
    A["mask · MASK<br/>smoothness · INT"] -->|必填| N
    N -->|输出| Z["MASK"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `mask` | `MASK` | 遮罩 |
| 必填 | `smoothness` | `INT` | 0 ～ 150 |
| 输出 1 | `MASK` | `MASK` | 遮罩 |

<a name="node-62"></a>

### Splitting a long image into sections

工作流标识 `SplitLongMask`　·　菜单 `♾️Mixlab/Mask`

```mermaid
flowchart LR
    N["Splitting a long image into sections"]
    A["long_mask · MASK<br/>count · INT"] -->|必填| N
    N -->|输出| Z["MASK"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `long_mask` | `MASK` | 遮罩 |
| 必填 | `count` | `INT` | 1 ～ 1024 |
| 输出 1 | `MASK` | `MASK` | 列表 |

<a name="node-63"></a>

### Comparing Two Frames ♾️Mixlab

工作流标识 `ComparingTwoFrames_`　·　菜单 `♾️Mixlab/Output`

```mermaid
flowchart LR
    N["Comparing Two Frames   Mixlab"]
    A["before_image · IMAGE<br/>after_image · IMAGE"] -->|必填| N
    N --> Z["执行终点"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `before_image` | `IMAGE` | 图像批次 |
| 必填 | `after_image` | `IMAGE` | 图像批次 |

可作为工作流执行终点。

<a name="node-64"></a>

### Create Json

工作流标识 `CreateJsonNode`　·　菜单 `♾️Mixlab/Output`

```mermaid
flowchart LR
    N["Create Json"]
    A["key · STRING<br/>value · *<br/>save · BOOLEAN"] -->|必填| N
    B["json_str · STRING"] -->|可选| N
    N -->|输出| Z["json_str · STRING"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style B fill:#fef3c7,stroke:#d97706,color:#78350f
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `key` | `STRING` | 文本 |
| 必填 | `value` | `*` | 通配类型 |
| 必填 | `save` | `BOOLEAN` | 布尔值 |
| 可选 | `json_str` | `STRING` | 接线输入 |
| 输出 1 | `json_str` | `STRING` | 文本 |

可作为工作流执行终点。

<a name="node-65"></a>

### Output Prompt and Image ♾️Mixlab

工作流标识 `PromptImage`　·　菜单 `♾️Mixlab/Output`

```mermaid
flowchart LR
    N["Output Prompt and Image   Mixlab"]
    A["prompts · STRING<br/>images · IMAGE<br/>save_to_image · COMBO"] -->|必填| N
    N -->|输出| Z["json_str · STRING"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `prompts` | `STRING` | 文本 |
| 必填 | `images` | `IMAGE` | 图像批次 |
| 必填 | `save_to_image` | `COMBO` | 下拉选项 |
| 输出 1 | `json_str` | `STRING` | 文本 |

可作为工作流执行终点。

<a name="node-66"></a>

### Save Image Output ♾️Mixlab

工作流标识 `SaveImageAndMetadata_`　·　菜单 `♾️Mixlab/Output`

```mermaid
flowchart LR
    N["Save Image Output   Mixlab"]
    A["images · IMAGE<br/>filename_prefix · STRING<br/>metadata · COMBO"] -->|必填| N
    N --> Z["执行终点"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `images` | `IMAGE` | 图像批次 |
| 必填 | `filename_prefix` | `STRING` | 文本 |
| 必填 | `metadata` | `COMBO` | 下拉选项 |

可作为工作流执行终点。

<a name="node-67"></a>

### Save Image To Local ♾️Mixlab

工作流标识 `SaveImageToLocal`　·　菜单 `♾️Mixlab/Output`

```mermaid
flowchart LR
    N["Save Image To Local   Mixlab"]
    A["images · IMAGE<br/>file_path · STRING"] -->|必填| N
    N --> Z["执行终点"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `images` | `IMAGE` | 图像批次 |
| 必填 | `file_path` | `STRING` | 文本 |

可作为工作流执行终点。

<a name="node-68"></a>

### Clip Interrogator ♾️Mixlab

工作流标识 `ClipInterrogator`　·　菜单 `♾️Mixlab/Prompt`

```mermaid
flowchart LR
    N["Clip Interrogator   Mixlab"]
    A["image · IMAGE<br/>prompt_mode · COMBO<br/>image_analysis · COMBO"] -->|必填| N
    N -->|输出| Z["prompt · STRING<br/>random_samples · STRING"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `image` | `IMAGE` | 图像批次 |
| 必填 | `prompt_mode` | `COMBO` | 下拉选项 |
| 必填 | `image_analysis` | `COMBO` | 下拉选项 |
| 输出 1 | `prompt` | `STRING` | 列表 |
| 输出 2 | `random_samples` | `STRING` | 列表 |

可作为工作流执行终点。

<a name="node-69"></a>

### Embedding Prompt ♾️Mixlab

工作流标识 `EmbeddingPrompt`　·　菜单 `♾️Mixlab/Prompt`

```mermaid
flowchart LR
    N["Embedding Prompt   Mixlab"]
    A["embedding · COMBO<br/>weight · FLOAT"] -->|必填| N
    N -->|输出| Z["STRING"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `embedding` | `COMBO` | 下拉选项 |
| 必填 | `weight` | `FLOAT` | -2 ～ 2 |
| 输出 1 | `STRING` | `STRING` | 文本 |

<a name="node-70"></a>

### GLIGEN TextBox Apply ♾️Mixlab

工作流标识 `GLIGENTextBoxApply_Advanced`　·　菜单 `♾️Mixlab/Prompt`

```mermaid
flowchart LR
    N["GLIGEN TextBox Apply   Mixlab"]
    A["conditioning · CONDITIONING<br/>clip · CLIP<br/>gligen_textbox_model · GLIGEN<br/>grids · _GRID<br/>另有 4 项"] -->|必填| N
    B["seed · *"] -->|可选| N
    N -->|输出| Z["CONDITIONING<br/>label · STRING"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style B fill:#fef3c7,stroke:#d97706,color:#78350f
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `conditioning` | `CONDITIONING` | 条件数据 |
| 必填 | `clip` | `CLIP` | 文本编码器 |
| 必填 | `gligen_textbox_model` | `GLIGEN` | — |
| 必填 | `grids` | `_GRID` | — |
| 必填 | `labels` | `STRING` | 接线输入 |
| 必填 | `index` | `INT` | -1 ～ 300 |
| 必填 | `max_size` | `INT` | 1 ～ 300 |
| 必填 | `random_shuffle` | `COMBO` | 下拉选项 |
| 可选 | `seed` | `*` | 通配类型 |
| 输出 1 | `CONDITIONING` | `CONDITIONING` | 条件数据 |
| 输出 2 | `label` | `STRING` | 文本 |

[返回节点索引](../README.md#catalog)　·　[上一页](ports-06.md)　·　[下一页](ports-08.md)
