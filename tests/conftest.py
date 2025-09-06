import os.path

import numpy
import skimage.io as skio

import junkie


FIXTURE_DIR: str = os.path.join(os.path.split(os.path.split(junkie.__file__)[0])[0], "tests", "fixtures")
GRAY_STACK_FIXTURE: str = "cells_movie.tif"
COLOUR_STACK_FIXTURE: str = "colour_stack.tif"


#def climax_gray_fixture() -> climax.climax.climax:
#    return climax.climax.climax(os.path.join(FIXTURE_DIR, GRAY_STACK_FIXTURE))  

#def climax_colour_fixture() -> climax.climax.climax:
#    return climax.climax.climax(os.path.join(FIXTURE_DIR, COLOUR_STACK_FIXTURE))

#def gray_stack_fixture() -> numpy.ndarray:
#    return skio.imread(os.path.join(FIXTURE_DIR, GRAY_STACK_FIXTURE))

#def colour_stack_fixture() -> numpy.ndarray:
#    return skio.imread(os.path.join(FIXTURE_DIR, COLOUR_STACK_FIXTURE))

def junkie_gray_path_fixture() -> str:
    return os.path.join(FIXTURE_DIR, GRAY_STACK_FIXTURE)  
