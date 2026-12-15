# Mixlab Nodes · Node reference

[Node index](nodes.md) · [Previous](ports-03.md) · [Next](ports-05.md)

| Node | Workflow ID (class_type) | Required / optional | Outputs |
|:---|:---|---:|:---|
| [Resize Image ♾️Mixlab](#node-31) | `ResizeImageMixlab` | 3 / 4 | `IMAGE` · `STRING` · `MASK` |
| [Svg Image ♾️Mixlab](#node-32) | `SvgImage` | 1 / 0 | `IMAGE` · `LAYER` |
| [Text Image ♾️Mixlab](#node-33) | `TextImage` | 11 / 0 | `IMAGE` · `MASK` |
| [TextToImage Siliconflow ♾️Mixlab](#node-34) | `SiliconflowTextToImageNode` | 6 / 1 | `IMAGE` |
| [TransparentImage ♾️Mixlab](#node-35) | `TransparentImage` | 4 / 1 | `STRING` · `IMAGE` · `RGBA` |
| [API Key Input ♾️Mixlab](#node-36) | `KeyInput` | 1 / 0 | `STRING` |
| [Float Slider Input ♾️Mixlab](#node-37) | `FloatSlider` | 4 / 0 | `FLOAT` |
| [Font Input ♾️Mixlab](#node-38) | `Font` | 1 / 0 | `STRING` |
| [Grid Input ♾️Mixlab](#node-39) | `GridInput` | 2 / 2 | `_GRID` · `STRING` · `IMAGE` |
| [Images Input ♾️Mixlab](#node-40) | `ImagesPrompt_` | 2 / 0 | `IMAGE` · `STRING` |

<a name="node-31"></a>

### Resize Image ♾️Mixlab

Workflow ID `ResizeImageMixlab` · Menu `♾️Mixlab/Image`

![Resize Image ♾️Mixlab · wiring diagram](../docs-cn/art/node-031.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `width` | `INT` | 1 to 8192 |
| Required | `height` | `INT` | 1 to 8192 |
| Required | `scale_option` | `COMBO` | Dropdown |
| Optional | `image` | `IMAGE` | Image batch |
| Optional | `average_color` | `COMBO` | Dropdown |
| Optional | `fill_color` | `STRING` | Text |
| Optional | `mask` | `MASK` | Mask |
| Output 1 | `image list` | `IMAGE` | List |
| Output 2 | `average_image` | `IMAGE` | List |
| Output 3 | `average_hex` | `STRING` | List |
| Output 4 | `mask` | `MASK` | List |

<a name="node-32"></a>

### Svg Image ♾️Mixlab

Workflow ID `SvgImage` · Menu `♾️Mixlab/Image`

![Svg Image ♾️Mixlab · wiring diagram](../docs-cn/art/node-032.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `upload` | `SVG` | — |
| Output 1 | `IMAGE` | `IMAGE` | Image batch |
| Output 2 | `layers` | `LAYER` | List |

<a name="node-33"></a>

### Text Image ♾️Mixlab

Workflow ID `TextImage` · Menu `♾️Mixlab/Image`

![Text Image ♾️Mixlab · wiring diagram](../docs-cn/art/node-033.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `text` | `STRING` | Text |
| Required | `font` | `COMBO` | Dropdown |
| Required | `font_size` | `INT` | 1 to 10000000 |
| Required | `spacing` | `INT` | Integer |
| Required | `line_spacing` | `INT` | Integer |
| Required | `padding` | `INT` | Integer |
| Required | `text_color` | `STRING` | Text |
| Required | `vertical` | `BOOLEAN` | Boolean |
| Required | `stroke` | `BOOLEAN` | Boolean |
| Required | `max_characters_per_line` | `INT` | Integer |
| Required | `fixed_width` | `INT` | Integer |
| Output 1 | `image` | `IMAGE` | Image batch |
| Output 2 | `mask` | `MASK` | Mask |

<a name="node-34"></a>

### TextToImage Siliconflow ♾️Mixlab

Workflow ID `SiliconflowTextToImageNode` · Menu `♾️Mixlab/Image`

![TextToImage Siliconflow ♾️Mixlab · wiring diagram](../docs-cn/art/node-034.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `api_key` | `STRING` | Connected input |
| Required | `prompt` | `STRING` | Text |
| Required | `width` | `INT` | 512 to 4096 |
| Required | `height` | `INT` | 512 to 4096 |
| Required | `model` | `COMBO` | Dropdown |
| Required | `seed` | `INT` | Integer |
| Optional | `custom_model_name` | `STRING` | Connected input |
| Output 1 | `image` | `IMAGE` | Image batch |

<a name="node-35"></a>

### TransparentImage ♾️Mixlab

Workflow ID `TransparentImage` · Menu `♾️Mixlab/Image`

![TransparentImage ♾️Mixlab · wiring diagram](../docs-cn/art/node-035.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `images` | `IMAGE` | Image batch |
| Required | `masks` | `MASK` | Mask |
| Required | `invert` | `COMBO` | Dropdown |
| Required | `save` | `COMBO` | Dropdown |
| Optional | `filename_prefix` | `STRING` | Text |
| Output 1 | `file_path` | `STRING` | List |
| Output 2 | `IMAGE` | `IMAGE` | List |
| Output 3 | `RGBA` | `RGBA` | List |

This node can serve as a workflow output.

<a name="node-36"></a>

### API Key Input ♾️Mixlab

Workflow ID `KeyInput` · Menu `♾️Mixlab/Input`

![API Key Input ♾️Mixlab · wiring diagram](../docs-cn/art/node-036.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `key` | `KEY` | — |
| Output 1 | `key` | `STRING` | Text |

<a name="node-37"></a>

### Float Slider Input ♾️Mixlab

Workflow ID `FloatSlider` · Menu `♾️Mixlab/Input`

![Float Slider Input ♾️Mixlab · wiring diagram](../docs-cn/art/node-037.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `number` | `FLOAT` | Float |
| Required | `min_value` | `FLOAT` | Float |
| Required | `max_value` | `FLOAT` | Float |
| Required | `step` | `FLOAT` | Float |
| Output 1 | `FLOAT` | `FLOAT` | Float |

<a name="node-38"></a>

### Font Input ♾️Mixlab

Workflow ID `Font` · Menu `♾️Mixlab/Input`

![Font Input ♾️Mixlab · wiring diagram](../docs-cn/art/node-038.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `font` | `COMBO` | Dropdown |
| Output 1 | `STRING` | `STRING` | Text |

<a name="node-39"></a>

### Grid Input ♾️Mixlab

Workflow ID `GridInput` · Menu `♾️Mixlab/Input`

![Grid Input ♾️Mixlab · wiring diagram](../docs-cn/art/node-039.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `grids` | `STRING` | Text |
| Required | `padding` | `INT` | -500 to 5000 |
| Optional | `width` | `INT` | Connected input |
| Optional | `height` | `INT` | Connected input |
| Output 1 | `grids` | `_GRID` | List |
| Output 2 | `labels` | `STRING` | List |
| Output 3 | `image` | `IMAGE` | Image batch |

This node can serve as a workflow output.

<a name="node-40"></a>

### Images Input ♾️Mixlab

Workflow ID `ImagesPrompt_` · Menu `♾️Mixlab/Input`

![Images Input ♾️Mixlab · wiring diagram](../docs-cn/art/node-040.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `image_base64` | `STRING` | Text |
| Required | `text` | `STRING` | Text |
| Output 1 | `image` | `IMAGE` | Image batch |
| Output 2 | `text` | `STRING` | Text |

[Node index](nodes.md) · [Previous](ports-03.md) · [Next](ports-05.md)
