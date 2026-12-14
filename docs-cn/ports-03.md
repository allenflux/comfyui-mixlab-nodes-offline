# comfyui-mixlab-nodes · 接线图册

[返回节点索引](../README.md#catalog)　·　[上一页](ports-02.md)　·　[下一页](ports-04.md)

| 节点接线图 | 工作流 class_type | 必填 / 可选 | 输出类型 |
|:---|:---|---:|:---|
| [Image Batch To List ♾️Mixlab](#node-21) | `ImageBatchToList_` | 1 / 0 | `IMAGE` |
| [Image List To Batch ♾️Mixlab](#node-22) | `ImageListToBatch_` | 1 / 0 | `IMAGE` |
| [ImageCropByAlpha ♾️Mixlab](#node-23) | `ImageCropByAlpha` | 2 / 0 | `IMAGE` · `MASK` · `INT` |
| [LaMaInpainting ♾️Mixlab](#node-24) | `LaMaInpainting` | 2 / 0 | `IMAGE` |
| [Load Images From Path ♾️Mixlab](#node-25) | `LoadImagesFromPath` | 1 / 7 | `IMAGE` · `MASK` · `STRING` |
| [Load Images From URL ♾️Mixlab](#node-26) | `LoadImagesFromURL` | 1 / 1 | `IMAGE` · `MASK` |
| [Load Images(base64) ♾️Mixlab](#node-27) | `LoadImagesToBatch` | 1 / 0 | `IMAGE` |
| [MiniCPM VQA Simple](#node-28) | `MiniCPM_VQA_Simple` | 6 / 0 | `STRING` |
| [MirroredImage ♾️Mixlab](#node-29) | `MirroredImage` | 1 / 0 | `IMAGE` |
| [NoiseImage ♾️Mixlab](#node-30) | `NoiseImage` | 4 / 0 | `IMAGE` |

<a name="node-21"></a>

### Image Batch To List ♾️Mixlab

工作流标识 `ImageBatchToList_`　·　菜单 `♾️Mixlab/Image`

```mermaid
flowchart LR
    N["Image Batch To List   Mixlab"]
    A["image_batch · IMAGE"] -->|必填| N
    N -->|输出| Z["image_list · IMAGE"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `image_batch` | `IMAGE` | 图像批次 |
| 输出 1 | `image_list` | `IMAGE` | 列表 |

<a name="node-22"></a>

### Image List To Batch ♾️Mixlab

工作流标识 `ImageListToBatch_`　·　菜单 `♾️Mixlab/Image`

```mermaid
flowchart LR
    N["Image List To Batch   Mixlab"]
    A["images · IMAGE"] -->|必填| N
    N -->|输出| Z["IMAGE"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `images` | `IMAGE` | 图像批次 |
| 输出 1 | `IMAGE` | `IMAGE` | 图像批次 |

<a name="node-23"></a>

### ImageCropByAlpha ♾️Mixlab

工作流标识 `ImageCropByAlpha`　·　菜单 `♾️Mixlab/Image`

```mermaid
flowchart LR
    N["ImageCropByAlpha   Mixlab"]
    A["image · IMAGE<br/>RGBA"] -->|必填| N
    N -->|输出| Z["IMAGE<br/>MASK<br/>AREA_MASK · MASK<br/>x · INT<br/>另有 3 项"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `image` | `IMAGE` | 图像批次 |
| 必填 | `RGBA` | `RGBA` | — |
| 输出 1 | `IMAGE` | `IMAGE` | 列表 |
| 输出 2 | `MASK` | `MASK` | 列表 |
| 输出 3 | `AREA_MASK` | `MASK` | 列表 |
| 输出 4 | `x` | `INT` | 列表 |
| 输出 5 | `y` | `INT` | 列表 |
| 输出 6 | `width` | `INT` | 列表 |
| 输出 7 | `height` | `INT` | 列表 |

<a name="node-24"></a>

### LaMaInpainting ♾️Mixlab

工作流标识 `LaMaInpainting`　·　菜单 `♾️Mixlab/Image`

```mermaid
flowchart LR
    N["LaMaInpainting   Mixlab"]
    A["image · IMAGE<br/>mask · MASK"] -->|必填| N
    N -->|输出| Z["IMAGE"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `image` | `IMAGE` | 图像批次 |
| 必填 | `mask` | `MASK` | 遮罩 |
| 输出 1 | `IMAGE` | `IMAGE` | 列表 |

<a name="node-25"></a>

### Load Images From Path ♾️Mixlab

工作流标识 `LoadImagesFromPath`　·　菜单 `♾️Mixlab/Image`

```mermaid
flowchart LR
    N["Load Images From Path   Mixlab"]
    A["file_path · STRING"] -->|必填| N
    B["white_bg · COMBO<br/>sort_by · COMBO<br/>index_variable · INT<br/>watcher · COMBO<br/>另有 3 项"] -->|可选| N
    N -->|输出| Z["image list · IMAGE<br/>MASK<br/>prompt_for_FloatingVideo · STRING<br/>filepaths · STRING"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style B fill:#fef3c7,stroke:#d97706,color:#78350f
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `file_path` | `STRING` | 文本 |
| 可选 | `white_bg` | `COMBO` | 下拉选项 |
| 可选 | `sort_by` | `COMBO` | 下拉选项 |
| 可选 | `index_variable` | `INT` | -1 ～ 2048 |
| 可选 | `watcher` | `COMBO` | 下拉选项 |
| 可选 | `result` | `WATCHER` | — |
| 可选 | `prompt` | `PROMPT` | — |
| 可选 | `seed` | `*` | 通配类型 |
| 输出 1 | `image list` | `IMAGE` | 列表 |
| 输出 2 | `MASK` | `MASK` | 列表 |
| 输出 3 | `prompt_for_FloatingVideo` | `STRING` | 文本 |
| 输出 4 | `filepaths` | `STRING` | 列表 |

<a name="node-26"></a>

### Load Images From URL ♾️Mixlab

工作流标识 `LoadImagesFromURL`　·　菜单 `♾️Mixlab/Image`

```mermaid
flowchart LR
    N["Load Images From URL   Mixlab"]
    A["url · STRING"] -->|必填| N
    B["seed · *"] -->|可选| N
    N -->|输出| Z["images · IMAGE<br/>masks · MASK"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style B fill:#fef3c7,stroke:#d97706,color:#78350f
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `url` | `STRING` | 文本 |
| 可选 | `seed` | `*` | 通配类型 |
| 输出 1 | `images` | `IMAGE` | 列表 |
| 输出 2 | `masks` | `MASK` | 列表 |

<a name="node-27"></a>

### Load Images(base64) ♾️Mixlab

工作流标识 `LoadImagesToBatch`　·　菜单 `♾️Mixlab/Image`

```mermaid
flowchart LR
    N["Load Images(base64)   Mixlab"]
    A["images · IMAGEBASE64"] -->|必填| N
    N -->|输出| Z["IMAGE"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `images` | `IMAGEBASE64` | — |
| 输出 1 | `IMAGE` | `IMAGE` | 图像批次 |

<a name="node-28"></a>

### MiniCPM VQA Simple

工作流标识 `MiniCPM_VQA_Simple`　·　菜单 `♾️Mixlab/Image`

```mermaid
flowchart LR
    N["MiniCPM VQA Simple"]
    A["images · IMAGE<br/>text · STRING<br/>seed · INT<br/>extract_keywords · BOOLEAN<br/>另有 2 项"] -->|必填| N
    N -->|输出| Z["result · STRING<br/>keywords · STRING"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `images` | `IMAGE` | 图像批次 |
| 必填 | `text` | `STRING` | 文本 |
| 必填 | `seed` | `INT` | 整数 |
| 必填 | `extract_keywords` | `BOOLEAN` | 布尔值 |
| 必填 | `temperature` | `FLOAT` | 浮点数 |
| 必填 | `keep_model_loaded` | `BOOLEAN` | 布尔值 |
| 输出 1 | `result` | `STRING` | 文本 |
| 输出 2 | `keywords` | `STRING` | 文本 |

<a name="node-29"></a>

### MirroredImage ♾️Mixlab

工作流标识 `MirroredImage`　·　菜单 `♾️Mixlab/Image`

```mermaid
flowchart LR
    N["MirroredImage   Mixlab"]
    A["image · IMAGE"] -->|必填| N
    N -->|输出| Z["IMAGE"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `image` | `IMAGE` | 图像批次 |
| 输出 1 | `IMAGE` | `IMAGE` | 列表 |

<a name="node-30"></a>

### NoiseImage ♾️Mixlab

工作流标识 `NoiseImage`　·　菜单 `♾️Mixlab/Image`

```mermaid
flowchart LR
    N["NoiseImage   Mixlab"]
    A["width · INT<br/>height · INT<br/>noise_level · INT<br/>color_hex · STRING"] -->|必填| N
    N -->|输出| Z["IMAGE"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `width` | `INT` | 1 ～ 8192 |
| 必填 | `height` | `INT` | 1 ～ 8192 |
| 必填 | `noise_level` | `INT` | 0 ～ 8192 |
| 必填 | `color_hex` | `STRING` | 文本 |
| 输出 1 | `IMAGE` | `IMAGE` | 图像批次 |

[返回节点索引](../README.md#catalog)　·　[上一页](ports-02.md)　·　[下一页](ports-04.md)
