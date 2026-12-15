# Mixlab Nodes

[简体中文](README.md) · English

## About

Draw masks interactively, composite images, and compare frames side by side. Mixlab also includes depth previews and audio analysis.

**Features**

- Edit masks directly on the image
- Adjust foreground position, scale, and multiply blending
- Compare before and after frames in one preview

<a name="catalog"></a>

[Browse all 96 nodes and wiring diagrams](docs-en/nodes.md)

## Examples

<details>
<summary>Draw a mask and compare the composite</summary>

1. Load the background and foreground.
2. Draw the mask interactively.
3. Composite the selected area.
4. Compare the frames side by side.

Nodes · [Edit Mask ♾️Mixlab](docs-en/ports-06.md#node-54) · [Composite Images ♾️Mixlab](docs-en/ports-05.md#node-46) · [Comparing Two Frames ♾️Mixlab](docs-en/ports-07.md#node-63)

![Draw a mask and compare the composite (Chinese diagram)](docs-cn/art/workflow.svg)

![Edit Mask ♾️Mixlab wiring diagram](docs-cn/art/node-054.svg)

</details>

<details>
<summary>Mirror an image batch</summary>

With `batch_size` set to `2`, the mirror operation applies to both solid-color images.

Example node · [MirroredImage ♾️Mixlab](docs-en/ports-03.md#node-29)

![Mirror an image batch](docs-cn/art/node-029.svg)

</details>

<details>
<summary>Generate variations on a scene prompt</summary>

![Generate variations on a scene prompt](assets/randomPrompt.png)

</details>

## ComfyUI workflow

[Mirror an image batch · API JSON](https://github.com/allenflux/comfyui-workflow-checks/blob/main/workflows/148-mirror-batch.json)

The preview should measure `96 × 64` pixels.

[Paint a mask for BrushNet inpainting · JSON](workflow/edit-mask-workflow.json)

<a name="install"></a>

## Installation

Install [ComfyUI](https://github.com/Comfy-Org/ComfyUI) and `comfy-cli`, then configure the CLI to use the registry that hosts this version.

```bash
comfy node install comfyui-mixlab-nodes-offline@0.47.0 --mode local --no-deps --exit-on-fail
```

`--no-deps` skips dependency installation. The package uses the libraries in the image and the bundle. Restart ComfyUI, double-click the canvas and search for `Composite Images ♾️Mixlab`.

Reference environment · Linux x86_64 · Python 3.12 · ComfyUI 0.48.1

---

[Packaging](PACKAGING.md) · [License](LICENSE) · [Original documentation](README.md#original)
