import os.path

import numpy
import skimage.io as skio

import junkie


FIXTURE_DIR: str = os.path.join(os.path.split(os.path.split(junkie.__file__)[0])[0], "tests", "fixtures")
GRAY_STACK_FIXTURE: str = "cells_movie.tif"
GRAY_STACK_FIXTURE_NOEXT: str = "cells_movie.img"
COLOUR_STACK_FIXTURE: str = "colour_stack.tif"
GRAY_SEQUENCE_FIXTURE: str = 'slices'
ZARR_FIXTURE: str = '4D_stack.zarr'


def junkie_gray_fixture() -> junkie.junkie:
    return junkie.junkie(os.path.join(FIXTURE_DIR, GRAY_STACK_FIXTURE))

#def climax_colour_fixture() -> climax.climax:
#    return climax.climax(os.path.join(FIXTURE_DIR, COLOUR_STACK_FIXTURE))

def gray_stack_fixture() -> numpy.ndarray:
    return skio.imread(os.path.join(FIXTURE_DIR, GRAY_STACK_FIXTURE))

#def colour_stack_fixture() -> numpy.ndarray:
#    return numpy.moveaxis(skio.imread(os.path.join(FIXTURE_DIR, COLOUR_STACK_FIXTURE)), 3, 0)

def gray_path_fixture() -> str:
    return os.path.join(FIXTURE_DIR, GRAY_STACK_FIXTURE)  

def gray_path_fixture_noext() -> str:
    return os.path.join(FIXTURE_DIR, GRAY_STACK_FIXTURE_NOEXT)  

def gray_sequence_path_fixture() -> str:
    return os.path.join(FIXTURE_DIR, GRAY_SEQUENCE_FIXTURE)

def zarr_path_fixture() -> str:
    return os.path.join(FIXTURE_DIR, ZARR_FIXTURE)  


