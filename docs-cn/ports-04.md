# Mixlab Nodes · 接线图册

[返回节点索引](../README.md#catalog)　·　[上一页](ports-03.md)　·　[下一页](ports-05.md)

| 节点接线图 | 工作流 class_type | 必填 / 可选 | 输出类型 |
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

工作流标识 `ResizeImageMixlab`　·　菜单 `♾️Mixlab/Image`

![Resize Image ♾️Mixlab · 接线图](art/node-031.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `width` | `INT` | 1 ～ 8192 |
| 必填 | `height` | `INT` | 1 ～ 8192 |
| 必填 | `scale_option` | `COMBO` | 下拉选项 |
| 可选 | `image` | `IMAGE` | 图像批次 |
| 可选 | `average_color` | `COMBO` | 下拉选项 |
| 可选 | `fill_color` | `STRING` | 文本 |
| 可选 | `mask` | `MASK` | 遮罩 |
| 输出 1 | `image list` | `IMAGE` | 列表 |
| 输出 2 | `average_image` | `IMAGE` | 列表 |
| 输出 3 | `average_hex` | `STRING` | 列表 |
| 输出 4 | `mask` | `MASK` | 列表 |

<a name="node-32"></a>

### Svg Image ♾️Mixlab

工作流标识 `SvgImage`　·　菜单 `♾️Mixlab/Image`

![Svg Image ♾️Mixlab · 接线图](art/node-032.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `upload` | `SVG` | — |
| 输出 1 | `IMAGE` | `IMAGE` | 图像批次 |
| 输出 2 | `layers` | `LAYER` | 列表 |

<a name="node-33"></a>

### Text Image ♾️Mixlab

工作流标识 `TextImage`　·　菜单 `♾️Mixlab/Image`

![Text Image ♾️Mixlab · 接线图](art/node-033.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `text` | `STRING` | 文本 |
| 必填 | `font` | `COMBO` | 下拉选项 |
| 必填 | `font_size` | `INT` | 1 ～ 10000000 |
| 必填 | `spacing` | `INT` | 整数 |
| 必填 | `line_spacing` | `INT` | 整数 |
| 必填 | `padding` | `INT` | 整数 |
| 必填 | `text_color` | `STRING` | 文本 |
| 必填 | `vertical` | `BOOLEAN` | 布尔值 |
| 必填 | `stroke` | `BOOLEAN` | 布尔值 |
| 必填 | `max_characters_per_line` | `INT` | 整数 |
| 必填 | `fixed_width` | `INT` | 整数 |
| 输出 1 | `image` | `IMAGE` | 图像批次 |
| 输出 2 | `mask` | `MASK` | 遮罩 |

<a name="node-34"></a>

### TextToImage Siliconflow ♾️Mixlab

工作流标识 `SiliconflowTextToImageNode`　·　菜单 `♾️Mixlab/Image`

![TextToImage Siliconflow ♾️Mixlab · 接线图](art/node-034.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `api_key` | `STRING` | 接线输入 |
| 必填 | `prompt` | `STRING` | 文本 |
| 必填 | `width` | `INT` | 512 ～ 4096 |
| 必填 | `height` | `INT` | 512 ～ 4096 |
| 必填 | `model` | `COMBO` | 下拉选项 |
| 必填 | `seed` | `INT` | 整数 |
| 可选 | `custom_model_name` | `STRING` | 接线输入 |
| 输出 1 | `image` | `IMAGE` | 图像批次 |

<a name="node-35"></a>

### TransparentImage ♾️Mixlab

工作流标识 `TransparentImage`　·　菜单 `♾️Mixlab/Image`

![TransparentImage ♾️Mixlab · 接线图](art/node-035.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `images` | `IMAGE` | 图像批次 |
| 必填 | `masks` | `MASK` | 遮罩 |
| 必填 | `invert` | `COMBO` | 下拉选项 |
| 必填 | `save` | `COMBO` | 下拉选项 |
| 可选 | `filename_prefix` | `STRING` | 文本 |
| 输出 1 | `file_path` | `STRING` | 列表 |
| 输出 2 | `IMAGE` | `IMAGE` | 列表 |
| 输出 3 | `RGBA` | `RGBA` | 列表 |

可作为工作流执行终点。

<a name="node-36"></a>

### API Key Input ♾️Mixlab

工作流标识 `KeyInput`　·　菜单 `♾️Mixlab/Input`

![API Key Input ♾️Mixlab · 接线图](art/node-036.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `key` | `KEY` | — |
| 输出 1 | `key` | `STRING` | 文本 |

<a name="node-37"></a>

### Float Slider Input ♾️Mixlab

工作流标识 `FloatSlider`　·　菜单 `♾️Mixlab/Input`

![Float Slider Input ♾️Mixlab · 接线图](art/node-037.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `number` | `FLOAT` | 浮点数 |
| 必填 | `min_value` | `FLOAT` | 浮点数 |
| 必填 | `max_value` | `FLOAT` | 浮点数 |
| 必填 | `step` | `FLOAT` | 浮点数 |
| 输出 1 | `FLOAT` | `FLOAT` | 浮点数 |

<a name="node-38"></a>

### Font Input ♾️Mixlab

工作流标识 `Font`　·　菜单 `♾️Mixlab/Input`

![Font Input ♾️Mixlab · 接线图](art/node-038.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `font` | `COMBO` | 下拉选项 |
| 输出 1 | `STRING` | `STRING` | 文本 |

<a name="node-39"></a>

### Grid Input ♾️Mixlab

工作流标识 `GridInput`　·　菜单 `♾️Mixlab/Input`

![Grid Input ♾️Mixlab · 接线图](art/node-039.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `grids` | `STRING` | 文本 |
| 必填 | `padding` | `INT` | -500 ～ 5000 |
| 可选 | `width` | `INT` | 接线输入 |
| 可选 | `height` | `INT` | 接线输入 |
| 输出 1 | `grids` | `_GRID` | 列表 |
| 输出 2 | `labels` | `STRING` | 列表 |
| 输出 3 | `image` | `IMAGE` | 图像批次 |

可作为工作流执行终点。

<a name="node-40"></a>

### Images Input ♾️Mixlab

工作流标识 `ImagesPrompt_`　·　菜单 `♾️Mixlab/Input`

![Images Input ♾️Mixlab · 接线图](art/node-040.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `image_base64` | `STRING` | 文本 |
| 必填 | `text` | `STRING` | 文本 |
| 输出 1 | `image` | `IMAGE` | 图像批次 |
| 输出 2 | `text` | `STRING` | 文本 |

[返回节点索引](../README.md#catalog)　·　[上一页](ports-03.md)　·　[下一页](ports-05.md)
