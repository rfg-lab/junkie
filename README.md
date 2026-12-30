![Logo](https://github.com/rfg-lab/junkie/tree/master/docs/junkie_logo_100x100.png)
[![GPLv3 License](https://img.shields.io/badge/License-GPL%20v3-yellow.svg)](https://opensource.org/licenses/GPL-3.0)

# [JuNkIE](https://github.com/rfg-lab/junkie/) (a JUpyter NotebooK Image Explorer)

[JuNkIE](https://github.com/rfg-lab/junkie/) is a multidimensional image explorer for browsing and simple manipulation of 2D-5D images in Jupyter notebooks. If you are interested in exploring multidimensional images from the command line, checkout [CLIMAX](https://github.com/rfg-lab/junkie/), our multidimensional image explorer for the terminal.

## Installing [JuNkIE](https://github.com/rfg-lab/junkie/)

*If you want to try out [JuNkIE](https://github.com/rfg-lab/junkie/) without having to install it, click this button:* [![Binder](https://mybinder.org/badge_logo.svg)](https://mybinder.org/v2/gh/rfg-lab/junkie/HEAD)

*[JuNkIE](https://github.com/rfg-lab/junkie/) is also distributed with a sample [notebook](https://github.com/rfg-lab/junkie/tree/master/docs/using_junkie.ipynb) that can be run locally, or in a hosted notebook service such as [Colab](https://colab.research.google.com/).*

We recommend that you install [JuNkIE](https://github.com/rfg-lab/junkie/) using [uv](https://github.com/astral-sh/uv):

    $ uv pip install junkie-rfglab

[JuNkIE](https://github.com/rfg-lab/junkie/) can also be installed using [pip](https://pip.pypa.io/en):  

    $ python3 -m pip install --no-cache-dir -U junkie-rfglab

We do most of the development and testing of [JuNkIE](https://github.com/rfg-lab/junkie/) in [Jupyter Lab](https://jupyter.org/install), so we recommend using [Jupyter Lab](https://jupyter.org/install). 

### A note on the Python interpreter

[JuNkIE](https://github.com/rfg-lab/junkie/) requires that you
have [Python 3.10 or above](https://www.python.org/downloads/) installed.

## Using [JuNkIE](https://github.com/rfg-lab/junkie/)

[![Binder](https://mybinder.org/badge_logo.svg)](https://mybinder.org/v2/gh/rfg-lab/junkie/HEAD)

*[JuNkIE](https://github.com/rfg-lab/junkie/) is distributed with several sample images that can be found in the [docs](https://github.com/rfg-lab/junkie/tree/master/docs) folder. The images include:*

- *[cells_movie.tif](https://github.com/rfg-lab/junkie/tree/master/docs/cells_movie.tif): single-channel, 150x150 multi-page tiff image with 90 time points; each image in the sequence is the maximum intensity projection of a spinning-disk confocal micrograph depicting epithelial cells in the ectoderm of a fruit fly embryo*

- *[cells_movie.zarr](https://github.com/rfg-lab/junkie/tree/master/docs/cells_movie.zarr/): three-channel, 512x512 [zarr](https://zarr.dev/) image with 22 time points; each time point represents the maximum intensity projection of a spinning-disk confocal micrograph depicting epithelial cells in the epidermis of a fruit fly embryo; the first channel shows cell nuclei, the second and third channels (repeated) show the cytoskeletal protein filamentous actin*

- *[slices](https://github.com/rfg-lab/junkie/tree/master/docs/slices/): two-channel, 512x512 tiff image sequence with 4 time points and 40 Z-slices per time point; each file contains one time point in a specific channel of a spinning-disk confocal micrograph depicting epithelial cells in the head of a fruit fly embryo; the first channel shows the cytoskeletal protein filamentous actin, the second channel shows cell-cell junctions*

To start, open a notebook and import [JuNkIE](https://github.com/rfg-lab/junkie/):

    from junkie import junkie

There are a few ways to open an image with [JuNkIE](https://github.com/rfg-lab/junkie/):

- You can open an image with some other package (e.g. scikit-image, opencv, PIL, etc.) and invoke [JuNkIE](https://github.com/rfg-lab/junkie/) with a [numpy ndarray](https://numpy.org/doc/stable/reference/generated/numpy.ndarray.html) as the parameter:

        import skimage.io as skio
        astack = skio.imread('cells_movie.tif')
        myim = junkie(astack)

- You can also specifiy the path to the image that you want to open ...:

        myim = junkie('cells_movie.tif')

- ... including zarr files:

        myim = junkie('cells_movie.zarr')

- Or you can indicate a folder that contains an image sequence:

        myim = junkie('./slices')

- If there are image channels split into different files, you can also specify a tuple of strings to distinguish which files in the folder belong to which channel:

        myim = junkie('./slices', ('488', '561'))

- You can use a list of numpy arrays and/or paths to concatenate sideways (i.e. display side-by-side, but all the images must have the same dimensions!!):

        myim = junkie([astack, 'cells_movie.tif'])

- You can combine the list input with the [JuNkIE](https://github.com/rfg-lab/junkie/) class method *read_image* to display image channels side-by-side:

        myim = junkie([*junkie.read_image('./slices', ('488', '561'))])

[JuNkIE](https://github.com/rfg-lab/junkie/) has a couple of additional parameters:

- *cmap* (str) indicates the color map used to display the image. It defaults to *'gray'*. Check [here](https://matplotlib.org/stable/tutorials/colors/colormaps.html) for a list of color maps.

        myim = junkie('cells_movie.tif', cmap='viridis')

- *figsize* (Tuple[int, int]) specifies the image panel size. The image aspect ratio is maintained. It defaults to *(4, 4)*.

        myim = junkie('cells_movie.tif', figsize=(8, 8)

[JuNkIE](https://github.com/rfg-lab/junkie/) provides access to the standard [matplotlib](https://matplotlib.org/) toolbar, and also includes a second toolbar with additional functionality:

|icon|function|
|----------------------------------------|------------------------|
|![refresh_icon](https://github.com/rfg-lab/junkie/tree/master/docs/refresh_icon.png)|rotate 90&deg; clockwise
|![refresh_icon](https://github.com/rfg-lab/junkie/tree/master/docs/arrows_h_icon.png)|flip horizontally|
|![refresh_icon](https://github.com/rfg-lab/junkie/tree/master/docs/arrows_v_icon.png)|flip vertically|
|![refresh_icon](https://github.com/rfg-lab/junkie/tree/master/docs/shield_icon.png)|invert color map|
|![refresh_icon](https://github.com/rfg-lab/junkie/tree/master/docs/area_chart_icon.png)|hide/show axes|
|![refresh_icon](https://github.com/rfg-lab/junkie/tree/master/docs/fast_forward_icon.png)|continuous/discrete update|

## [JuNkIE](https://github.com/rfg-lab/junkie/) today

As we develop and improve [JuNkIE](https://github.com/rfg-lab/junkie/), there may be small changes to the user interface. This is how [JuNkIE](https://github.com/rfg-lab/junkie/) looks as of today:

![JuNkIE today](https://github.com/rfg-lab/junkie/tree/master/docs/junkie_today.gif)

## Citing [JuNkIE](https://github.com/rfg-lab/junkie/)

If you use [JuNkIE](https://github.com/rfg-lab/junkie/), please cite:

Fernandez-Gonzalez R, Hawkins R. JuNkIE-CLImax: exploring multidimensional images in notebooks and the terminal. *MicroPubl Biol.* 2026 Apr 2;2026:10.17912/micropub.biology.002120. doi: 10.17912/micropub.biology.002120. eCollection 2026.

## Adding functionality onto [JuNkIE](https://github.com/rfg-lab/junkie/)

If you would like to extend [JuNkIE](https://github.com/rfg-lab/junkie/), please make contributions to this repository. You can also check out [JuNkIE-picasso](https://bitbucket.org/raymond_hawkins_utor/junkie_picasso/src/master/), a [JuNkIE](https://github.com/rfg-lab/junkie/) fork that allows you to define arbitrary image processing pipelines and integrate them into [JuNkIE](https://github.com/rfg-lab/junkie/).

## Sponsors

We are grateful for the generous support from the following agencies and institutions, which contribute to the
development and maintenance of [JuNkIE](https://github.com/rfg-lab/junkie/):

![Sponsors](https://github.com/rfg-lab/junkie/tree/master/docs/sponsors.png)