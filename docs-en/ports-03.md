# Mixlab Nodes · Node reference

[Node index](nodes.md) · [Previous](ports-02.md) · [Next](ports-04.md)

| Node | Workflow ID (class_type) | Required / optional | Outputs |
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

Workflow ID `ImageBatchToList_` · Menu `♾️Mixlab/Image`

![Image Batch To List ♾️Mixlab · wiring diagram](../docs-cn/art/node-021.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `image_batch` | `IMAGE` | Image batch |
| Output 1 | `image_list` | `IMAGE` | List |

<a name="node-22"></a>

### Image List To Batch ♾️Mixlab

Workflow ID `ImageListToBatch_` · Menu `♾️Mixlab/Image`

![Image List To Batch ♾️Mixlab · wiring diagram](../docs-cn/art/node-022.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `images` | `IMAGE` | Image batch |
| Output 1 | `IMAGE` | `IMAGE` | Image batch |

<a name="node-23"></a>

### ImageCropByAlpha ♾️Mixlab

Workflow ID `ImageCropByAlpha` · Menu `♾️Mixlab/Image`

![ImageCropByAlpha ♾️Mixlab · wiring diagram](../docs-cn/art/node-023.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `image` | `IMAGE` | Image batch |
| Required | `RGBA` | `RGBA` | — |
| Output 1 | `IMAGE` | `IMAGE` | List |
| Output 2 | `MASK` | `MASK` | List |
| Output 3 | `AREA_MASK` | `MASK` | List |
| Output 4 | `x` | `INT` | List |
| Output 5 | `y` | `INT` | List |
| Output 6 | `width` | `INT` | List |
| Output 7 | `height` | `INT` | List |

<a name="node-24"></a>

### LaMaInpainting ♾️Mixlab

Workflow ID `LaMaInpainting` · Menu `♾️Mixlab/Image`

![LaMaInpainting ♾️Mixlab · wiring diagram](../docs-cn/art/node-024.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `image` | `IMAGE` | Image batch |
| Required | `mask` | `MASK` | Mask |
| Output 1 | `IMAGE` | `IMAGE` | List |

<a name="node-25"></a>

### Load Images From Path ♾️Mixlab

Workflow ID `LoadImagesFromPath` · Menu `♾️Mixlab/Image`

![Load Images From Path ♾️Mixlab · wiring diagram](../docs-cn/art/node-025.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `file_path` | `STRING` | Text |
| Optional | `white_bg` | `COMBO` | Dropdown |
| Optional | `sort_by` | `COMBO` | Dropdown |
| Optional | `index_variable` | `INT` | -1 to 2048 |
| Optional | `watcher` | `COMBO` | Dropdown |
| Optional | `result` | `WATCHER` | — |
| Optional | `prompt` | `PROMPT` | — |
| Optional | `seed` | `*` | Wildcard |
| Output 1 | `image list` | `IMAGE` | List |
| Output 2 | `MASK` | `MASK` | List |
| Output 3 | `prompt_for_FloatingVideo` | `STRING` | Text |
| Output 4 | `filepaths` | `STRING` | List |

<a name="node-26"></a>

### Load Images From URL ♾️Mixlab

Workflow ID `LoadImagesFromURL` · Menu `♾️Mixlab/Image`

![Load Images From URL ♾️Mixlab · wiring diagram](../docs-cn/art/node-026.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `url` | `STRING` | Text |
| Optional | `seed` | `*` | Wildcard |
| Output 1 | `images` | `IMAGE` | List |
| Output 2 | `masks` | `MASK` | List |

<a name="node-27"></a>

### Load Images(base64) ♾️Mixlab

Workflow ID `LoadImagesToBatch` · Menu `♾️Mixlab/Image`

![Load Images(base64) ♾️Mixlab · wiring diagram](../docs-cn/art/node-027.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `images` | `IMAGEBASE64` | — |
| Output 1 | `IMAGE` | `IMAGE` | Image batch |

<a name="node-28"></a>

### MiniCPM VQA Simple

Workflow ID `MiniCPM_VQA_Simple` · Menu `♾️Mixlab/Image`

![MiniCPM VQA Simple · wiring diagram](../docs-cn/art/node-028.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `images` | `IMAGE` | Image batch |
| Required | `text` | `STRING` | Text |
| Required | `seed` | `INT` | Integer |
| Required | `extract_keywords` | `BOOLEAN` | Boolean |
| Required | `temperature` | `FLOAT` | Float |
| Required | `keep_model_loaded` | `BOOLEAN` | Boolean |
| Output 1 | `result` | `STRING` | Text |
| Output 2 | `keywords` | `STRING` | Text |

<a name="node-29"></a>

### MirroredImage ♾️Mixlab

Workflow ID `MirroredImage` · Menu `♾️Mixlab/Image`

![MirroredImage ♾️Mixlab · wiring diagram](../docs-cn/art/node-029.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `image` | `IMAGE` | Image batch |
| Output 1 | `IMAGE` | `IMAGE` | List |

<a name="node-30"></a>

### NoiseImage ♾️Mixlab

Workflow ID `NoiseImage` · Menu `♾️Mixlab/Image`

![NoiseImage ♾️Mixlab · wiring diagram](../docs-cn/art/node-030.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `width` | `INT` | 1 to 8192 |
| Required | `height` | `INT` | 1 to 8192 |
| Required | `noise_level` | `INT` | 0 to 8192 |
| Required | `color_hex` | `STRING` | Text |
| Output 1 | `IMAGE` | `IMAGE` | Image batch |

[Node index](nodes.md) · [Previous](ports-02.md) · [Next](ports-04.md)
