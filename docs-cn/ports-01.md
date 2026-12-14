# Mixlab Nodes · 接线图册

[返回节点索引](../README.md#catalog)　·　[下一页](ports-02.md)

| 节点接线图 | 工作流 class_type | 必填 / 可选 | 输出类型 |
|:---|:---|---:|:---|
| [App Info ♾️Mixlab](#node-1) | `AppInfo` | 3 / 8 | 执行终点 |
| [3DImage ♾️Mixlab](#node-2) | `3DImage` | 1 / 1 | `IMAGE` · `MASK` |
| [Depth Viewer ♾️Mixlab](#node-3) | `DepthViewer` | 2 / 1 | `IMAGE` |
| [Analyze Audio ♾️Mixlab](#node-4) | `AnalyzeAudio` | 1 / 0 | `*` |
| [Preview Audio ♾️Mixlab](#node-5) | `AudioPlay` | 1 / 0 | 执行终点 |
| [SpeechRecognition ♾️Mixlab](#node-6) | `SpeechRecognition` | 1 / 1 | `STRING` |
| [SpeechSynthesis ♾️Mixlab](#node-7) | `SpeechSynthesis` | 1 / 0 | `STRING` |
| [Color Input ♾️MixlabApp](#node-8) | `Color` | 1 / 0 | `STRING` · `INT` · `FLOAT` |
| [Image Color Transfer ♾️Mixlab](#node-9) | `ImageColorTransfer` | 3 / 0 | `IMAGE` |
| [CreateCkptNames ♾️Mixlab](#node-10) | `CkptNames_` | 1 / 0 | `*` |

<a name="node-1"></a>

### App Info ♾️Mixlab

工作流标识 `AppInfo`　·　菜单 `♾️Mixlab`

![App Info ♾️Mixlab · 接线图](art/node-001.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `name` | `STRING` | 文本 |
| 必填 | `input_ids` | `STRING` | 文本 |
| 必填 | `output_ids` | `STRING` | 文本 |
| 可选 | `image` | `IMAGE` | 图像批次 |
| 可选 | `description` | `STRING` | 文本 |
| 可选 | `version` | `INT` | 1 ～ 10000 |
| 可选 | `share_prefix` | `STRING` | 文本 |
| 可选 | `link` | `STRING` | 文本 |
| 可选 | `category` | `STRING` | 文本 |
| 可选 | `auto_save` | `COMBO` | 下拉选项 |
| 可选 | `idle_animation` | `BOOLEAN` | 布尔值 |

可作为工作流执行终点。

<a name="node-2"></a>

### 3DImage ♾️Mixlab

工作流标识 `3DImage`　·　菜单 `♾️Mixlab/3D`

![3DImage ♾️Mixlab · 接线图](art/node-002.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `upload` | `THREED` | — |
| 可选 | `material` | `IMAGE` | 图像批次 |
| 输出 1 | `IMAGE` | `IMAGE` | 图像批次 |
| 输出 2 | `MASK` | `MASK` | 遮罩 |
| 输出 3 | `BG_IMAGE` | `IMAGE` | 图像批次 |
| 输出 4 | `MATERIAL` | `IMAGE` | 图像批次 |

可作为工作流执行终点。

<a name="node-3"></a>

### Depth Viewer ♾️Mixlab

工作流标识 `DepthViewer`　·　菜单 `♾️Mixlab/3D`

![Depth Viewer ♾️Mixlab · 接线图](art/node-003.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `image` | `IMAGE` | 图像批次 |
| 必填 | `depth_map` | `IMAGE` | 图像批次 |
| 可选 | `frames` | `IMAGEBASE64` | — |
| 输出 1 | `frames` | `IMAGE` | 图像批次 |

可作为工作流执行终点。

<a name="node-4"></a>

### Analyze Audio ♾️Mixlab

工作流标识 `AnalyzeAudio`　·　菜单 `♾️Mixlab/Audio`

![Analyze Audio ♾️Mixlab · 接线图](art/node-004.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `json` | `*` | 通配类型 |
| 输出 1 | `result` | `*` | 通配类型 |

<a name="node-5"></a>

### Preview Audio ♾️Mixlab

工作流标识 `AudioPlay`　·　菜单 `♾️Mixlab/Audio`

![Preview Audio ♾️Mixlab · 接线图](art/node-005.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `audio` | `AUDIO` | 音频 |

可作为工作流执行终点。

<a name="node-6"></a>

### SpeechRecognition ♾️Mixlab

工作流标识 `SpeechRecognition`　·　菜单 `♾️Mixlab/Audio`

![SpeechRecognition ♾️Mixlab · 接线图](art/node-006.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `upload` | `AUDIOINPUTMIX` | — |
| 可选 | `start_by` | `INT` | 0 ～ 2048 |
| 输出 1 | `prompt` | `STRING` | 文本 |

<a name="node-7"></a>

### SpeechSynthesis ♾️Mixlab

工作流标识 `SpeechSynthesis`　·　菜单 `♾️Mixlab/Audio`

![SpeechSynthesis ♾️Mixlab · 接线图](art/node-007.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `text` | `STRING` | 接线输入 |
| 输出 1 | `STRING` | `STRING` | 列表 |

可作为工作流执行终点。

<a name="node-8"></a>

### Color Input ♾️MixlabApp

工作流标识 `Color`　·　菜单 `♾️Mixlab/Color`

![Color Input ♾️MixlabApp · 接线图](art/node-008.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `color` | `TCOLOR` | — |
| 输出 1 | `hex` | `STRING` | 文本 |
| 输出 2 | `r` | `INT` | 整数 |
| 输出 3 | `g` | `INT` | 整数 |
| 输出 4 | `b` | `INT` | 整数 |
| 输出 5 | `a` | `FLOAT` | 浮点数 |

<a name="node-9"></a>

### Image Color Transfer ♾️Mixlab

工作流标识 `ImageColorTransfer`　·　菜单 `♾️Mixlab/Color`

![Image Color Transfer ♾️Mixlab · 接线图](art/node-009.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `source` | `IMAGE` | 图像批次 |
| 必填 | `target` | `IMAGE` | 图像批次 |
| 必填 | `weight` | `FLOAT` | 0.0 ～ 1.0 |
| 输出 1 | `IMAGE` | `IMAGE` | 图像批次 |

<a name="node-10"></a>

### CreateCkptNames ♾️Mixlab

工作流标识 `CkptNames_`　·　菜单 `♾️Mixlab/Experiment`

![CreateCkptNames ♾️Mixlab · 接线图](art/node-010.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `ckpt_names` | `STRING` | 文本 |
| 输出 1 | `ckpt_names` | `*` | 列表 |

[返回节点索引](../README.md#catalog)　·　[下一页](ports-02.md)
