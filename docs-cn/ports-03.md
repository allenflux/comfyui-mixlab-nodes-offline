# Mixlab Nodes · 接线图册

[返回节点索引](../README.md#catalog)　·　[上一页](ports-02.md)　·　[下一页](ports-04.md)

| 节点接线图 | 工作流 class_type | 必填 / 可选 | 输出类型 |
|:---|:---|---:|:---|
| [Image Batch To List ♾️Mixlab](#node-21) | `ImageBatchToList_` | 1 / 0 | `IMAGE` |
| [Image List To Batch ♾️Mixlab](#node-22) | `ImageListToBatch_` | 1 / 0 | `IMAGE` |
| [ImageCropByAlpha ♾️Mixlab](#node-23) | `ImageCropByAlpha` | 2 / 0 | `IMAGE` · `MASK` · `INT` |
| [LaMaInpainting ♾️Mixlab](#node-24) | `LaMaInpainting` | 2 / 0 | `IMAGE` |
| [Load Images From Path ♾️Mixlab](#node-25) | `LoadImagesFromPath` | 1 / 7 | `IMAGE` · `MASK` · `STRING` |
| [Load Images From URL ♾️Mixlab](#node-26) | `LoadImagesFromURL` | 1 / 1 | `IMAGE` · `MASK` |
| [Load Images(base64) ♾️Mixlab](#node-27) | `LoadImagesToBatch` | 1 / 0 | `IMAGE` |
| [MiniCPM VQA Simple](#node-28) | `MiniCPM_VQA_Simple` | 6 / 0 | `STRING` |
| [MirroredImage ♾️Mixlab](#node-29) | `MirroredImage` | 1 / 0 | `IMAGE` |
| [NoiseImage ♾️Mixlab](#node-30) | `NoiseImage` | 4 / 0 | `IMAGE` |

<a name="node-21"></a>

### Image Batch To List ♾️Mixlab

工作流标识 `ImageBatchToList_`　·　菜单 `♾️Mixlab/Image`

![Image Batch To List ♾️Mixlab · 接线图](art/node-021.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `image_batch` | `IMAGE` | 图像批次 |
| 输出 1 | `image_list` | `IMAGE` | 列表 |

<a name="node-22"></a>

### Image List To Batch ♾️Mixlab

工作流标识 `ImageListToBatch_`　·　菜单 `♾️Mixlab/Image`

![Image List To Batch ♾️Mixlab · 接线图](art/node-022.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `images` | `IMAGE` | 图像批次 |
| 输出 1 | `IMAGE` | `IMAGE` | 图像批次 |

<a name="node-23"></a>

### ImageCropByAlpha ♾️Mixlab

工作流标识 `ImageCropByAlpha`　·　菜单 `♾️Mixlab/Image`

![ImageCropByAlpha ♾️Mixlab · 接线图](art/node-023.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `image` | `IMAGE` | 图像批次 |
| 必填 | `RGBA` | `RGBA` | — |
| 输出 1 | `IMAGE` | `IMAGE` | 列表 |
| 输出 2 | `MASK` | `MASK` | 列表 |
| 输出 3 | `AREA_MASK` | `MASK` | 列表 |
| 输出 4 | `x` | `INT` | 列表 |
| 输出 5 | `y` | `INT` | 列表 |
| 输出 6 | `width` | `INT` | 列表 |
| 输出 7 | `height` | `INT` | 列表 |

<a name="node-24"></a>

### LaMaInpainting ♾️Mixlab

工作流标识 `LaMaInpainting`　·　菜单 `♾️Mixlab/Image`

![LaMaInpainting ♾️Mixlab · 接线图](art/node-024.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `image` | `IMAGE` | 图像批次 |
| 必填 | `mask` | `MASK` | 遮罩 |
| 输出 1 | `IMAGE` | `IMAGE` | 列表 |

<a name="node-25"></a>

### Load Images From Path ♾️Mixlab

工作流标识 `LoadImagesFromPath`　·　菜单 `♾️Mixlab/Image`

![Load Images From Path ♾️Mixlab · 接线图](art/node-025.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `file_path` | `STRING` | 文本 |
| 可选 | `white_bg` | `COMBO` | 下拉选项 |
| 可选 | `sort_by` | `COMBO` | 下拉选项 |
| 可选 | `index_variable` | `INT` | -1 ～ 2048 |
| 可选 | `watcher` | `COMBO` | 下拉选项 |
| 可选 | `result` | `WATCHER` | — |
| 可选 | `prompt` | `PROMPT` | — |
| 可选 | `seed` | `*` | 通配类型 |
| 输出 1 | `image list` | `IMAGE` | 列表 |
| 输出 2 | `MASK` | `MASK` | 列表 |
| 输出 3 | `prompt_for_FloatingVideo` | `STRING` | 文本 |
| 输出 4 | `filepaths` | `STRING` | 列表 |

<a name="node-26"></a>

### Load Images From URL ♾️Mixlab

工作流标识 `LoadImagesFromURL`　·　菜单 `♾️Mixlab/Image`

![Load Images From URL ♾️Mixlab · 接线图](art/node-026.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `url` | `STRING` | 文本 |
| 可选 | `seed` | `*` | 通配类型 |
| 输出 1 | `images` | `IMAGE` | 列表 |
| 输出 2 | `masks` | `MASK` | 列表 |

<a name="node-27"></a>

### Load Images(base64) ♾️Mixlab

工作流标识 `LoadImagesToBatch`　·　菜单 `♾️Mixlab/Image`

![Load Images(base64) ♾️Mixlab · 接线图](art/node-027.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `images` | `IMAGEBASE64` | — |
| 输出 1 | `IMAGE` | `IMAGE` | 图像批次 |

<a name="node-28"></a>

### MiniCPM VQA Simple

工作流标识 `MiniCPM_VQA_Simple`　·　菜单 `♾️Mixlab/Image`

![MiniCPM VQA Simple · 接线图](art/node-028.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `images` | `IMAGE` | 图像批次 |
| 必填 | `text` | `STRING` | 文本 |
| 必填 | `seed` | `INT` | 整数 |
| 必填 | `extract_keywords` | `BOOLEAN` | 布尔值 |
| 必填 | `temperature` | `FLOAT` | 浮点数 |
| 必填 | `keep_model_loaded` | `BOOLEAN` | 布尔值 |
| 输出 1 | `result` | `STRING` | 文本 |
| 输出 2 | `keywords` | `STRING` | 文本 |

<a name="node-29"></a>

### MirroredImage ♾️Mixlab

工作流标识 `MirroredImage`　·　菜单 `♾️Mixlab/Image`

![MirroredImage ♾️Mixlab · 接线图](art/node-029.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `image` | `IMAGE` | 图像批次 |
| 输出 1 | `IMAGE` | `IMAGE` | 列表 |

<a name="node-30"></a>

### NoiseImage ♾️Mixlab

工作流标识 `NoiseImage`　·　菜单 `♾️Mixlab/Image`

![NoiseImage ♾️Mixlab · 接线图](art/node-030.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `width` | `INT` | 1 ～ 8192 |
| 必填 | `height` | `INT` | 1 ～ 8192 |
| 必填 | `noise_level` | `INT` | 0 ～ 8192 |
| 必填 | `color_hex` | `STRING` | 文本 |
| 输出 1 | `IMAGE` | `IMAGE` | 图像批次 |

[返回节点索引](../README.md#catalog)　·　[上一页](ports-02.md)　·　[下一页](ports-04.md)
