# Mixlab Nodes · Node reference

[Node index](nodes.md) · [Previous](ports-08.md) · [Next](ports-10.md)

| Node | Workflow ID (class_type) | Required / optional | Outputs |
|:---|:---|---:|:---|
| [TESTNODE\_TOKEN ♾️Mixlab](#node-81) | `TESTNODE_TOKEN` | 2 / 0 | `STRING` |
| [Character In Text](#node-82) | `CharacterInText` | 3 / 0 | `INT` |
| [JoinWithDelimiter](#node-83) | `JoinWithDelimiter` | 2 / 0 | `STRING` |
| [Show Text ♾️MixlabApp](#node-84) | `ShowTextForGPT` | 1 / 1 | `STRING` |
| [Text Split By Delimiter](#node-85) | `TextSplitByDelimiter` | 5 / 0 | `STRING` |
| [TextToNumber](#node-86) | `TextToNumber` | 3 / 1 | `INT` |
| [DynamicDelayByText ♾️Mixlab](#node-87) | `DynamicDelayProcessor` | 1 / 5 | `*` |
| [List Switch By Index ♾️Mixlab](#node-88) | `SwitchByIndex` | 2 / 2 | `*` · `INT` |
| [Math Operation ♾️Mixlab](#node-89) | `MultiplicationNode` | 3 / 0 | `FLOAT` · `INT` |
| [Split List ♾️Mixlab](#node-90) | `ListSplit_` | 3 / 1 | `*` |

<a name="node-81"></a>

### TESTNODE\_TOKEN ♾️Mixlab

Workflow ID `TESTNODE_TOKEN` · Menu `♾️Mixlab/Test`

![TESTNODE_TOKEN ♾️Mixlab · wiring diagram](../docs-cn/art/node-081.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `text` | `STRING` | Connected input |
| Required | `clip` | `CLIP` | Text encoder |
| Output 1 | `STRING` | `STRING` | Text |

This node can serve as a workflow output.

<a name="node-82"></a>

### Character In Text

Workflow ID `CharacterInText` · Menu `♾️Mixlab/Text`

![Character In Text · wiring diagram](../docs-cn/art/node-082.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `text` | `STRING` | Text |
| Required | `character` | `STRING` | Text |
| Required | `start_index` | `INT` | 0 to 1024 |
| Output 1 | `INT` | `INT` | Integer |

<a name="node-83"></a>

### JoinWithDelimiter

Workflow ID `JoinWithDelimiter` · Menu `♾️Mixlab/Text`

![JoinWithDelimiter · wiring diagram](../docs-cn/art/node-083.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `text_list` | `*` | Wildcard |
| Required | `delimiter` | `COMBO` | Dropdown |
| Output 1 | `STRING` | `STRING` | Text |

<a name="node-84"></a>

### Show Text ♾️MixlabApp

Workflow ID `ShowTextForGPT` · Menu `♾️Mixlab/Text`

![Show Text ♾️MixlabApp · wiring diagram](../docs-cn/art/node-084.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `text` | `STRING` | Connected input |
| Optional | `output_dir` | `STRING` | Connected input |
| Output 1 | `STRING` | `STRING` | List |

This node can serve as a workflow output.

<a name="node-85"></a>

### Text Split By Delimiter

Workflow ID `TextSplitByDelimiter` · Menu `♾️Mixlab/Text`

![Text Split By Delimiter · wiring diagram](../docs-cn/art/node-085.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `text` | `STRING` | Text |
| Required | `delimiter` | `STRING` | Text |
| Required | `start_index` | `INT` | 0 to 1000 |
| Required | `skip_every` | `INT` | 0 to 10 |
| Required | `max_count` | `INT` | 1 to 1000 |
| Output 1 | `STRING` | `STRING` | List |

<a name="node-86"></a>

### TextToNumber

Workflow ID `TextToNumber` · Menu `♾️Mixlab/Text`

![TextToNumber · wiring diagram](../docs-cn/art/node-086.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `text` | `STRING` | Text |
| Required | `random_number` | `COMBO` | Dropdown |
| Required | `max_num` | `INT` | Integer |
| Optional | `seed` | `*` | Wildcard |
| Output 1 | `INT` | `INT` | Integer |

<a name="node-87"></a>

### DynamicDelayByText ♾️Mixlab

Workflow ID `DynamicDelayProcessor` · Menu `♾️Mixlab/Utils`

![DynamicDelayByText ♾️Mixlab · wiring diagram](../docs-cn/art/node-087.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `delay_seconds` | `INT` | 0 to 1000000 |
| Optional | `any_input` | `*` | Wildcard |
| Optional | `delay_by_text` | `STRING` | Text |
| Optional | `words_per_seconds` | `FLOAT` | 0.0 to 1000.0 |
| Optional | `replace_output` | `COMBO` | Dropdown |
| Optional | `replace_value` | `INT` | 0 to 1000000 |
| Output 1 | `output` | `*` | Wildcard |

<a name="node-88"></a>

### List Switch By Index ♾️Mixlab

Workflow ID `SwitchByIndex` · Menu `♾️Mixlab/Utils`

![List Switch By Index ♾️Mixlab · wiring diagram](../docs-cn/art/node-088.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `index` | `INT` | -1 to 1000 |
| Required | `flat` | `COMBO` | Dropdown |
| Optional | `A` | `*` | Wildcard |
| Optional | `B` | `*` | Wildcard |
| Output 1 | `list` | `*` | List |
| Output 2 | `count` | `INT` | Integer |

<a name="node-89"></a>

### Math Operation ♾️Mixlab

Workflow ID `MultiplicationNode` · Menu `♾️Mixlab/Utils`

![Math Operation ♾️Mixlab · wiring diagram](../docs-cn/art/node-089.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `numberA` | `*` | Wildcard |
| Required | `multiply_by` | `FLOAT` | Float |
| Required | `add_by` | `FLOAT` | Float |
| Output 1 | `FLOAT` | `FLOAT` | Float |
| Output 2 | `INT` | `INT` | Integer |

<a name="node-90"></a>

### Split List ♾️Mixlab

Workflow ID `ListSplit_` · Menu `♾️Mixlab/Utils`

![Split List ♾️Mixlab · wiring diagram](../docs-cn/art/node-090.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `chunk_size` | `INT` | Integer |
| Required | `transition_size` | `INT` | Integer |
| Required | `index` | `INT` | Integer |
| Optional | `A` | `*` | Wildcard |
| Output 1 | `B` | `*` | List |

[Node index](nodes.md) · [Previous](ports-08.md) · [Next](ports-10.md)
