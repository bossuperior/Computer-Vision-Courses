import numpy as np
from matplotlib import pyplot as plt

def read_image_rgb(image_path):
    a = plt.imread(image_path)
    if a.ndim == 2:
        # Converts grayscale to RGB by replicating the grayscale channel into 3 identical channels.
        a = np.stack([a]*3, axis=-1)
    a = a[:, :, :3]  # Use only RGB channels [H,W,3]
    # Normalize float images to 0–255
    if a.max() <= 1:
        a = (a * 255).astype(np.uint8)
    else:
        # Converts float image to 8-bit unsigned integer.
        a = a.astype(np.uint8)
    return a
