from typing import List, Optional, Tuple

import numpy as np
import skimage
import IPython.display as IPyd
import ipywidgets as ipyw
import matplotlib.pyplot as plt
plt.rcParams["toolbar"] = "toolmanager"

__version__: str = '2023.5.1'  # this must be here for pyproject.toml to find it.


# You will need this line in your jupyter notebook: %matplotlib widget

class junkie:
    """ 
    junkie: a JUpyter NotebooK Image Explorer
    junkie displays and allows exploration of volumetric data 
    in a Jupyter notebook. 
    
    User can interactively change the slice plane and 
    the slice number being viewed. 

    Arguments:
    volume = 3D input image
    cmap = default('gray'), string for the matplotlib colormap
    figsize = default(4,4), to set the size of the figure
    
    """
    
    next_figure_index: str = 1
    orientations = {"x-y": [0, 1, 2], "z-x": [1, 2, 0], "z-y": [2, 1, 0]}
    button_layout = {"width": "40px", "height": "40px"}
    
    def __init__(self, volume, cmap='gray', figsize=(4,4)):
        
        plt.style.use('dark_background')
        self.slices: np.ndarray = volume
        self.cmap: str = cmap
        self.figsize: Tuple[int, int] = figsize
        plt.set_cmap(cmap)
        self.pix_val_min_max: List = [np.min(volume), np.max(volume)]

        self.fig = plt.figure(junkie.next_figure_index, figsize=self.figsize)
        junkie.next_figure_index += 1
        self.im_axes = None

        self.fig.canvas.header_visible = False  # remove the figure number; handle functions in canvas could be useful to control interaction.
        # self.fig.canvas.toolbar_visible = False

        # state properties.
        self.axes_visible: bool = True
        self.curslice: int = 0
        self.view_plane: str = list(junkie.orientations.keys())[0]

        #plt.imshow(self.slices[0,:,:], vmin=self.pix_val_min_max[0], vmax=self.pix_val_min_max[1])

        self.create_toolbar()
 
        self.display_slice(reset_image=True)
   
    def display_slice(self, reset_image: Optional[bool] = False):
        # Transpose the volume to orient according to the slice plane.
        if reset_image or self.view_plane != self._plane_selection.value:
            self.view_plane = self._plane_selection.value
            self.image_data = np.transpose(self.slices, junkie.orientations[self.view_plane])
            self._slice_slider.max = self.image_data.shape[0]-1
            self.im_axes = plt.imshow(self.image_data[self.curslice,:,:], vmin=self.pix_val_min_max[0], vmax=self.pix_val_min_max[1])

        # Plot slice for the given plane and slice.
        else:
            self.im_axes.set_data(self.image_data[self.curslice, :, :])  # much faster than another imshow.
            self.fig.canvas.draw_idle()
            

    def create_toolbar(self):
        # buttons
        # icons from https://fontawesome.com/v4/icons/
        self._axes_button = ipyw.ToggleButton(icon='area-chart', layout=junkie.button_layout, tooltip='axes on/off', value=True)  
        self._axes_button.observe(self._axes_button_click, 'value')

        self._invert_button = ipyw.ToggleButton(icon='retweet', layout=junkie.button_layout, tooltip='invert image', value=False)
        self._invert_button.observe(self._invert_button_click, 'value')

        self._slice_slider = ipyw.IntSlider(min=0, max=self.slices.shape[0]-1, step=1, continuous_update=True, 
            description='image slice:')
        self._slice_slider.observe(self._slice_slider_change)

        self._plane_selection = ipyw.RadioButtons(
            options=['x-y','z-y', 'z-x'], value='x-y', 
            description='slicing plane:', disabled=False,
            style={'description_width': 'initial'})
        self._plane_selection.observe(self._view_change)

        self.new_toolbar = ipyw.VBox([self._plane_selection, self._slice_slider, ipyw.HBox([self._axes_button, self._invert_button])])

        IPyd.display(self.new_toolbar)

    def _axes_button_click(self, b):
        if self.axes_visible:
            self.fig.axes[0].set_axis_off()
        else:
            self.fig.axes[0].set_axis_on()   

        self.axes_visible = not self.axes_visible

    def _invert_button_click(self, b):
        self.slices = skimage.util.invert(self.slices)
        self.display_slice(True)

    def _slice_slider_change(self, change):
        self.curslice = self._slice_slider.value
        self.display_slice()

    def _view_change(self, change):
        self.display_slice()
