# Packages
import numpy as np
from skimage.io import imread
import napari
import matplotlib.pyplot as plt

# Load image
image = imread("nuclei1_out_c00_dr90_image.tif")

# Plot histogram
plt.hist(image.ravel())
plt.show()

#View image in napari
viewer = napari.imshow(image)
napari.run()