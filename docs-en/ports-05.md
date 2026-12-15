# Mixlab Nodes · Node reference

[Node index](nodes.md) · [Previous](ports-04.md) · [Next](ports-06.md)

| Node | Workflow ID (class_type) | Required / optional | Outputs |
|:---|:---|---:|:---|
| [Int Input ♾️Mixlab](#node-41) | `IntNumber` | 4 / 0 | `INT` |
| [LimitNumber Input ♾️Mixlab](#node-42) | `LimitNumber` | 3 / 0 | `*` |
| [P5 Input ♾️Mixlab for test](#node-43) | `P5Input` | 1 / 0 | `IMAGE` |
| [Text Input ♾️Mixlab](#node-44) | `TextInput_` | 1 / 0 | `STRING` |
| [Center Image ♾️Mixlab](#node-45) | `CenterImage` | 5 / 0 | `_GRID` · `MASK` |
| [Composite Images ♾️Mixlab](#node-46) | `CompositeImages_` | 3 / 3 | `IMAGE` |
| [Grid Display And Save ♾️Mixlab](#node-47) | `GridDisplayAndSave` | 4 / 0 | Output node |
| [Grid Output ♾️Mixlab](#node-48) | `GridOutput` | 1 / 1 | `INT` · `MASK` |
| [Merge Layers ♾️Mixlab](#node-49) | `MergeLayers` | 2 / 1 | `IMAGE` · `MASK` |
| [New Layer ♾️Mixlab](#node-50) | `NewLayer` | 7 / 3 | `LAYER` |

<a name="node-41"></a>

### Int Input ♾️Mixlab

Workflow ID `IntNumber` · Menu `♾️Mixlab/Input`

![Int Input ♾️Mixlab · wiring diagram](../docs-cn/art/node-041.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `number` | `INT` | Integer |
| Required | `min_value` | `INT` | Integer |
| Required | `max_value` | `INT` | Integer |
| Required | `step` | `INT` | Integer |
| Output 1 | `INT` | `INT` | Integer |

<a name="node-42"></a>

### LimitNumber Input ♾️Mixlab

Workflow ID `LimitNumber` · Menu `♾️Mixlab/Input`

![LimitNumber Input ♾️Mixlab · wiring diagram](../docs-cn/art/node-042.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `number` | `*` | Wildcard |
| Required | `min_value` | `INT` | Integer |
| Required | `max_value` | `INT` | Integer |
| Output 1 | `number` | `*` | Wildcard |

<a name="node-43"></a>

### P5 Input ♾️Mixlab for test

Workflow ID `P5Input` · Menu `♾️Mixlab/Input`

![P5 Input ♾️Mixlab for test · wiring diagram](../docs-cn/art/node-043.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `frames` | `IMAGEBASE64` | — |
| Output 1 | `frames` | `IMAGE` | Image batch |

This node can serve as a workflow output.

<a name="node-44"></a>

### Text Input ♾️Mixlab

Workflow ID `TextInput_` · Menu `♾️Mixlab/Input`

![Text Input ♾️Mixlab · wiring diagram](../docs-cn/art/node-044.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `text` | `STRING` | Text |
| Output 1 | `STRING` | `STRING` | Text |

<a name="node-45"></a>

### Center Image ♾️Mixlab

Workflow ID `CenterImage` · Menu `♾️Mixlab/Layer`

![Center Image ♾️Mixlab · wiring diagram](../docs-cn/art/node-045.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `canvas` | `IMAGE` | Image batch |
| Required | `left` | `INT` | 0 to 5000 |
| Required | `top` | `INT` | 0 to 5000 |
| Required | `right` | `INT` | 0 to 5000 |
| Required | `bottom` | `INT` | 0 to 5000 |
| Output 1 | `grid` | `_GRID` | — |
| Output 2 | `mask` | `MASK` | Mask |

<a name="node-46"></a>

### Composite Images ♾️Mixlab

Workflow ID `CompositeImages_` · Menu `♾️Mixlab/Layer`

![Composite Images ♾️Mixlab · wiring diagram](../docs-cn/art/node-046.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `foreground` | `*` | Wildcard |
| Required | `mask` | `MASK` | Mask |
| Required | `background` | `IMAGE` | Image batch |
| Optional | `is_multiply_blend` | `BOOLEAN` | Boolean |
| Optional | `position` | `COMBO` | Dropdown |
| Optional | `scale` | `FLOAT` | 0.01 to 1 |
| Output 1 | `IMAGE` | `IMAGE` | Image batch |

<a name="node-47"></a>

### Grid Display And Save ♾️Mixlab

Workflow ID `GridDisplayAndSave` · Menu `♾️Mixlab/Layer`

![Grid Display And Save ♾️Mixlab · wiring diagram](../docs-cn/art/node-047.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `labels` | `STRING` | Connected input |
| Required | `grids` | `_GRID` | — |
| Required | `image` | `IMAGE` | Image batch |
| Required | `filename_prefix` | `STRING` | Text |

This node can serve as a workflow output.

<a name="node-48"></a>

### Grid Output ♾️Mixlab

Workflow ID `GridOutput` · Menu `♾️Mixlab/Layer`

![Grid Output ♾️Mixlab · wiring diagram](../docs-cn/art/node-048.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `grid` | `_GRID` | — |
| Optional | `bg_image` | `IMAGE` | Image batch |
| Output 1 | `x` | `INT` | Integer |
| Output 2 | `y` | `INT` | Integer |
| Output 3 | `width` | `INT` | Integer |
| Output 4 | `height` | `INT` | Integer |
| Output 5 | `mask` | `MASK` | Mask |

<a name="node-49"></a>

### Merge Layers ♾️Mixlab

Workflow ID `MergeLayers` · Menu `♾️Mixlab/Layer`

![Merge Layers ♾️Mixlab · wiring diagram](../docs-cn/art/node-049.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `layers` | `LAYER` | — |
| Required | `images` | `IMAGE` | Image batch |
| Optional | `is_multiply_blend` | `BOOLEAN` | Boolean |
| Output 1 | `IMAGE` | `IMAGE` | Image batch |
| Output 2 | `MASK` | `MASK` | Mask |

<a name="node-50"></a>

### New Layer ♾️Mixlab

Workflow ID `NewLayer` · Menu `♾️Mixlab/Layer`

![New Layer ♾️Mixlab · wiring diagram](../docs-cn/art/node-050.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `x` | `INT` | -1024 to 8192 |
| Required | `y` | `INT` | -1024 to 8192 |
| Required | `width` | `INT` | 1 to 8192 |
| Required | `height` | `INT` | 1 to 8192 |
| Required | `z_index` | `INT` | 0 to 100 |
| Required | `scale_option` | `COMBO` | Dropdown |
| Required | `image` | `*` | Wildcard |
| Optional | `mask` | `MASK` | Mask |
| Optional | `layers` | `LAYER` | — |
| Optional | `canvas` | `IMAGE` | Image batch |
| Output 1 | `layers` | `LAYER` | List |

[Node index](nodes.md) · [Previous](ports-04.md) · [Next](ports-06.md)
