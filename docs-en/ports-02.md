# Mixlab Nodes · Node reference

[Node index](nodes.md) · [Previous](ports-01.md) · [Next](ports-03.md)

| Node | Workflow ID (class_type) | Required / optional | Outputs |
|:---|:---|---:|:---|
| [CreateSampler\_names ♾️Mixlab](#node-11) | `SamplerNames_` | 1 / 0 | `*` |
| [CreateSeedNode ♾️Mixlab](#node-12) | `Seed_` | 1 / 0 | `INT` |
| [LoraName ♾️Mixlab](#node-13) | `LoraNames_` | 1 / 0 | `*` · `STRING` |
| [ChatGPT &amp; Local LLM ♾️Mixlab](#node-14) | `ChatGPTOpenAI` | 6 / 3 | `STRING` |
| [Json Repair](#node-15) | `JsonRepair` | 2 / 1 | `STRING` |
| [LLM Siliconflow ♾️Mixlab](#node-16) | `SiliconflowLLM` | 7 / 1 | `STRING` |
| [SimulateDevDesignDiscussions ♾️Mixlab Podcast](#node-17) | `SimulateDevDesignDiscussions` | 3 / 3 | `STRING` |
| [Enhance Image ♾️Mixlab](#node-18) | `EnhanceImage` | 2 / 0 | `IMAGE` |
| [Get Image Size ♾️Mixlab](#node-19) | `GetImageSize_` | 1 / 1 | `INT` |
| [GradientImage ♾️Mixlab](#node-20) | `GradientImage` | 4 / 0 | `IMAGE` · `MASK` |

<a name="node-11"></a>

### CreateSampler\_names ♾️Mixlab

Workflow ID `SamplerNames_` · Menu `♾️Mixlab/Experiment`

![CreateSampler_names ♾️Mixlab · wiring diagram](../docs-cn/art/node-011.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `sampler_names` | `STRING` | Text |
| Output 1 | `sampler_names` | `*` | List |

<a name="node-12"></a>

### CreateSeedNode ♾️Mixlab

Workflow ID `Seed_` · Menu `♾️Mixlab/Experiment`

![CreateSeedNode ♾️Mixlab · wiring diagram](../docs-cn/art/node-012.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `seed` | `INT` | Integer |
| Output 1 | `seed` | `INT` | Integer |

This node can serve as a workflow output.

<a name="node-13"></a>

### LoraName ♾️Mixlab

Workflow ID `LoraNames_` · Menu `♾️Mixlab/Experiment`

![LoraName ♾️Mixlab · wiring diagram](../docs-cn/art/node-013.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `lora_names` | `STRING` | Text |
| Output 1 | `lora_names` | `*` | List |
| Output 2 | `prompt` | `STRING` | List |

<a name="node-14"></a>

### ChatGPT &amp; Local LLM ♾️Mixlab

Workflow ID `ChatGPTOpenAI` · Menu `♾️Mixlab/GPT`

![ChatGPT & Local LLM ♾️Mixlab · wiring diagram](../docs-cn/art/node-014.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `prompt` | `STRING` | Text |
| Required | `system_content` | `STRING` | Text |
| Required | `model` | `COMBO` | Dropdown |
| Required | `seed` | `INT` | Integer |
| Required | `context_size` | `INT` | 0 to 30 |
| Required | `api_url` | `COMBO` | Dropdown |
| Optional | `api_key` | `STRING` | Connected input |
| Optional | `custom_model_name` | `STRING` | Connected input |
| Optional | `custom_api_url` | `STRING` | Connected input |
| Output 1 | `text` | `STRING` | Text |
| Output 2 | `messages` | `STRING` | Text |
| Output 3 | `session_history` | `STRING` | Text |

<a name="node-15"></a>

### Json Repair

Workflow ID `JsonRepair` · Menu `♾️Mixlab/GPT`

![Json Repair · wiring diagram](../docs-cn/art/node-015.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `json_string` | `STRING` | Connected input |
| Required | `key` | `STRING` | Text |
| Optional | `json_string2` | `STRING` | Connected input |
| Output 1 | `json_string` | `STRING` | Text |
| Output 2 | `value` | `STRING` | Text |

<a name="node-16"></a>

### LLM Siliconflow ♾️Mixlab

Workflow ID `SiliconflowLLM` · Menu `♾️Mixlab/GPT`

![LLM Siliconflow ♾️Mixlab · wiring diagram](../docs-cn/art/node-016.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `api_key` | `STRING` | Connected input |
| Required | `prompt` | `STRING` | Text |
| Required | `system_content` | `STRING` | Text |
| Required | `model` | `COMBO` | Dropdown |
| Required | `seed` | `INT` | Integer |
| Required | `context_size` | `INT` | 0 to 30 |
| Required | `max_tokens` | `INT` | 512 to 200000 |
| Optional | `custom_model_name` | `STRING` | Connected input |
| Output 1 | `text` | `STRING` | Text |
| Output 2 | `messages` | `STRING` | Text |
| Output 3 | `session_history` | `STRING` | Text |

<a name="node-17"></a>

### SimulateDevDesignDiscussions ♾️Mixlab Podcast

Workflow ID `SimulateDevDesignDiscussions` · Menu `♾️Mixlab/GPT`

![SimulateDevDesignDiscussions ♾️Mixlab Podcast · wiring diagram](../docs-cn/art/node-017.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `subject` | `STRING` | Text |
| Required | `model` | `COMBO` | Dropdown |
| Required | `api_url` | `COMBO` | Dropdown |
| Optional | `api_key` | `STRING` | Connected input |
| Optional | `custom_model_name` | `STRING` | Connected input |
| Optional | `custom_api_url` | `STRING` | Connected input |
| Output 1 | `text` | `STRING` | Text |

<a name="node-18"></a>

### Enhance Image ♾️Mixlab

Workflow ID `EnhanceImage` · Menu `♾️Mixlab/Image`

![Enhance Image ♾️Mixlab · wiring diagram](../docs-cn/art/node-018.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `image` | `IMAGE` | Image batch |
| Required | `contrast` | `FLOAT` | 0 to 10 |
| Output 1 | `IMAGE` | `IMAGE` | List |

<a name="node-19"></a>

### Get Image Size ♾️Mixlab

Workflow ID `GetImageSize_` · Menu `♾️Mixlab/Image`

![Get Image Size ♾️Mixlab · wiring diagram](../docs-cn/art/node-019.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `image` | `IMAGE` | Image batch |
| Optional | `min_width` | `INT` | 1 to 2048 |
| Output 1 | `width` | `INT` | Integer |
| Output 2 | `height` | `INT` | Integer |
| Output 3 | `min_width` | `INT` | Integer |
| Output 4 | `min_height` | `INT` | Integer |

<a name="node-20"></a>

### GradientImage ♾️Mixlab

Workflow ID `GradientImage` · Menu `♾️Mixlab/Image`

![GradientImage ♾️Mixlab · wiring diagram](../docs-cn/art/node-020.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `width` | `INT` | 1 to 8192 |
| Required | `height` | `INT` | 1 to 8192 |
| Required | `start_color_hex` | `STRING` | Text |
| Required | `end_color_hex` | `STRING` | Text |
| Output 1 | `IMAGE` | `IMAGE` | Image batch |
| Output 2 | `MASK` | `MASK` | Mask |

[Node index](nodes.md) · [Previous](ports-01.md) · [Next](ports-03.md)
