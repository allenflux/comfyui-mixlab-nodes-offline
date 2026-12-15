# Mixlab Nodes · Node reference

[Node index](nodes.md) · [Previous](ports-09.md)

| Node | Workflow ID (class_type) | Required / optional | Outputs |
|:---|:---|---:|:---|
| [Create Incrementing Number List ♾️Mixlab](#node-91) | `IncrementingListNode_` | 4 / 1 | `INT` · `FLOAT` |
| [Kling Video Generation @fal](#node-92) | `VideoGenKlingNode` | 5 / 1 | `STRING` |
| [Load Video from URL](#node-93) | `LoadVideoFromURL` | 8 / 0 | `IMAGE` · `INT` · `VHS_VIDEOINFO` |
| [Luma Dream Machine @fal](#node-94) | `VideoGenLumaDreamMachineNode` | 3 / 2 | `STRING` |
| [MaskList Replace ♾️Mixlab](#node-95) | `MaskListReplace_` | 5 / 0 | `MASK` |
| [Runway Gen3 Image-to-Video @fal](#node-96) | `VideoGenRunwayGen3Node` | 5 / 0 | `STRING` |

<a name="node-91"></a>

### Create Incrementing Number List ♾️Mixlab

Workflow ID `IncrementingListNode_` · Menu `♾️Mixlab/Video`

![Create Incrementing Number List ♾️Mixlab · wiring diagram](../docs-cn/art/node-091.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `min_value` | `FLOAT` | Float |
| Required | `max_value` | `FLOAT` | Float |
| Required | `step` | `FLOAT` | Float |
| Required | `count` | `INT` | Integer |
| Optional | `seed` | `INT` | -1 to 1000000 |
| Output 1 | `int_list` | `INT` | List |
| Output 2 | `float_list` | `FLOAT` | List |

<a name="node-92"></a>

### Kling Video Generation @fal

Workflow ID `VideoGenKlingNode` · Menu `♾️Mixlab/Video`

![Kling Video Generation @fal · wiring diagram](../docs-cn/art/node-092.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `prompt` | `STRING` | Text |
| Required | `duration` | `COMBO` | Dropdown |
| Required | `aspect_ratio` | `COMBO` | Dropdown |
| Required | `mode` | `COMBO` | `standard` / `pro` |
| Required | `fal_key` | `STRING` | Connected input |
| Optional | `image` | `IMAGE` | Image batch |
| Output 1 | `STRING` | `STRING` | Text |

<a name="node-93"></a>

### Load Video from URL

Workflow ID `LoadVideoFromURL` · Menu `♾️Mixlab/Video`

![Load Video from URL · wiring diagram](../docs-cn/art/node-093.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `url` | `STRING` | Text |
| Required | `force_rate` | `INT` | 0 to 60 |
| Required | `force_size` | `COMBO` | Dropdown |
| Required | `custom_width` | `INT` | 0 to 8192 |
| Required | `custom_height` | `INT` | 0 to 8192 |
| Required | `frame_load_cap` | `INT` | 0 to 1000000 |
| Required | `skip_first_frames` | `INT` | 0 to 1000000 |
| Required | `select_every_nth` | `INT` | 1 to 1000000 |
| Output 1 | `frames` | `IMAGE` | Image batch |
| Output 2 | `frame_count` | `INT` | Integer |
| Output 3 | `video_info` | `VHS_VIDEOINFO` | — |

<a name="node-94"></a>

### Luma Dream Machine @fal

Workflow ID `VideoGenLumaDreamMachineNode` · Menu `♾️Mixlab/Video`

![Luma Dream Machine @fal · wiring diagram](../docs-cn/art/node-094.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `prompt` | `STRING` | Text |
| Required | `aspect_ratio` | `COMBO` | Dropdown |
| Required | `fal_key` | `STRING` | Connected input |
| Optional | `image` | `IMAGE` | Image batch |
| Optional | `loop` | `BOOLEAN` | Boolean |
| Output 1 | `STRING` | `STRING` | Text |

<a name="node-95"></a>

### MaskList Replace ♾️Mixlab

Workflow ID `MaskListReplace_` · Menu `♾️Mixlab/Video`

![MaskList Replace ♾️Mixlab · wiring diagram](../docs-cn/art/node-095.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `masks` | `MASK` | Mask |
| Required | `mask_replace` | `MASK` | Mask |
| Required | `start_index` | `INT` | Integer |
| Required | `end_index` | `INT` | Integer |
| Required | `invert` | `BOOLEAN` | Boolean |
| Output 1 | `MASK` | `MASK` | List |

<a name="node-96"></a>

### Runway Gen3 Image-to-Video @fal

Workflow ID `VideoGenRunwayGen3Node` · Menu `♾️Mixlab/Video`

![Runway Gen3 Image-to-Video @fal · wiring diagram](../docs-cn/art/node-096.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `prompt` | `STRING` | Text |
| Required | `image` | `IMAGE` | Image batch |
| Required | `duration` | `COMBO` | Dropdown |
| Required | `aspect_ratio` | `COMBO` | Dropdown |
| Required | `fal_key` | `STRING` | Connected input |
| Output 1 | `STRING` | `STRING` | Text |

[Node index](nodes.md) · [Previous](ports-09.md)
