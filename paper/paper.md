---
title: 'JuNkIE-CLImax: exploring multidimensional images in notebooks and the terminal'
tags:
  - Python
  - multidimensional microscopy
  - image processing
  - image analysis
  - scientific computing
  - image visualization
authors:
  - name: Rodrigo Fernandez-Gonzalez
    orcid: 0000-0003-0770-744X
    affiliation: "1, 2, 3, 4, 5" # (Multiple affiliations must be quoted)
  - name: Raymond Hawkins
    affiliation: "1, 2"
affiliations:
 - name: Institute of Biomedical Engineering, University of Toronto, Toronto, ON, M5S 3G9, Canada
   index: 1
 - name: Translational Biology and Engineering Program, Ted Rogers Centre for Heart Research, University of Toronto, Toronto, ON, M5G 1M1, Canada
   index: 2
 - name: Department of Cell and Systems Biology, University of Toronto, Toronto, ON, M5S 3G5, Canada
   index: 3
 - name: Developmental and Stem Cell Biology Program, The Hospital for Sick Children, Toronto, ON, M5G 1X8, Canada
   index: 4
 - name: To whom correspondence should be addressed
   index: 5
date: 7 November 2025
bibliography: paper.bib
header-includes:
  - \usepackage{xparse} 
  - \usepackage{hyperref}
  - \usepackage{cleveref}
  - \usepackage{fontspec}
---

# Summary

Modern microscopy generates multidimensional images. Depth, time and wavelength information is routinely acquired together with width and height. While many window-based, standalone applications exist to visualize and explore multidimensional images, this task is significantly harder in text-based environments. These include `Jupyter` notebooks, which have become popular for the distribution of data analysis pipelines and results, but are frequently limited to the display of two-dimensional images; and the terminal, which is often the only user interface available when ac-cessing images in remote storage servers, and which does not provide infrastructure to display images of any dimensionality. To overcome these limitations, we have developed `JuNkIE-CLImax`, a pair of multidimensional image explorers designed to work in `Jupyter` notebooks and the terminal, respectively. `JuNkIE-CLImax` are largely written in Python and use modern technology, including Rust extensions, to optimize performance; they are platform agnostic; and they provide application programming interfaces that enable their integration in complex image visualization and analysis pipelines.

# Introduction

Quantitative image analysis of microscopy datasets is a central tool in modern cell and developmental biology [@meijering2007; @senft2023]. The advent of machine learning methods has established Python as the de facto standard for the analysis of biomedical images [@jacquemet2021; @morgado2024]. `Jupyter` notebooks [@granger2021] provide a beginner-friendly environment that enables prototyping and distribution  of complex image processing pipelines [@vonchamier2021]. Platforms such as Google Colab or DigitalOcean provide free access to high-end computing capacity to execute notebooks, thus "democratizing" the use of resources that would otherwise be too costly. Notebooks facilitate data exploration and increase the reproducibility of data processing pipelines [@kluyverthomasJupyterNotebooksPublishing2016; @pimentel2019; @samuel2024]. The leading position of notebooks for data analysis is cemented by the recent availability of large language models within notebooks [@qiu2023], which further facilitates development, debugging and execution of image processing and quantification routines. Thus, notebooks are a central element in the analysis of biomedical image data.

Both biological and medical imaging generate multidimensional data. Confocal and light sheet microscopies, for instance, allow collection of three-dimensional stacks (X, Y, Z) of different fluorescent reporters (wavelength), over the duration of a biological process (time). Multimodality imaging, such as correlative confocal and electron microscopies [@casares-arias2021], confocal and super-resolution [@xiang2018], or the combination of anatomical and functional data in medical imaging [@pichler2008], introduces a sixth imaging dimension. Processing and analysis of multidimensional image datasets often requires image exploration at many stages in which rapid visualization and browsing are key steps. Two-dimensional images can be easily displayed in notebooks, e.g. with *matplotlib* [@hunter2007]. However, few tools exist to display, browse and interact with multidimensional images in a notebook [@haase2021], and some of the available options provide complex user interfaces and functionality that prevent light-weight, inline multidimensional image browsing [@sofroniew2025].

Microscopy images are generally archived in remote backup servers. The advent of cloud-based storage services has only increased this trend.  Remote and cloud-based servers often do not provide a graphical user interface, but simply a terminal-based, command line interface. Terminals can display text-based information about the images (file name, size, date, etc.), but do not allow image visualization. The lack of tools for image display on the terminal makes it hard to select images either for further processing or to generate figures for publication.

