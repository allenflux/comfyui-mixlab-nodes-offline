# Mixlab Nodes · Node reference

[Node index](nodes.md) · [Previous](ports-05.md) · [Next](ports-07.md)

| Node | Workflow ID (class_type) | Required / optional | Outputs |
|:---|:---|---:|:---|
| [Show Layer ♾️Mixlab](#node-51) | `ShowLayer` | 7 / 1 | No outputs |
| [Split Image ♾️Mixlab](#node-52) | `SplitImage` | 3 / 0 | `_GRID` · `MASK` |
| [Area To Mask ♾️Mixlab](#node-53) | `AreaToMask` | 1 / 0 | `MASK` |
| [Edit Mask ♾️Mixlab](#node-54) | `EditMask` | 1 / 1 | `IMAGE` · `MASK` |
| [Face To Mask ♾️Mixlab](#node-55) | `FaceToMask` | 1 / 0 | `MASK` |
| [Feathered Mask ♾️Mixlab](#node-56) | `FeatheredMask` | 3 / 0 | `MASK` |
| [MaskList to Mask ♾️Mixlab](#node-57) | `MaskListMerge_` | 1 / 0 | `MASK` |
| [Outline Mask ♾️Mixlab](#node-58) | `OutlineMask` | 3 / 0 | `MASK` |
| [Preview Mask ♾️Mixlab](#node-59) | `PreviewMask_` | 1 / 0 | Output node |
| [Remove Background ♾️Mixlab](#node-60) | `RembgNode_Mix` | 2 / 0 | `MASK` · `IMAGE` · `RGBA` |

<a name="node-51"></a>

### Show Layer ♾️Mixlab

Workflow ID `ShowLayer` · Menu `♾️Mixlab/Layer`

![Show Layer ♾️Mixlab · wiring diagram](../docs-cn/art/node-051.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `edit` | `EDIT` | — |
| Required | `x` | `INT` | -100 to 8192 |
| Required | `y` | `INT` | 0 to 8192 |
| Required | `width` | `INT` | 1 to 8192 |
| Required | `height` | `INT` | 1 to 8192 |
| Required | `z_index` | `INT` | 0 to 100 |
| Required | `scale_option` | `COMBO` | Dropdown |
| Optional | `layers` | `LAYER` | — |

<a name="node-52"></a>

### Split Image ♾️Mixlab

Workflow ID `SplitImage` · Menu `♾️Mixlab/Layer`

![Split Image ♾️Mixlab · wiring diagram](../docs-cn/art/node-052.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `image` | `IMAGE` | Image batch |
| Required | `num` | `INT` | 1 to 500 |
| Required | `seed` | `INT` | 1 to 500 |
| Output 1 | `grids` | `_GRID` | — |
| Output 2 | `grid` | `_GRID` | — |
| Output 3 | `mask` | `MASK` | Mask |

<a name="node-53"></a>

### Area To Mask ♾️Mixlab

Workflow ID `AreaToMask` · Menu `♾️Mixlab/Mask`

![Area To Mask ♾️Mixlab · wiring diagram](../docs-cn/art/node-053.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `RGBA` | `RGBA` | — |
| Output 1 | `MASK` | `MASK` | Mask |

<a name="node-54"></a>

### Edit Mask ♾️Mixlab

Workflow ID `EditMask` · Menu `♾️Mixlab/Mask`

![Edit Mask ♾️Mixlab · wiring diagram](../docs-cn/art/node-054.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `image` | `IMAGE` | Image batch |
| Optional | `image_update` | `IMAGE_FILE` | — |
| Output 1 | `image` | `IMAGE` | Image batch |
| Output 2 | `mask` | `MASK` | Mask |

This node can serve as a workflow output.

<a name="node-55"></a>

### Face To Mask ♾️Mixlab

Workflow ID `FaceToMask` · Menu `♾️Mixlab/Mask`

![Face To Mask ♾️Mixlab · wiring diagram](../docs-cn/art/node-055.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `image` | `IMAGE` | Image batch |
| Output 1 | `MASK` | `MASK` | Mask |

<a name="node-56"></a>

### Feathered Mask ♾️Mixlab

Workflow ID `FeatheredMask` · Menu `♾️Mixlab/Mask`

![Feathered Mask ♾️Mixlab · wiring diagram](../docs-cn/art/node-056.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `mask` | `MASK` | Mask |
| Required | `start_offset` | `INT` | -150 to 150 |
| Required | `feathering_weight` | `FLOAT` | 0.0 to 1 |
| Output 1 | `MASK` | `MASK` | List |

<a name="node-57"></a>

### MaskList to Mask ♾️Mixlab

Workflow ID `MaskListMerge_` · Menu `♾️Mixlab/Mask`

![MaskList to Mask ♾️Mixlab · wiring diagram](../docs-cn/art/node-057.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `masks` | `MASK` | Mask |
| Output 1 | `MASK` | `MASK` | Mask |

<a name="node-58"></a>

### Outline Mask ♾️Mixlab

Workflow ID `OutlineMask` · Menu `♾️Mixlab/Mask`

![Outline Mask ♾️Mixlab · wiring diagram](../docs-cn/art/node-058.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `mask` | `MASK` | Mask |
| Required | `outline_width` | `INT` | 1 to 16384 |
| Required | `tapered_corners` | `BOOLEAN` | Boolean |
| Output 1 | `MASK` | `MASK` | Mask |

<a name="node-59"></a>

### Preview Mask ♾️Mixlab

Workflow ID `PreviewMask_` · Menu `♾️Mixlab/Mask`

![Preview Mask ♾️Mixlab · wiring diagram](../docs-cn/art/node-059.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `mask` | `MASK` | Mask |

This node can serve as a workflow output.

<a name="node-60"></a>

### Remove Background ♾️Mixlab

Workflow ID `RembgNode_Mix` · Menu `♾️Mixlab/Mask`

![Remove Background ♾️Mixlab · wiring diagram](../docs-cn/art/node-060.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `image` | `IMAGE` | Image batch |
| Required | `model_name` | `COMBO` | Dropdown |
| Output 1 | `masks` | `MASK` | List |
| Output 2 | `images` | `IMAGE` | List |
| Output 3 | `RGBAs` | `RGBA` | List |

This node can serve as a workflow output.

[Node index](nodes.md) · [Previous](ports-05.md) · [Next](ports-07.md)
