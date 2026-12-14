# comfyui-mixlab-nodes · 接线图册

[返回节点索引](../README.md#catalog)　·　[上一页](ports-08.md)　·　[下一页](ports-10.md)

| 节点接线图 | 工作流 class_type | 必填 / 可选 | 输出类型 |
|:---|:---|---:|:---|
| [TESTNODE\_TOKEN ♾️Mixlab](#node-81) | `TESTNODE_TOKEN` | 2 / 0 | `STRING` |
| [Character In Text](#node-82) | `CharacterInText` | 3 / 0 | `INT` |
| [JoinWithDelimiter](#node-83) | `JoinWithDelimiter` | 2 / 0 | `STRING` |
| [Show Text ♾️MixlabApp](#node-84) | `ShowTextForGPT` | 1 / 1 | `STRING` |
| [Text Split By Delimiter](#node-85) | `TextSplitByDelimiter` | 5 / 0 | `STRING` |
| [TextToNumber](#node-86) | `TextToNumber` | 3 / 1 | `INT` |
| [DynamicDelayByText ♾️Mixlab](#node-87) | `DynamicDelayProcessor` | 1 / 5 | `*` |
| [List Switch By Index ♾️Mixlab](#node-88) | `SwitchByIndex` | 2 / 2 | `*` · `INT` |
| [Math Operation ♾️Mixlab](#node-89) | `MultiplicationNode` | 3 / 0 | `FLOAT` · `INT` |
| [Split List ♾️Mixlab](#node-90) | `ListSplit_` | 3 / 1 | `*` |

<a name="node-81"></a>

### TESTNODE\_TOKEN ♾️Mixlab

工作流标识 `TESTNODE_TOKEN`　·　菜单 `♾️Mixlab/Test`

```mermaid
flowchart LR
    N["TESTNODE_TOKEN   Mixlab"]
    A["text · STRING<br/>clip · CLIP"] -->|必填| N
    N -->|输出| Z["STRING"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `text` | `STRING` | 接线输入 |
| 必填 | `clip` | `CLIP` | 文本编码器 |
| 输出 1 | `STRING` | `STRING` | 文本 |

可作为工作流执行终点。

<a name="node-82"></a>

### Character In Text

工作流标识 `CharacterInText`　·　菜单 `♾️Mixlab/Text`

```mermaid
flowchart LR
    N["Character In Text"]
    A["text · STRING<br/>character · STRING<br/>start_index · INT"] -->|必填| N
    N -->|输出| Z["INT"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `text` | `STRING` | 文本 |
| 必填 | `character` | `STRING` | 文本 |
| 必填 | `start_index` | `INT` | 0 ～ 1024 |
| 输出 1 | `INT` | `INT` | 整数 |

<a name="node-83"></a>

### JoinWithDelimiter

工作流标识 `JoinWithDelimiter`　·　菜单 `♾️Mixlab/Text`

```mermaid
flowchart LR
    N["JoinWithDelimiter"]
    A["text_list · *<br/>delimiter · COMBO"] -->|必填| N
    N -->|输出| Z["STRING"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `text_list` | `*` | 通配类型 |
| 必填 | `delimiter` | `COMBO` | 下拉选项 |
| 输出 1 | `STRING` | `STRING` | 文本 |

<a name="node-84"></a>

### Show Text ♾️MixlabApp

工作流标识 `ShowTextForGPT`　·　菜单 `♾️Mixlab/Text`

```mermaid
flowchart LR
    N["Show Text   MixlabApp"]
    A["text · STRING"] -->|必填| N
    B["output_dir · STRING"] -->|可选| N
    N -->|输出| Z["STRING"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style B fill:#fef3c7,stroke:#d97706,color:#78350f
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `text` | `STRING` | 接线输入 |
| 可选 | `output_dir` | `STRING` | 接线输入 |
| 输出 1 | `STRING` | `STRING` | 列表 |

可作为工作流执行终点。

<a name="node-85"></a>

### Text Split By Delimiter

工作流标识 `TextSplitByDelimiter`　·　菜单 `♾️Mixlab/Text`

```mermaid
flowchart LR
    N["Text Split By Delimiter"]
    A["text · STRING<br/>delimiter · STRING<br/>start_index · INT<br/>skip_every · INT<br/>另有 1 项"] -->|必填| N
    N -->|输出| Z["STRING"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `text` | `STRING` | 文本 |
| 必填 | `delimiter` | `STRING` | 文本 |
| 必填 | `start_index` | `INT` | 0 ～ 1000 |
| 必填 | `skip_every` | `INT` | 0 ～ 10 |
| 必填 | `max_count` | `INT` | 1 ～ 1000 |
| 输出 1 | `STRING` | `STRING` | 列表 |

<a name="node-86"></a>

### TextToNumber

工作流标识 `TextToNumber`　·　菜单 `♾️Mixlab/Text`

```mermaid
flowchart LR
    N["TextToNumber"]
    A["text · STRING<br/>random_number · COMBO<br/>max_num · INT"] -->|必填| N
    B["seed · *"] -->|可选| N
    N -->|输出| Z["INT"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style B fill:#fef3c7,stroke:#d97706,color:#78350f
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `text` | `STRING` | 文本 |
| 必填 | `random_number` | `COMBO` | 下拉选项 |
| 必填 | `max_num` | `INT` | 整数 |
| 可选 | `seed` | `*` | 通配类型 |
| 输出 1 | `INT` | `INT` | 整数 |

<a name="node-87"></a>

### DynamicDelayByText ♾️Mixlab

工作流标识 `DynamicDelayProcessor`　·　菜单 `♾️Mixlab/Utils`

```mermaid
flowchart LR
    N["DynamicDelayByText   Mixlab"]
    A["delay_seconds · INT"] -->|必填| N
    B["any_input · *<br/>delay_by_text · STRING<br/>words_per_seconds · FLOAT<br/>replace_output · COMBO<br/>另有 1 项"] -->|可选| N
    N -->|输出| Z["output · *"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style B fill:#fef3c7,stroke:#d97706,color:#78350f
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `delay_seconds` | `INT` | 0 ～ 1000000 |
| 可选 | `any_input` | `*` | 通配类型 |
| 可选 | `delay_by_text` | `STRING` | 文本 |
| 可选 | `words_per_seconds` | `FLOAT` | 0.0 ～ 1000.0 |
| 可选 | `replace_output` | `COMBO` | 下拉选项 |
| 可选 | `replace_value` | `INT` | 0 ～ 1000000 |
| 输出 1 | `output` | `*` | 通配类型 |

<a name="node-88"></a>

### List Switch By Index ♾️Mixlab

工作流标识 `SwitchByIndex`　·　菜单 `♾️Mixlab/Utils`

```mermaid
flowchart LR
    N["List Switch By Index   Mixlab"]
    A["index · INT<br/>flat · COMBO"] -->|必填| N
    B["A · *<br/>B · *"] -->|可选| N
    N -->|输出| Z["list · *<br/>count · INT"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style B fill:#fef3c7,stroke:#d97706,color:#78350f
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `index` | `INT` | -1 ～ 1000 |
| 必填 | `flat` | `COMBO` | 下拉选项 |
| 可选 | `A` | `*` | 通配类型 |
| 可选 | `B` | `*` | 通配类型 |
| 输出 1 | `list` | `*` | 列表 |
| 输出 2 | `count` | `INT` | 整数 |

<a name="node-89"></a>

### Math Operation ♾️Mixlab

工作流标识 `MultiplicationNode`　·　菜单 `♾️Mixlab/Utils`

```mermaid
flowchart LR
    N["Math Operation   Mixlab"]
    A["numberA · *<br/>multiply_by · FLOAT<br/>add_by · FLOAT"] -->|必填| N
    N -->|输出| Z["FLOAT<br/>INT"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `numberA` | `*` | 通配类型 |
| 必填 | `multiply_by` | `FLOAT` | 浮点数 |
| 必填 | `add_by` | `FLOAT` | 浮点数 |
| 输出 1 | `FLOAT` | `FLOAT` | 浮点数 |
| 输出 2 | `INT` | `INT` | 整数 |

<a name="node-90"></a>

### Split List ♾️Mixlab

工作流标识 `ListSplit_`　·　菜单 `♾️Mixlab/Utils`

```mermaid
flowchart LR
    N["Split List   Mixlab"]
    A["chunk_size · INT<br/>transition_size · INT<br/>index · INT"] -->|必填| N
    B["A · *"] -->|可选| N
    N -->|输出| Z["B · *"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style B fill:#fef3c7,stroke:#d97706,color:#78350f
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `chunk_size` | `INT` | 整数 |
| 必填 | `transition_size` | `INT` | 整数 |
| 必填 | `index` | `INT` | 整数 |
| 可选 | `A` | `*` | 通配类型 |
| 输出 1 | `B` | `*` | 列表 |

[返回节点索引](../README.md#catalog)　·　[上一页](ports-08.md)　·　[下一页](ports-10.md)