Here, we introduce `JuNkIE-CLImax`, a pair of tools for the display and interactive visualization of multidimensional microscopy images in environments traditionally considered to be document or text-based. `JuNkIE` is a Jupyter NotebooK Image Explorer that enables the opening, display and simple manipulation of multidimensional images in `Jupyter` notebooks. `CLImax`, a Command Line IMAge eXplorer, allows users to open, visualize and browse multidimensional images on the terminal, using character-based strategies for image rendering. Together, `JuNkIE` and `CLImax` facilitate work with 3-, 4- and 5-dimensional images in environments where so far, work with higher-dimensional images has been limited by the lack of tools.

# Methods

### `JuNkIE-CLImax`: multidimensional image explorers

`JuNkIE-CLImax` can load multidimensional images in the multi-page TIFF format often found in microscopy [@besson2019], as well as images stored in the increasingly popular zarr array format [@miles2015]. `JuNkIE-CLImax` can also import file sequences that represent different dimensions (e.g. time or wavelength) of a multi-dimensional image. Internally, images are stored using *numpy*, a package for numerical computation, and its *ndarray* data structure to represent multidimensional arrays [@harris2020]. `JuNkIE-CLImax` display a two-dimensional view of a multidimensional image (\autoref{fig:fig1}). Both packages provide sliders to select a specific Z-plane, time point and channel from the multidimensional image stored in memory, using both mouse and keyboard-based interactions. `JuNkIE-CLImax` continuously update the displayed image in real time in response to user input. To enable use in settings with reduced compute power (e.g. remote storage servers), it is possible to disable the continuous update of the display, such that updates only occur when the user interaction is completed (e.g. when the mouse button is released, but not while the mouse is dragged). XY, XZ or YZ sectioning planes can be selected. Additionally, `JuNkIE-CLImax` provide functionality for simple image manipulation. This includes rotation and flipping (both horizontal and vertical), colormap selection and inversion (including all the colormaps available in *matplotlib* [@crameri2020; @crameri2023]), and both manual and automated contrast adjustment. 

###	`JuNkIE`

`JuNkIE` displays images using the *Figure* class in *matplotlib*. A *matplotlib* *Figure* is a container that can hold different plot elements, including images. The *matplotlib* *Figure* provides a toolbar with options to pan, zoom in and out, reset the view, or save a snapshot (\autoref{fig:fig1}, top). `JuNkIE` provides a simple application programming interface (API, \autoref{fig:fig2}). Using the `JuNkIE` API it is possible to open images from disk, by providing a file or folder path, or to view volumetric information already loaded as an ndarray. Substrings can be used to distinguish which files in an image sequence store specific dimensions (e.g. different image channels). Lastly, the colormap used to initially display an image, as well as the size of the figure can be used as input parameters when invoking `JuNkIE`. 

`JuNkIE` is distributed with a test suite using *pytest* [@krekel2004] and the *nbval* plugin for notebook-based testing [@cortes-ortuno2016], with code coverage over 90%.

###	`CLImax`

To display images on the terminal, we created a character-based image renderer. The image renderer uses rich, a `Python` package for text formatting that allows the use of coloured characters in the terminal [@mcgugan2019; @burns2022]. Our image renderer takes a two-dimensional *ndarray* as its input, and produces a sequence of *rich* *Segments*, each consisting of a character and some formatting (a *Style*), punctuated by end-of-line characters at the end of each image row (\autoref{fig:fig3}). *rich* *Styles* determine the colours used to display a character and its background. Colours are defined by the corresponding red, green and blue (rgb) components, specified as a string. Thus, the string "*rgb(0,255,0)*" represents the colour green, and the string "*rgb(0,255,0) on rgb(255,0,255)*" is parsed into a *Style* that renders a green character on a magenta background. Initially, we rendered each pixel using a space character (' '), assigning the pixel value as the background colour and no foreground colour. Because characters on the terminal are rectangular (elongated along the vertical axis), we rendered each image column twice to obtain square pixels. As a consequence, image rendering was relatively slow, requiring 380±23 ms (mean±standard deviation) to render a 512x672 pixel image on an Apple M3 Max equipped with 48 GB of RAM. 

To optimize image rendering, we first reduced the number of terminal characters necessary to display a pixel. We took advantage of the half-block character ('▄') to visualize pairs of vertically-adjacent pixels (same column, consecutive rows) with a single terminal character (\autoref{fig:fig3}). For each pair of pixels, we rendered the bottom pixel by assigning its value as the foreground colour of a half-block character, and the top pixel by assigning its value as the background colour of the same half-block character. Thus, for instance, the *Style* parsed from "*rgb(255,0,0) on rgb(0,255,255)*", when associated with the half-block character, renders a red half-block on a cyan background, representing a cyan pixel in the top row and a red pixel in the bottom row, respectively (\autoref{fig:fig3}). This approach allowed us to display each pixel with half a character, in contrast to the previous method, which required two characters per pixel. We further accelerated rendering by creating a *Style* cache that used a `Python` *dictionary* to store the *rich* *Styles* corresponding to parsed colour-strings. After these optimizations, rendering speed increased by 57% (163±13 ms/image) and memory consumption decreased by a factor of four. 

