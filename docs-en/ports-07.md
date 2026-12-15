# Mixlab Nodes · Node reference

[Node index](nodes.md) · [Previous](ports-06.md) · [Next](ports-08.md)

| Node | Workflow ID (class_type) | Required / optional | Outputs |
|:---|:---|---:|:---|
| [Smooth Mask ♾️Mixlab](#node-61) | `SmoothMask` | 2 / 0 | `MASK` |
| [Splitting a long image into sections](#node-62) | `SplitLongMask` | 2 / 0 | `MASK` |
| [Comparing Two Frames ♾️Mixlab](#node-63) | `ComparingTwoFrames_` | 2 / 0 | Output node |
| [Create Json](#node-64) | `CreateJsonNode` | 3 / 1 | `STRING` |
| [Output Prompt and Image ♾️Mixlab](#node-65) | `PromptImage` | 3 / 0 | `STRING` |
| [Save Image Output ♾️Mixlab](#node-66) | `SaveImageAndMetadata_` | 3 / 0 | Output node |
| [Save Image To Local ♾️Mixlab](#node-67) | `SaveImageToLocal` | 2 / 0 | Output node |
| [Clip Interrogator ♾️Mixlab](#node-68) | `ClipInterrogator` | 3 / 0 | `STRING` |
| [Embedding Prompt ♾️Mixlab](#node-69) | `EmbeddingPrompt` | 2 / 0 | `STRING` |
| [GLIGEN TextBox Apply ♾️Mixlab](#node-70) | `GLIGENTextBoxApply_Advanced` | 8 / 1 | `CONDITIONING` · `STRING` |

<a name="node-61"></a>

### Smooth Mask ♾️Mixlab

Workflow ID `SmoothMask` · Menu `♾️Mixlab/Mask`

![Smooth Mask ♾️Mixlab · wiring diagram](../docs-cn/art/node-061.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `mask` | `MASK` | Mask |
| Required | `smoothness` | `INT` | 0 to 150 |
| Output 1 | `MASK` | `MASK` | Mask |

<a name="node-62"></a>

### Splitting a long image into sections

Workflow ID `SplitLongMask` · Menu `♾️Mixlab/Mask`

![Splitting a long image into sections · wiring diagram](../docs-cn/art/node-062.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `long_mask` | `MASK` | Mask |
| Required | `count` | `INT` | 1 to 1024 |
| Output 1 | `MASK` | `MASK` | List |

<a name="node-63"></a>

### Comparing Two Frames ♾️Mixlab

Workflow ID `ComparingTwoFrames_` · Menu `♾️Mixlab/Output`

![Comparing Two Frames ♾️Mixlab · wiring diagram](../docs-cn/art/node-063.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `before_image` | `IMAGE` | Image batch |
| Required | `after_image` | `IMAGE` | Image batch |

This node can serve as a workflow output.

<a name="node-64"></a>

### Create Json

Workflow ID `CreateJsonNode` · Menu `♾️Mixlab/Output`

![Create Json · wiring diagram](../docs-cn/art/node-064.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `key` | `STRING` | Text |
| Required | `value` | `*` | Wildcard |
| Required | `save` | `BOOLEAN` | Boolean |
| Optional | `json_str` | `STRING` | Connected input |
| Output 1 | `json_str` | `STRING` | Text |

This node can serve as a workflow output.

<a name="node-65"></a>

### Output Prompt and Image ♾️Mixlab

Workflow ID `PromptImage` · Menu `♾️Mixlab/Output`

![Output Prompt and Image ♾️Mixlab · wiring diagram](../docs-cn/art/node-065.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `prompts` | `STRING` | Text |
| Required | `images` | `IMAGE` | Image batch |
| Required | `save_to_image` | `COMBO` | Dropdown |
| Output 1 | `json_str` | `STRING` | Text |

This node can serve as a workflow output.

<a name="node-66"></a>

### Save Image Output ♾️Mixlab

Workflow ID `SaveImageAndMetadata_` · Menu `♾️Mixlab/Output`

![Save Image Output ♾️Mixlab · wiring diagram](../docs-cn/art/node-066.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `images` | `IMAGE` | Image batch |
| Required | `filename_prefix` | `STRING` | Text |
| Required | `metadata` | `COMBO` | Dropdown |

This node can serve as a workflow output.

<a name="node-67"></a>

### Save Image To Local ♾️Mixlab

Workflow ID `SaveImageToLocal` · Menu `♾️Mixlab/Output`

![Save Image To Local ♾️Mixlab · wiring diagram](../docs-cn/art/node-067.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `images` | `IMAGE` | Image batch |
| Required | `file_path` | `STRING` | Text |

This node can serve as a workflow output.

<a name="node-68"></a>

### Clip Interrogator ♾️Mixlab

Workflow ID `ClipInterrogator` · Menu `♾️Mixlab/Prompt`

![Clip Interrogator ♾️Mixlab · wiring diagram](../docs-cn/art/node-068.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `image` | `IMAGE` | Image batch |
| Required | `prompt_mode` | `COMBO` | Dropdown |
| Required | `image_analysis` | `COMBO` | Dropdown |
| Output 1 | `prompt` | `STRING` | List |
| Output 2 | `random_samples` | `STRING` | List |

This node can serve as a workflow output.

<a name="node-69"></a>

### Embedding Prompt ♾️Mixlab

Workflow ID `EmbeddingPrompt` · Menu `♾️Mixlab/Prompt`

![Embedding Prompt ♾️Mixlab · wiring diagram](../docs-cn/art/node-069.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `embedding` | `COMBO` | Dropdown |
| Required | `weight` | `FLOAT` | -2 to 2 |
| Output 1 | `STRING` | `STRING` | Text |

<a name="node-70"></a>

### GLIGEN TextBox Apply ♾️Mixlab

Workflow ID `GLIGENTextBoxApply_Advanced` · Menu `♾️Mixlab/Prompt`

![GLIGEN TextBox Apply ♾️Mixlab · wiring diagram](../docs-cn/art/node-070.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `conditioning` | `CONDITIONING` | Conditioning |
| Required | `clip` | `CLIP` | Text encoder |
| Required | `gligen_textbox_model` | `GLIGEN` | — |
| Required | `grids` | `_GRID` | — |
| Required | `labels` | `STRING` | Connected input |
| Required | `index` | `INT` | -1 to 300 |
| Required | `max_size` | `INT` | 1 to 300 |
| Required | `random_shuffle` | `COMBO` | Dropdown |
| Optional | `seed` | `*` | Wildcard |
| Output 1 | `CONDITIONING` | `CONDITIONING` | Conditioning |
| Output 2 | `label` | `STRING` | Text |

[Node index](nodes.md) · [Previous](ports-06.md) · [Next](ports-08.md)
