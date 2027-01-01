# fastplotlibdawn

`fastplotlibdawn` is a fork of [fastplotlib](https://github.com/fastplotlib/fastplotlib) that runs on
[Dawn](https://dawn.googlesource.com/dawn), Google's WebGPU implementation,
through [wgpudawn](https://github.com/hmaarrfk/wgpudawn) instead of wgpu-py.
All credit for the design and nearly all of the code goes to the authors of
fastplotlib.

* The API is that of fastplotlib; only the name of the package differs:
  `import fastplotlibdawn as fpl`. Its [documentation](https://www.fastplotlib.org) applies.
* It can be installed next to `fastplotlib`: the two share no modules.
* It is one of four packages that are made to be used together: `wgpudawn`,
  `rendercanvasdawn`, `pygfxdawn` and `fastplotlibdawn`. Do not mix them with
  objects from `wgpu`, `rendercanvas`, `pygfx` or `fastplotlib`.
* It needs Python 3.14 or newer.

The rest of this page is the README of fastplotlib, with the names changed.

---

<p align="center">
<img src="https://github.com/fastplotlib/fastplotlib/blob/main/docs/source/fastplotlib_logo.svg" height="220" alt="logo">
</p>

---

<p align="center">
  <a href="https://github.com/fastplotlib/fastplotlib#installation"><b>Installation</b></a> |
  <a href="https://github.com/kushalkolar/fastplotlib#graphics-drivers"><b>GPU Drivers</b></a> |
  <a href="https://github.com/fastplotlib/fastplotlib#documentation"><b>Documentation</b></a> |
  <a href="https://github.com/kushalkolar/fastplotlib#examples"><b>Examples</b></a> |
  <a href="https://github.com/kushalkolar/fastplotlib#heart-contributing"><b>Contributing</b></a>
</p>

Next-gen plotting library built using the [`pygfxdawn`](https://github.com/pygfx/pygfx) rendering engine that utilizes [Vulkan](https://en.wikipedia.org/wiki/Vulkan), [DX12](https://en.wikipedia.org/wiki/DirectX#DirectX_12), or [Metal](https://developer.apple.com/metal/) via WGPU, so it is very fast! `fastplotlibdawn` is an expressive plotting library that enables rapid prototyping for large scale exploratory scientific visualization.

<div align="center">
  <img src=https://github.com/user-attachments/assets/5c6bede6-e0cb-4867-bb9b-f86cc5e98619 width="1000" /> 
</div>

> **Note:**
> `fastplotlibdawn` is currently in the **late alpha stage**, but you're welcome to use it or contribute! See our [Roadmap](https://github.com/kushalkolar/fastplotlib/issues/55). Also, see this for a discussion on API stability: https://github.com/fastplotlib/fastplotlib/issues/121

# What are *some* things I can do with `fastplotlibdawn`?

- GPU-accelerated visualization

- interactive visualization via an intuitive and expressive API

- rapid prototyping and algorithm design

- easy exploration and fast rendering of large-scale data

- design, develop, evaluate, and ship machine learning models

- create visualizations for real-time acquisition systems for scientific instruments (cameras, etc.)

# Supported frameworks

`fastplotlibdawn` can run on anything that [`pygfxdawn`](https://github.com/pygfx/pygfx) can also run, this includes:

:heavy_check_mark: `Jupyter lab`, using [`jupyter_rfb`](https://github.com/vispy/jupyter_rfb)\
:heavy_check_mark: `PyQt` and `PySide`\
:heavy_check_mark: `glfw`\
:heavy_check_mark: `wxPython`

Write your code once and run it anywhere. Whether you are using `Qt`, `glfw`, `jupyter lab`, or doing offscreen rendering, `fastplotlibdawn` works across all major platforms (Linux, Windows, Mac OS X) :smile: See the [FAQ](https://www.fastplotlib.org/ver/dev/user_guide/faq.html) for more details on where and how you can use `fastplotlibdawn`.

# Documentation

http://www.fastplotlib.org/ver/dev

Questions, issues, ideas? You are welcome to post an [issue](https://github.com/fastplotlib/fastplotlib/issues) or post on the [discussion forum](https://github.com/fastplotlib/fastplotlib/discussions)! :smiley: 

# Installation

To install use pip:

### With imgui support (recommended)

Without jupyterlab support, install desired GUI framework such as glfw, PyQt6, or PySide6 separately.

    pip install -U "fastplotlibdawn[imgui]"

With jupyterlab support.

    pip install -U "fastplotlibdawn[notebook,imgui]"

### Without imgui

Minimal, install desired GUI library such as PyQt6, PySide6, or glfw separately.

    pip install fastplotlibdawn

With jupyterlab support only.

    pip install -U "fastplotlibdawn[notebook]"

Fastplotlib is also available on conda-forge. For imgui support you will need to separately install `imgui-bundle`, and for jupyterlab you will need to install `jupyter-rfb` and `simplejpeg` which are all available on conda-forge.


> **Note:**
> `fastplotlibdawn` and `pygfxdawn` are fast evolving projects, the version available through pip might be outdated, you will need to follow the "For developers" instructions below if you want the latest features. You can find the release history here: https://github.com/fastplotlib/fastplotlib/releases

### For developers

Make sure you have [git-lfs](https://github.com/git-lfs/git-lfs#installing) installed.

```bash
git clone https://github.com/fastplotlib/fastplotlib.git
cd fastplotlibdawn

# install all extras in place
pip install -e ".[notebook,docs,tests,imgui]"

# install latest pygfxdawn
pip install git+https://github.com/pygfx/pygfx.git@main
```

See [Contributing](https://github.com/fastplotlib/fastplotlib?tab=readme-ov-file#heart-contributing) for more details on development

# Examples

Examples gallery: http://fastplotlib.org/ver/dev/_gallery/index.html

User guide: http://fastplotlib.org/ver/dev/user_guide/guide.html

`fastplotlibdawn` code is identical across notebook (`jupyterlab`), and desktop use with `Qt`/`PySide` or `glfw`. 

**Notebooks**

The `quickstart.ipynb` tutorial notebook is a great way to get familiar with the API: https://github.com/fastplotlib/fastplotlib/tree/main/examples/notebooks/quickstart.ipynb

# GPU drivers and requirements

Generally if your GPU is from 2017 or later it should be fine. Modern integrated graphics are usually fine for many use cases. The exact requirements will depend on how complex your visualization is and how many objects you need to render.

More detailed information on GPUs and drivers is here: http://fastplotlib.org/ver/dev/user_guide/gpu.html

For more detailed information, such as use on cloud computing infrastructure, see the WGPU docs: https://wgpu-py.readthedocs.io/en/stable/start.html#cloud-compute

# Contributing :heart:

We welcome contributions! See the contributing guide: https://github.com/fastplotlib/fastplotlib/blob/main/CONTRIBUTING.md

You can also take a look at our [**Roadmap for 2026**](https://github.com/fastplotlib/fastplotlib/issues/55) and [**Issues**](https://github.com/fastplotlib/fastplotlib/issues) for ideas on how to contribute!

# Developers :brain:

- [**Kushal Kolar**](https://github.com/kushalkolar)

- [**Caitlin Lewis**](https://github.com/clewis7)

- [**Almar Klein**](https://github.com/almarklein)

- [**Amol Pasarkar**](https://github.com/apasarkar)

A special thanks to all of the `pygfxdawn` developers and the amazing work they have done. 

# Sponsors and Scientific Collaborators

Fastplotlib is free and open source. We would like to thank the following institutions for helping to support fastplotlibdawn over the past few years.

- UNC Chapel Hill, Giovannucci Lab & Hantman Lab
- NYU & Flatiron Institute CCN, Williams lab & Chklovskii Lab
- Duke University, Pearson Lab
- Columbia University, Paninski lab
- UT Southwestern Medical Center - Program in Memory Longevity

We are always open to new sponsors that can help further develop and improve the library.
