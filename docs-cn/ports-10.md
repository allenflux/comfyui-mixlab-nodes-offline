# comfyui-mixlab-nodes · 接线图册

[返回节点索引](../README.md#catalog)　·　[上一页](ports-09.md)

| 节点接线图 | 工作流 class_type | 必填 / 可选 | 输出类型 |
|:---|:---|---:|:---|
| [Create Incrementing Number List ♾️Mixlab](#node-91) | `IncrementingListNode_` | 4 / 1 | `INT` · `FLOAT` |
| [Kling Video Generation @fal](#node-92) | `VideoGenKlingNode` | 5 / 1 | `STRING` |
| [Load Video from URL](#node-93) | `LoadVideoFromURL` | 8 / 0 | `IMAGE` · `INT` · `VHS_VIDEOINFO` |
| [Luma Dream Machine @fal](#node-94) | `VideoGenLumaDreamMachineNode` | 3 / 2 | `STRING` |
| [MaskList Replace ♾️Mixlab](#node-95) | `MaskListReplace_` | 5 / 0 | `MASK` |
| [Runway Gen3 Image-to-Video @fal](#node-96) | `VideoGenRunwayGen3Node` | 5 / 0 | `STRING` |

<a name="node-91"></a>

### Create Incrementing Number List ♾️Mixlab

工作流标识 `IncrementingListNode_`　·　菜单 `♾️Mixlab/Video`

```mermaid
flowchart LR
    N["Create Incrementing Number List   Mixlab"]
    A["min_value · FLOAT<br/>max_value · FLOAT<br/>step · FLOAT<br/>count · INT"] -->|必填| N
    B["seed · INT"] -->|可选| N
    N -->|输出| Z["int_list · INT<br/>float_list · FLOAT"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style B fill:#fef3c7,stroke:#d97706,color:#78350f
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `min_value` | `FLOAT` | 浮点数 |
| 必填 | `max_value` | `FLOAT` | 浮点数 |
| 必填 | `step` | `FLOAT` | 浮点数 |
| 必填 | `count` | `INT` | 整数 |
| 可选 | `seed` | `INT` | -1 ～ 1000000 |
| 输出 1 | `int_list` | `INT` | 列表 |
| 输出 2 | `float_list` | `FLOAT` | 列表 |

<a name="node-92"></a>

### Kling Video Generation @fal

工作流标识 `VideoGenKlingNode`　·　菜单 `♾️Mixlab/Video`

```mermaid
flowchart LR
    N["Kling Video Generation  fal"]
    A["prompt · STRING<br/>duration · COMBO<br/>aspect_ratio · COMBO<br/>mode · COMBO<br/>另有 1 项"] -->|必填| N
    B["image · IMAGE"] -->|可选| N
    N -->|输出| Z["STRING"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style B fill:#fef3c7,stroke:#d97706,color:#78350f
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `prompt` | `STRING` | 文本 |
| 必填 | `duration` | `COMBO` | 下拉选项 |
| 必填 | `aspect_ratio` | `COMBO` | 下拉选项 |
| 必填 | `mode` | `COMBO` | `standard` / `pro` |
| 必填 | `fal_key` | `STRING` | 接线输入 |
| 可选 | `image` | `IMAGE` | 图像批次 |
| 输出 1 | `STRING` | `STRING` | 文本 |

<a name="node-93"></a>

### Load Video from URL

工作流标识 `LoadVideoFromURL`　·　菜单 `♾️Mixlab/Video`

```mermaid
flowchart LR
    N["Load Video from URL"]
    A["url · STRING<br/>force_rate · INT<br/>force_size · COMBO<br/>custom_width · INT<br/>另有 4 项"] -->|必填| N
    N -->|输出| Z["frames · IMAGE<br/>frame_count · INT<br/>video_info · VHS_VIDEOINFO"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `url` | `STRING` | 文本 |
| 必填 | `force_rate` | `INT` | 0 ～ 60 |
| 必填 | `force_size` | `COMBO` | 下拉选项 |
| 必填 | `custom_width` | `INT` | 0 ～ 8192 |
| 必填 | `custom_height` | `INT` | 0 ～ 8192 |
| 必填 | `frame_load_cap` | `INT` | 0 ～ 1000000 |
| 必填 | `skip_first_frames` | `INT` | 0 ～ 1000000 |
| 必填 | `select_every_nth` | `INT` | 1 ～ 1000000 |
| 输出 1 | `frames` | `IMAGE` | 图像批次 |
| 输出 2 | `frame_count` | `INT` | 整数 |
| 输出 3 | `video_info` | `VHS_VIDEOINFO` | — |

<a name="node-94"></a>

### Luma Dream Machine @fal

工作流标识 `VideoGenLumaDreamMachineNode`　·　菜单 `♾️Mixlab/Video`

```mermaid
flowchart LR
    N["Luma Dream Machine  fal"]
    A["prompt · STRING<br/>aspect_ratio · COMBO<br/>fal_key · STRING"] -->|必填| N
    B["image · IMAGE<br/>loop · BOOLEAN"] -->|可选| N
    N -->|输出| Z["STRING"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style B fill:#fef3c7,stroke:#d97706,color:#78350f
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `prompt` | `STRING` | 文本 |
| 必填 | `aspect_ratio` | `COMBO` | 下拉选项 |
| 必填 | `fal_key` | `STRING` | 接线输入 |
| 可选 | `image` | `IMAGE` | 图像批次 |
| 可选 | `loop` | `BOOLEAN` | 布尔值 |
| 输出 1 | `STRING` | `STRING` | 文本 |

<a name="node-95"></a>

### MaskList Replace ♾️Mixlab

工作流标识 `MaskListReplace_`　·　菜单 `♾️Mixlab/Video`

```mermaid
flowchart LR
    N["MaskList Replace   Mixlab"]
    A["masks · MASK<br/>mask_replace · MASK<br/>start_index · INT<br/>end_index · INT<br/>另有 1 项"] -->|必填| N
    N -->|输出| Z["MASK"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `masks` | `MASK` | 遮罩 |
| 必填 | `mask_replace` | `MASK` | 遮罩 |
| 必填 | `start_index` | `INT` | 整数 |
| 必填 | `end_index` | `INT` | 整数 |
| 必填 | `invert` | `BOOLEAN` | 布尔值 |
| 输出 1 | `MASK` | `MASK` | 列表 |

<a name="node-96"></a>

### Runway Gen3 Image-to-Video @fal

工作流标识 `VideoGenRunwayGen3Node`　·　菜单 `♾️Mixlab/Video`

```mermaid
flowchart LR
    N["Runway Gen3 Image-to-Video  fal"]
    A["prompt · STRING<br/>image · IMAGE<br/>duration · COMBO<br/>aspect_ratio · COMBO<br/>另有 1 项"] -->|必填| N
    N -->|输出| Z["STRING"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `prompt` | `STRING` | 文本 |
| 必填 | `image` | `IMAGE` | 图像批次 |
| 必填 | `duration` | `COMBO` | 下拉选项 |
| 必填 | `aspect_ratio` | `COMBO` | 下拉选项 |
| 必填 | `fal_key` | `STRING` | 接线输入 |
| 输出 1 | `STRING` | `STRING` | 文本 |

[返回节点索引](../README.md#catalog)　·　[上一页](ports-09.md)
