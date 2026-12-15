# Mixlab Nodes · Node reference

[Node index](nodes.md) · [Next](ports-02.md)

| Node | Workflow ID (class_type) | Required / optional | Outputs |
|:---|:---|---:|:---|
| [App Info ♾️Mixlab](#node-1) | `AppInfo` | 3 / 8 | Output node |
| [3DImage ♾️Mixlab](#node-2) | `3DImage` | 1 / 1 | `IMAGE` · `MASK` |
| [Depth Viewer ♾️Mixlab](#node-3) | `DepthViewer` | 2 / 1 | `IMAGE` |
| [Analyze Audio ♾️Mixlab](#node-4) | `AnalyzeAudio` | 1 / 0 | `*` |
| [Preview Audio ♾️Mixlab](#node-5) | `AudioPlay` | 1 / 0 | Output node |
| [SpeechRecognition ♾️Mixlab](#node-6) | `SpeechRecognition` | 1 / 1 | `STRING` |
| [SpeechSynthesis ♾️Mixlab](#node-7) | `SpeechSynthesis` | 1 / 0 | `STRING` |
| [Color Input ♾️MixlabApp](#node-8) | `Color` | 1 / 0 | `STRING` · `INT` · `FLOAT` |
| [Image Color Transfer ♾️Mixlab](#node-9) | `ImageColorTransfer` | 3 / 0 | `IMAGE` |
| [CreateCkptNames ♾️Mixlab](#node-10) | `CkptNames_` | 1 / 0 | `*` |

<a name="node-1"></a>

### App Info ♾️Mixlab

Workflow ID `AppInfo` · Menu `♾️Mixlab`

![App Info ♾️Mixlab · wiring diagram](../docs-cn/art/node-001.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `name` | `STRING` | Text |
| Required | `input_ids` | `STRING` | Text |
| Required | `output_ids` | `STRING` | Text |
| Optional | `image` | `IMAGE` | Image batch |
| Optional | `description` | `STRING` | Text |
| Optional | `version` | `INT` | 1 to 10000 |
| Optional | `share_prefix` | `STRING` | Text |
| Optional | `link` | `STRING` | Text |
| Optional | `category` | `STRING` | Text |
| Optional | `auto_save` | `COMBO` | Dropdown |
| Optional | `idle_animation` | `BOOLEAN` | Boolean |

This node can serve as a workflow output.

<a name="node-2"></a>

### 3DImage ♾️Mixlab

Workflow ID `3DImage` · Menu `♾️Mixlab/3D`

![3DImage ♾️Mixlab · wiring diagram](../docs-cn/art/node-002.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `upload` | `THREED` | — |
| Optional | `material` | `IMAGE` | Image batch |
| Output 1 | `IMAGE` | `IMAGE` | Image batch |
| Output 2 | `MASK` | `MASK` | Mask |
| Output 3 | `BG_IMAGE` | `IMAGE` | Image batch |
| Output 4 | `MATERIAL` | `IMAGE` | Image batch |

This node can serve as a workflow output.

<a name="node-3"></a>

### Depth Viewer ♾️Mixlab

Workflow ID `DepthViewer` · Menu `♾️Mixlab/3D`

![Depth Viewer ♾️Mixlab · wiring diagram](../docs-cn/art/node-003.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `image` | `IMAGE` | Image batch |
| Required | `depth_map` | `IMAGE` | Image batch |
| Optional | `frames` | `IMAGEBASE64` | — |
| Output 1 | `frames` | `IMAGE` | Image batch |

This node can serve as a workflow output.

<a name="node-4"></a>

### Analyze Audio ♾️Mixlab

Workflow ID `AnalyzeAudio` · Menu `♾️Mixlab/Audio`

![Analyze Audio ♾️Mixlab · wiring diagram](../docs-cn/art/node-004.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `json` | `*` | Wildcard |
| Output 1 | `result` | `*` | Wildcard |

<a name="node-5"></a>

### Preview Audio ♾️Mixlab

Workflow ID `AudioPlay` · Menu `♾️Mixlab/Audio`

![Preview Audio ♾️Mixlab · wiring diagram](../docs-cn/art/node-005.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `audio` | `AUDIO` | Audio |

This node can serve as a workflow output.

<a name="node-6"></a>

### SpeechRecognition ♾️Mixlab

Workflow ID `SpeechRecognition` · Menu `♾️Mixlab/Audio`

![SpeechRecognition ♾️Mixlab · wiring diagram](../docs-cn/art/node-006.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `upload` | `AUDIOINPUTMIX` | — |
| Optional | `start_by` | `INT` | 0 to 2048 |
| Output 1 | `prompt` | `STRING` | Text |

<a name="node-7"></a>

### SpeechSynthesis ♾️Mixlab

Workflow ID `SpeechSynthesis` · Menu `♾️Mixlab/Audio`

![SpeechSynthesis ♾️Mixlab · wiring diagram](../docs-cn/art/node-007.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `text` | `STRING` | Connected input |
| Output 1 | `STRING` | `STRING` | List |

This node can serve as a workflow output.

<a name="node-8"></a>

### Color Input ♾️MixlabApp

Workflow ID `Color` · Menu `♾️Mixlab/Color`

![Color Input ♾️MixlabApp · wiring diagram](../docs-cn/art/node-008.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `color` | `TCOLOR` | — |
| Output 1 | `hex` | `STRING` | Text |
| Output 2 | `r` | `INT` | Integer |
| Output 3 | `g` | `INT` | Integer |
| Output 4 | `b` | `INT` | Integer |
| Output 5 | `a` | `FLOAT` | Float |

<a name="node-9"></a>

### Image Color Transfer ♾️Mixlab

Workflow ID `ImageColorTransfer` · Menu `♾️Mixlab/Color`

![Image Color Transfer ♾️Mixlab · wiring diagram](../docs-cn/art/node-009.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `source` | `IMAGE` | Image batch |
| Required | `target` | `IMAGE` | Image batch |
| Required | `weight` | `FLOAT` | 0.0 to 1.0 |
| Output 1 | `IMAGE` | `IMAGE` | Image batch |

<a name="node-10"></a>

### CreateCkptNames ♾️Mixlab

Workflow ID `CkptNames_` · Menu `♾️Mixlab/Experiment`

![CreateCkptNames ♾️Mixlab · wiring diagram](../docs-cn/art/node-010.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `ckpt_names` | `STRING` | Text |
| Output 1 | `ckpt_names` | `*` | List |

[Node index](nodes.md) · [Next](ports-02.md)
