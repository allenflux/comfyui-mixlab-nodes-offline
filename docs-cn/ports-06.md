# comfyui-mixlab-nodes · 接线图册

[返回节点索引](../README.md#catalog)　·　[上一页](ports-05.md)　·　[下一页](ports-07.md)

| 节点接线图 | 工作流 class_type | 必填 / 可选 | 输出类型 |
|:---|:---|---:|:---|
| [Show Layer ♾️Mixlab](#node-51) | `ShowLayer` | 7 / 1 | 无输出端口 |
| [Split Image ♾️Mixlab](#node-52) | `SplitImage` | 3 / 0 | `_GRID` · `MASK` |
| [Area To Mask ♾️Mixlab](#node-53) | `AreaToMask` | 1 / 0 | `MASK` |
| [Edit Mask ♾️Mixlab](#node-54) | `EditMask` | 1 / 1 | `IMAGE` · `MASK` |
| [Face To Mask ♾️Mixlab](#node-55) | `FaceToMask` | 1 / 0 | `MASK` |
| [Feathered Mask ♾️Mixlab](#node-56) | `FeatheredMask` | 3 / 0 | `MASK` |
| [MaskList to Mask ♾️Mixlab](#node-57) | `MaskListMerge_` | 1 / 0 | `MASK` |
| [Outline Mask ♾️Mixlab](#node-58) | `OutlineMask` | 3 / 0 | `MASK` |
| [Preview Mask ♾️Mixlab](#node-59) | `PreviewMask_` | 1 / 0 | 执行终点 |
| [Remove Background ♾️Mixlab](#node-60) | `RembgNode_Mix` | 2 / 0 | `MASK` · `IMAGE` · `RGBA` |

<a name="node-51"></a>

### Show Layer ♾️Mixlab

工作流标识 `ShowLayer`　·　菜单 `♾️Mixlab/Layer`

```mermaid
flowchart LR
    N["Show Layer   Mixlab"]
    A["edit · EDIT<br/>x · INT<br/>y · INT<br/>width · INT<br/>另有 3 项"] -->|必填| N
    B["layers · LAYER"] -->|可选| N
    N --> Z["无数据输出端口"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style B fill:#fef3c7,stroke:#d97706,color:#78350f
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `edit` | `EDIT` | — |
| 必填 | `x` | `INT` | -100 ～ 8192 |
| 必填 | `y` | `INT` | 0 ～ 8192 |
| 必填 | `width` | `INT` | 1 ～ 8192 |
| 必填 | `height` | `INT` | 1 ～ 8192 |
| 必填 | `z_index` | `INT` | 0 ～ 100 |
| 必填 | `scale_option` | `COMBO` | 下拉选项 |
| 可选 | `layers` | `LAYER` | — |

<a name="node-52"></a>

### Split Image ♾️Mixlab

工作流标识 `SplitImage`　·　菜单 `♾️Mixlab/Layer`

```mermaid
flowchart LR
    N["Split Image   Mixlab"]
    A["image · IMAGE<br/>num · INT<br/>seed · INT"] -->|必填| N
    N -->|输出| Z["grids · _GRID<br/>grid · _GRID<br/>mask · MASK"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `image` | `IMAGE` | 图像批次 |
| 必填 | `num` | `INT` | 1 ～ 500 |
| 必填 | `seed` | `INT` | 1 ～ 500 |
| 输出 1 | `grids` | `_GRID` | — |
| 输出 2 | `grid` | `_GRID` | — |
| 输出 3 | `mask` | `MASK` | 遮罩 |

<a name="node-53"></a>

### Area To Mask ♾️Mixlab

工作流标识 `AreaToMask`　·　菜单 `♾️Mixlab/Mask`

```mermaid
flowchart LR
    N["Area To Mask   Mixlab"]
    A["RGBA"] -->|必填| N
    N -->|输出| Z["MASK"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `RGBA` | `RGBA` | — |
| 输出 1 | `MASK` | `MASK` | 遮罩 |

<a name="node-54"></a>

### Edit Mask ♾️Mixlab

工作流标识 `EditMask`　·　菜单 `♾️Mixlab/Mask`

```mermaid
flowchart LR
    N["Edit Mask   Mixlab"]
    A["image · IMAGE"] -->|必填| N
    B["image_update · IMAGE_FILE"] -->|可选| N
    N -->|输出| Z["image · IMAGE<br/>mask · MASK"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style B fill:#fef3c7,stroke:#d97706,color:#78350f
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `image` | `IMAGE` | 图像批次 |
| 可选 | `image_update` | `IMAGE_FILE` | — |
| 输出 1 | `image` | `IMAGE` | 图像批次 |
| 输出 2 | `mask` | `MASK` | 遮罩 |

可作为工作流执行终点。

<a name="node-55"></a>

### Face To Mask ♾️Mixlab

工作流标识 `FaceToMask`　·　菜单 `♾️Mixlab/Mask`

```mermaid
flowchart LR
    N["Face To Mask   Mixlab"]
    A["image · IMAGE"] -->|必填| N
    N -->|输出| Z["MASK"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `image` | `IMAGE` | 图像批次 |
| 输出 1 | `MASK` | `MASK` | 遮罩 |

<a name="node-56"></a>

### Feathered Mask ♾️Mixlab

工作流标识 `FeatheredMask`　·　菜单 `♾️Mixlab/Mask`

```mermaid
flowchart LR
    N["Feathered Mask   Mixlab"]
    A["mask · MASK<br/>start_offset · INT<br/>feathering_weight · FLOAT"] -->|必填| N
    N -->|输出| Z["MASK"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `mask` | `MASK` | 遮罩 |
| 必填 | `start_offset` | `INT` | -150 ～ 150 |
| 必填 | `feathering_weight` | `FLOAT` | 0.0 ～ 1 |
| 输出 1 | `MASK` | `MASK` | 列表 |

<a name="node-57"></a>

### MaskList to Mask ♾️Mixlab

工作流标识 `MaskListMerge_`　·　菜单 `♾️Mixlab/Mask`

```mermaid
flowchart LR
    N["MaskList to Mask   Mixlab"]
    A["masks · MASK"] -->|必填| N
    N -->|输出| Z["MASK"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `masks` | `MASK` | 遮罩 |
| 输出 1 | `MASK` | `MASK` | 遮罩 |

<a name="node-58"></a>

### Outline Mask ♾️Mixlab

工作流标识 `OutlineMask`　·　菜单 `♾️Mixlab/Mask`

```mermaid
flowchart LR
    N["Outline Mask   Mixlab"]
    A["mask · MASK<br/>outline_width · INT<br/>tapered_corners · BOOLEAN"] -->|必填| N
    N -->|输出| Z["MASK"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `mask` | `MASK` | 遮罩 |
| 必填 | `outline_width` | `INT` | 1 ～ 16384 |
| 必填 | `tapered_corners` | `BOOLEAN` | 布尔值 |
| 输出 1 | `MASK` | `MASK` | 遮罩 |

<a name="node-59"></a>

### Preview Mask ♾️Mixlab

工作流标识 `PreviewMask_`　·　菜单 `♾️Mixlab/Mask`

```mermaid
flowchart LR
    N["Preview Mask   Mixlab"]
    A["mask · MASK"] -->|必填| N
    N --> Z["执行终点"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `mask` | `MASK` | 遮罩 |

可作为工作流执行终点。

<a name="node-60"></a>

### Remove Background ♾️Mixlab

工作流标识 `RembgNode_Mix`　·　菜单 `♾️Mixlab/Mask`

```mermaid
flowchart LR
    N["Remove Background   Mixlab"]
    A["image · IMAGE<br/>model_name · COMBO"] -->|必填| N
    N -->|输出| Z["masks · MASK<br/>images · IMAGE<br/>RGBAs · RGBA"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `image` | `IMAGE` | 图像批次 |
| 必填 | `model_name` | `COMBO` | 下拉选项 |
| 输出 1 | `masks` | `MASK` | 列表 |
| 输出 2 | `images` | `IMAGE` | 列表 |
| 输出 3 | `RGBAs` | `RGBA` | 列表 |

可作为工作流执行终点。

[返回节点索引](../README.md#catalog)　·　[上一页](ports-05.md)　·　[下一页](ports-07.md)
