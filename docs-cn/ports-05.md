# comfyui-mixlab-nodes · 接线图册

[返回节点索引](../README.md#catalog)　·　[上一页](ports-04.md)　·　[下一页](ports-06.md)

| 节点接线图 | 工作流 class_type | 必填 / 可选 | 输出类型 |
|:---|:---|---:|:---|
| [Int Input ♾️Mixlab](#node-41) | `IntNumber` | 4 / 0 | `INT` |
| [LimitNumber Input ♾️Mixlab](#node-42) | `LimitNumber` | 3 / 0 | `*` |
| [P5 Input ♾️Mixlab for test](#node-43) | `P5Input` | 1 / 0 | `IMAGE` |
| [Text Input ♾️Mixlab](#node-44) | `TextInput_` | 1 / 0 | `STRING` |
| [Center Image ♾️Mixlab](#node-45) | `CenterImage` | 5 / 0 | `_GRID` · `MASK` |
| [Composite Images ♾️Mixlab](#node-46) | `CompositeImages_` | 3 / 3 | `IMAGE` |
| [Grid Display And Save ♾️Mixlab](#node-47) | `GridDisplayAndSave` | 4 / 0 | 执行终点 |
| [Grid Output ♾️Mixlab](#node-48) | `GridOutput` | 1 / 1 | `INT` · `MASK` |
| [Merge Layers ♾️Mixlab](#node-49) | `MergeLayers` | 2 / 1 | `IMAGE` · `MASK` |
| [New Layer ♾️Mixlab](#node-50) | `NewLayer` | 7 / 3 | `LAYER` |

<a name="node-41"></a>

### Int Input ♾️Mixlab

工作流标识 `IntNumber`　·　菜单 `♾️Mixlab/Input`

```mermaid
flowchart LR
    N["Int Input   Mixlab"]
    A["number · INT<br/>min_value · INT<br/>max_value · INT<br/>step · INT"] -->|必填| N
    N -->|输出| Z["INT"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `number` | `INT` | 整数 |
| 必填 | `min_value` | `INT` | 整数 |
| 必填 | `max_value` | `INT` | 整数 |
| 必填 | `step` | `INT` | 整数 |
| 输出 1 | `INT` | `INT` | 整数 |

<a name="node-42"></a>

### LimitNumber Input ♾️Mixlab

工作流标识 `LimitNumber`　·　菜单 `♾️Mixlab/Input`

```mermaid
flowchart LR
    N["LimitNumber Input   Mixlab"]
    A["number · *<br/>min_value · INT<br/>max_value · INT"] -->|必填| N
    N -->|输出| Z["number · *"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `number` | `*` | 通配类型 |
| 必填 | `min_value` | `INT` | 整数 |
| 必填 | `max_value` | `INT` | 整数 |
| 输出 1 | `number` | `*` | 通配类型 |

<a name="node-43"></a>

### P5 Input ♾️Mixlab for test

工作流标识 `P5Input`　·　菜单 `♾️Mixlab/Input`

```mermaid
flowchart LR
    N["P5 Input   Mixlab for test"]
    A["frames · IMAGEBASE64"] -->|必填| N
    N -->|输出| Z["frames · IMAGE"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `frames` | `IMAGEBASE64` | — |
| 输出 1 | `frames` | `IMAGE` | 图像批次 |

可作为工作流执行终点。

<a name="node-44"></a>

### Text Input ♾️Mixlab

工作流标识 `TextInput_`　·　菜单 `♾️Mixlab/Input`

```mermaid
flowchart LR
    N["Text Input   Mixlab"]
    A["text · STRING"] -->|必填| N
    N -->|输出| Z["STRING"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `text` | `STRING` | 文本 |
| 输出 1 | `STRING` | `STRING` | 文本 |

<a name="node-45"></a>

### Center Image ♾️Mixlab

工作流标识 `CenterImage`　·　菜单 `♾️Mixlab/Layer`

```mermaid
flowchart LR
    N["Center Image   Mixlab"]
    A["canvas · IMAGE<br/>left · INT<br/>top · INT<br/>right · INT<br/>另有 1 项"] -->|必填| N
    N -->|输出| Z["grid · _GRID<br/>mask · MASK"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `canvas` | `IMAGE` | 图像批次 |
| 必填 | `left` | `INT` | 0 ～ 5000 |
| 必填 | `top` | `INT` | 0 ～ 5000 |
| 必填 | `right` | `INT` | 0 ～ 5000 |
| 必填 | `bottom` | `INT` | 0 ～ 5000 |
| 输出 1 | `grid` | `_GRID` | — |
| 输出 2 | `mask` | `MASK` | 遮罩 |

<a name="node-46"></a>

### Composite Images ♾️Mixlab

工作流标识 `CompositeImages_`　·　菜单 `♾️Mixlab/Layer`

```mermaid
flowchart LR
    N["Composite Images   Mixlab"]
    A["foreground · *<br/>mask · MASK<br/>background · IMAGE"] -->|必填| N
    B["is_multiply_blend · BOOLEAN<br/>position · COMBO<br/>scale · FLOAT"] -->|可选| N
    N -->|输出| Z["IMAGE"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style B fill:#fef3c7,stroke:#d97706,color:#78350f
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `foreground` | `*` | 通配类型 |
| 必填 | `mask` | `MASK` | 遮罩 |
| 必填 | `background` | `IMAGE` | 图像批次 |
| 可选 | `is_multiply_blend` | `BOOLEAN` | 布尔值 |
| 可选 | `position` | `COMBO` | 下拉选项 |
| 可选 | `scale` | `FLOAT` | 0.01 ～ 1 |
| 输出 1 | `IMAGE` | `IMAGE` | 图像批次 |

<a name="node-47"></a>

### Grid Display And Save ♾️Mixlab

工作流标识 `GridDisplayAndSave`　·　菜单 `♾️Mixlab/Layer`

```mermaid
flowchart LR
    N["Grid Display And Save   Mixlab"]
    A["labels · STRING<br/>grids · _GRID<br/>image · IMAGE<br/>filename_prefix · STRING"] -->|必填| N
    N --> Z["执行终点"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `labels` | `STRING` | 接线输入 |
| 必填 | `grids` | `_GRID` | — |
| 必填 | `image` | `IMAGE` | 图像批次 |
| 必填 | `filename_prefix` | `STRING` | 文本 |

可作为工作流执行终点。

<a name="node-48"></a>

### Grid Output ♾️Mixlab

工作流标识 `GridOutput`　·　菜单 `♾️Mixlab/Layer`

```mermaid
flowchart LR
    N["Grid Output   Mixlab"]
    A["grid · _GRID"] -->|必填| N
    B["bg_image · IMAGE"] -->|可选| N
    N -->|输出| Z["x · INT<br/>y · INT<br/>width · INT<br/>height · INT<br/>另有 1 项"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style B fill:#fef3c7,stroke:#d97706,color:#78350f
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `grid` | `_GRID` | — |
| 可选 | `bg_image` | `IMAGE` | 图像批次 |
| 输出 1 | `x` | `INT` | 整数 |
| 输出 2 | `y` | `INT` | 整数 |
| 输出 3 | `width` | `INT` | 整数 |
| 输出 4 | `height` | `INT` | 整数 |
| 输出 5 | `mask` | `MASK` | 遮罩 |

<a name="node-49"></a>

### Merge Layers ♾️Mixlab

工作流标识 `MergeLayers`　·　菜单 `♾️Mixlab/Layer`

```mermaid
flowchart LR
    N["Merge Layers   Mixlab"]
    A["layers · LAYER<br/>images · IMAGE"] -->|必填| N
    B["is_multiply_blend · BOOLEAN"] -->|可选| N
    N -->|输出| Z["IMAGE<br/>MASK"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style B fill:#fef3c7,stroke:#d97706,color:#78350f
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `layers` | `LAYER` | — |
| 必填 | `images` | `IMAGE` | 图像批次 |
| 可选 | `is_multiply_blend` | `BOOLEAN` | 布尔值 |
| 输出 1 | `IMAGE` | `IMAGE` | 图像批次 |
| 输出 2 | `MASK` | `MASK` | 遮罩 |

<a name="node-50"></a>

### New Layer ♾️Mixlab

工作流标识 `NewLayer`　·　菜单 `♾️Mixlab/Layer`

```mermaid
flowchart LR
    N["New Layer   Mixlab"]
    A["x · INT<br/>y · INT<br/>width · INT<br/>height · INT<br/>另有 3 项"] -->|必填| N
    B["mask · MASK<br/>layers · LAYER<br/>canvas · IMAGE"] -->|可选| N
    N -->|输出| Z["layers · LAYER"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style B fill:#fef3c7,stroke:#d97706,color:#78350f
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `x` | `INT` | -1024 ～ 8192 |
| 必填 | `y` | `INT` | -1024 ～ 8192 |
| 必填 | `width` | `INT` | 1 ～ 8192 |
| 必填 | `height` | `INT` | 1 ～ 8192 |
| 必填 | `z_index` | `INT` | 0 ～ 100 |
| 必填 | `scale_option` | `COMBO` | 下拉选项 |
| 必填 | `image` | `*` | 通配类型 |
| 可选 | `mask` | `MASK` | 遮罩 |
| 可选 | `layers` | `LAYER` | — |
| 可选 | `canvas` | `IMAGE` | 图像批次 |
| 输出 1 | `layers` | `LAYER` | 列表 |

[返回节点索引](../README.md#catalog)　·　[上一页](ports-04.md)　·　[下一页](ports-06.md)