To further speed up image display, we implemented the hot loop of the renderer in `Rust` [@matsakis2014]. The `Rust` code implements a helper function with two inputs, a two-dimensional image, and a colour lookup table that contains the string representation of each of the colours available in the current colormap. The helper function then scans the image columns, two rows at a time, generating the *Style* string for the character that will display a pair of vertically-adjacent pixels. We parallelized the scan over the image columns using the `Rust` crate *rayon* [@matsakis2014a] to create a parallel iterator. Overall, `Rust`-based image rendering was 11% faster (146±13 ms/image) than our fastest `Python` implementation.

We designed the `CLImax` user interface with *textual* [@mcgugan2021] (\autoref{fig:fig1}, bottom). *textual* is a `Python` package for the development of user interfaces and applications for the terminal. *textual* provides different container classes to organize widgets (e.g. buttons, dropdown boxes, text labels, etc.). We created a new *ImagePanel* widget that displays an image using the character-based renderer described above. *textual* apps provide a command palette that includes options to change the theme used to display the applica-tion, save a screenshot, or show a help panel. In addition, `CLImax` provides options to open a new image, zoom in or out, display the image with bilinear interpolation (particularly useful when zooming in/out), or save the current display.

`CLImax` can be invoked from the command line with different options (\autoref{fig:fig4}). Similar to the `JuNkIE` API, the `CLImax` command line parameters enable image selection and substring and colour map specification, as well as initial zoom level, particularly important given that image rendering in the terminal is computationally intensive, with a cost that increases with the number of pixels to be rendered. 

`CLImax` is also tested with *pytest*, using the *asyncio* plugin [@seifert2015] to test asynchronous user interaction. `CLImax` tests provide code coverage greater than 90%.

# Conclusion

`JuNkIE-CLImax` are open-source image explorers designed to work with multidimensional images in environments traditionally considered to be text-based or limited to 2D images. `JuNkIE-CLImax` enable multidimensional image browsing in `Jupyter` notebooks or the terminal, respectively. Both tools provide simple APIs that enable their integration in image visualization, processing or analysis pipelines. The tools are light-weight, and take advantage of modern technology to optimize performance, including `Rust` extensions. We expect that the increasing popularity of `Jupyter` notebooks amongst biomedical scientists, and the widespread availability of terminal access, both in local and remote systems, will establish `JuNkIE` and `CLImax` as reference tools for multidimensional image browsing and selection. 

# Figures

![**Fig. 1. `JuNkIE-CLImax`: multidimensional image explorers for notebooks and the terminal.** `JuNkIE` (top) and `CLImax` (bottom) user interfaces displaying multidimensional images in a notebook and the terminal, respectively. `JuNkIE-CLImax` provide widgets to browse different image dimensions; expose multiple colormaps, including scientific colormaps; and conduct simple image operations, including rotation, flipping, zooming, reslicing and contrast adjustment.](fig1.png){#fig:fig1}

![**Fig. 2. The JuNkIE API.** `JuNkIE` can be invoked using a pre-loaded *ndarray*, the path to an image, or the path to a folder containing an image sequence, as the input; with a tuple of substrings to identify different channels when loading an image sequence; using any of the colormaps available in *matplotlib*; and with a specific figure width and height (in inches).](fig2.png){#fig:fig2}

![**Fig. 3. Character-based image rendering.** Sample image (left) and corresponding *rich* *Style* strings to render the image in the terminal (right), using a half-block character to display each pair of vertically-adjacent pixels. End-of-line characters (`"\n"`) indicate the ends of pairs of rows.](fig3.png){#fig:fig3}

![**Fig. 4. The `CLImax` command line interface.** `CLImax` can be invoked using the path to an image or the path to a folder containing an image sequence as the input; with a list of substrings to identify different channels when loading an image sequence; using any of the colormaps available in *matplotlib*; and with a specific zoom factor.](fig4.png){#fig:fig4}

# Acknowledgements

We are grateful to Negar Balaghi, Alexandra Korolov and Willow Peterson for comments on the manuscript. This work was supported by the Natural Sciences and Engineering Research Council of Canada (418438-13), the Canadian Institutes of Health Research (186188), the Canada Foundation for Innovation (30279), the Translational Biology and Engineering Program of the Ted Rogers Centre for Heart Research, and the University of Toronto EMHSeed Program. RFG is the Canada Research Chair in Quantitative Cell Biology and Morphogenesis.

# References