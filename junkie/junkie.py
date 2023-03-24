from typing import List, Tuple

import numpy as np
import ipywidgets as ipyw
import matplotlib.pyplot as plt

# You will need this line in your jupyter notebook: %matplotlib widget

class junkie:
    """ 
    junkie: JUpyter NotebooK Image Explorer
    junkie displays and allows exploration of volumetric data. 
    
    User can interactively change the slice plane and 
    the slice number being viewed. 

    Arguments:
    volume = 3D input image
    cmap = default('gray'), string for the matplotlib colormap
    figsize = default(4,4), to set the size of the figure
    
    """
    
    next_figure_index: str = 1
    __version__: str = '2023.3.0'

    def __init__(self, volume, cmap='gray', figsize=(4,4)):
        
        plt.style.use('dark_background')
        self.volume: np.ndarray = volume
        self.cmap: str = cmap
        self.figsize: Tuple[int, int] = figsize
        plt.set_cmap(cmap)
        self.v: List = [np.min(volume), np.max(volume)]
        self.fig = plt.figure(junkie.next_figure_index, figsize=self.figsize)
        junkie.next_figure_index += 1
        plt.imshow(self.volume[0,:,:], vmin=self.v[0], vmax=self.v[1])
        
        # Create interactive widget.
        ipyw.interact(self.view_selection, view=ipyw.RadioButtons(
            options=['x-y','z-y', 'z-x'], value='x-y', 
            description='slicing plane:', disabled=False,
            style={'description_width': 'initial'}))
    
    def view_selection(self, view):
        # Transpose the volume to orient according to the slice plane.
        orient = {"x-y": [0, 1, 2], "z-x": [1, 2, 0], "z-y": [2, 1, 0]}
        self.vol = np.transpose(self.volume, orient[view])
        
        # Create slider to change slice and link it to the function that plots the slice.
        maxZ = self.vol.shape[0] - 1
        ipyw.interact(self.plot_slice, 
            z=ipyw.IntSlider(min=0, max=maxZ, step=1, continuous_update=True, 
            description='image slice:'))
        
    def plot_slice(self, z):
        # Plot slice for the given plane and slice.
        self.fig.axes[0].imshow(self.vol[z,:,:], vmin=self.v[0], vmax=self.v[1])
