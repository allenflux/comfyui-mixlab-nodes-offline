# Mixlab Nodes · Node reference

[Node index](nodes.md) · [Previous](ports-07.md) · [Next](ports-09.md)

| Node | Workflow ID (class_type) | Required / optional | Outputs |
|:---|:---|---:|:---|
| [Prompt Slide ♾️Mixlab](#node-71) | `PromptSlide` | 2 / 0 | `STRING` |
| [PromptSimplification ♾️Mixlab](#node-72) | `PromptSimplification` | 2 / 0 | `STRING` |
| [Random Prompt ♾️Mixlab](#node-73) | `RandomPrompt` | 4 / 1 | `STRING` |
| [Floating Video ♾️Mixlab](#node-74) | `FloatingVideo` | 1 / 0 | Output node |
| [Screen Share ♾️Mixlab](#node-75) | `ScreenShare` | 2 / 3 | `IMAGE` · `STRING` · `FLOAT` … |
| [Apply VisualStyle Prompting ♾️Mixlab](#node-76) | `ApplyVisualStylePrompting_` | 10 / 0 | `MODEL` · `CONDITIONING` · `LATENT` |
| [StyleAligned Batch Align ♾️Mixlab](#node-77) | `StyleAlignedBatchAlign_` | 4 / 0 | `MODEL` |
| [StyleAligned Reference Sampler ♾️Mixlab](#node-78) | `StyleAlignedReferenceSampler_` | 15 / 0 | `LATENT` |
| [StyleAligned Sample Reference Latents ♾️Mixlab](#node-79) | `StyleAlignedSampleReferenceLatents_` | 10 / 0 | `STEP_LATENTS` · `LATENT` |
| [TESTNODE\_ ♾️Mixlab](#node-80) | `TESTNODE_` | 1 / 0 | `*` |

<a name="node-71"></a>

### Prompt Slide ♾️Mixlab

Workflow ID `PromptSlide` · Menu `♾️Mixlab/Prompt`

![Prompt Slide ♾️Mixlab · wiring diagram](../docs-cn/art/node-071.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `prompt_keyword` | `STRING` | Text |
| Required | `weight` | `FLOAT` | -3 to 3 |
| Output 1 | `prompt` | `STRING` | Text |

<a name="node-72"></a>

### PromptSimplification ♾️Mixlab

Workflow ID `PromptSimplification` · Menu `♾️Mixlab/Prompt`

![PromptSimplification ♾️Mixlab · wiring diagram](../docs-cn/art/node-072.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `prompt` | `STRING` | Text |
| Required | `length` | `INT` | 1 to 100 |
| Output 1 | `prompts` | `STRING` | List |

This node can serve as a workflow output.

<a name="node-73"></a>

### Random Prompt ♾️Mixlab

Workflow ID `RandomPrompt` · Menu `♾️Mixlab/Prompt`

![Random Prompt ♾️Mixlab · wiring diagram](../docs-cn/art/node-073.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `max_count` | `INT` | 1 to 1000 |
| Required | `mutable_prompt` | `STRING` | Text |
| Required | `immutable_prompt` | `STRING` | Text |
| Required | `random_sample` | `COMBO` | Dropdown |
| Optional | `seed` | `*` | Wildcard |
| Output 1 | `STRING` | `STRING` | List |

This node can serve as a workflow output.

<a name="node-74"></a>

### Floating Video ♾️Mixlab

Workflow ID `FloatingVideo` · Menu `♾️Mixlab/Screen`

![Floating Video ♾️Mixlab · wiring diagram](../docs-cn/art/node-074.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `image` | `IMAGE` | Image batch |

This node can serve as a workflow output.

<a name="node-75"></a>

### Screen Share ♾️Mixlab

Workflow ID `ScreenShare` · Menu `♾️Mixlab/Screen`

![Screen Share ♾️Mixlab · wiring diagram](../docs-cn/art/node-075.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `image_base64` | `CHEESE` | — |
| Required | `refresh_rate` | `INT` | Integer |
| Optional | `prompt` | `PROMPT` | — |
| Optional | `slide` | `SLIDE` | — |
| Optional | `seed` | `SEED` | — |
| Output 1 | `current frame (image)` | `IMAGE` | Image batch |
| Output 2 | `prompt` | `STRING` | Text |
| Output 3 | `denoise (float)` | `FLOAT` | Float |
| Output 4 | `seed (int)` | `INT` | Integer |

<a name="node-76"></a>

### Apply VisualStyle Prompting ♾️Mixlab

Workflow ID `ApplyVisualStylePrompting_` · Menu `♾️Mixlab/Style`

![Apply VisualStyle Prompting ♾️Mixlab · wiring diagram](../docs-cn/art/node-076.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `reference_image` | `IMAGE` | Image batch |
| Required | `reference_image_text` | `STRING` | Text |
| Required | `model` | `MODEL` | Diffusion model |
| Required | `clip` | `CLIP` | Text encoder |
| Required | `vae` | `VAE` | VAE |
| Required | `positive` | `CONDITIONING` | Conditioning |
| Required | `negative` | `CONDITIONING` | Conditioning |
| Required | `enabled` | `BOOLEAN` | Boolean |
| Required | `denoise` | `FLOAT` | 0.0 to 1.0 |
| Required | `batch_size` | `INT` | 1 to 4096 |
| Output 1 | `model` | `MODEL` | Diffusion model |
| Output 2 | `positive` | `CONDITIONING` | Conditioning |
| Output 3 | `negative` | `CONDITIONING` | Conditioning |
| Output 4 | `latents` | `LATENT` | Latent samples |

<a name="node-77"></a>

### StyleAligned Batch Align ♾️Mixlab

Workflow ID `StyleAlignedBatchAlign_` · Menu `♾️Mixlab/Style`

![StyleAligned Batch Align ♾️Mixlab · wiring diagram](../docs-cn/art/node-077.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `model` | `MODEL` | Diffusion model |
| Required | `share_norm` | `COMBO` | Dropdown |
| Required | `share_attn` | `COMBO` | Dropdown |
| Required | `scale` | `FLOAT` | 0 to 1.0 |
| Output 1 | `MODEL` | `MODEL` | Diffusion model |

<a name="node-78"></a>

### StyleAligned Reference Sampler ♾️Mixlab

Workflow ID `StyleAlignedReferenceSampler_` · Menu `♾️Mixlab/Style`

![StyleAligned Reference Sampler ♾️Mixlab · wiring diagram](../docs-cn/art/node-078.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `ref_latents` | `STEP_LATENTS` | — |
| Required | `reference_image_text` | `STRING` | Text |
| Required | `model` | `MODEL` | Diffusion model |
| Required | `clip` | `CLIP` | Text encoder |
| Required | `positive` | `CONDITIONING` | Conditioning |
| Required | `negative` | `CONDITIONING` | Conditioning |
| Required | `share_norm` | `COMBO` | Dropdown |
| Required | `share_attn` | `COMBO` | Dropdown |
| Required | `scale` | `FLOAT` | 0 to 2.0 |
| Required | `batch_size` | `INT` | 1 to 8 |
| Required | `seed` | `INT` | Integer |
| Required | `steps` | `INT` | 1 to 10000 |
| Required | `cfg` | `FLOAT` | 0.0 to 100.0 |
| Required | `scheduler` | `COMBO` | Dropdown |
| Required | `denoise` | `FLOAT` | 0.0 to 1.0 |
| Output 1 | `output` | `LATENT` | Latent samples |
| Output 2 | `denoised_output` | `LATENT` | Latent samples |

<a name="node-79"></a>

### StyleAligned Sample Reference Latents ♾️Mixlab

Workflow ID `StyleAlignedSampleReferenceLatents_` · Menu `♾️Mixlab/Style`

![StyleAligned Sample Reference Latents ♾️Mixlab · wiring diagram](../docs-cn/art/node-079.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `reference_image` | `IMAGE` | Image batch |
| Required | `positive` | `CONDITIONING` | Conditioning |
| Required | `negative` | `CONDITIONING` | Conditioning |
| Required | `model` | `MODEL` | Diffusion model |
| Required | `vae` | `VAE` | VAE |
| Required | `seed` | `INT` | Integer |
| Required | `steps` | `INT` | 1 to 10000 |
| Required | `cfg` | `FLOAT` | 0.0 to 100.0 |
| Required | `scheduler` | `COMBO` | Dropdown |
| Required | `denoise` | `FLOAT` | 0.0 to 1.0 |
| Output 1 | `ref_latents` | `STEP_LATENTS` | — |
| Output 2 | `noised_output` | `LATENT` | Latent samples |

<a name="node-80"></a>

### TESTNODE\_ ♾️Mixlab

Workflow ID `TESTNODE_` · Menu `♾️Mixlab/Test`

![TESTNODE_ ♾️Mixlab · wiring diagram](../docs-cn/art/node-080.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `ANY` | `*` | Wildcard |
| Output 1 | `*` | `*` | List |

This node can serve as a workflow output.

[Node index](nodes.md) · [Previous](ports-07.md) · [Next](ports-09.md)
