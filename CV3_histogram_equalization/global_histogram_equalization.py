import numpy as np
from matplotlib import pyplot as plt

def read_image(img_path):
    a = plt.imread(img_path)
    # Convert True color(RGB) to gray scale
    gray = 0.299 * a[:, :, 0] + 0.587 * a[:, :, 1] + 0.114 * a[:, :, 2]  # 30%*R + 59%*G + 11%*B
    if gray.max() > 1:  # Uint8 image
        gray = np.uint8(gray)
    else:  # Float image
                gray = np.uint8(gray * 255)
    return gray

def create_histogram(img):
    hist = [0] * 256  # Initialize histogram with zeros
    # Calculate histogram for grayscale image
    for pixel in img.flatten():  # x = [0-255] y=No. of pixels
        hist[pixel] += 1
    return hist

def cumulative_histogram(hist):
    cum_hist = [0] * 256  # Initialize cumulative histogram with zeros
    cum_hist[0] = hist[0]  # Initialize first value of cumulative histogram
    for k in range(1, 256):  # Start from 1 to 255
        cum_hist[k] = cum_hist[k - 1] + hist[k]
    return cum_hist

def create_lookup_table(cum_hist, img):
    lut = [0] * 256
    n = img.size  # Total number of pixels
    for k in range(256):
        if cum_hist[k] == 0:
            lut[k] = 0
        else:
                        lut[k] = int(round(cum_hist[k] / n * 255))
    return lut

def image_equalization(img, lut):
    eq = np.array([lut[p] for p in img.flatten()], dtype=np.uint8).reshape(img.shape)
    return eq

img_before = read_image('images/dark_flower.jpg')
hist_before = create_histogram(img_before)
cum_hist = cumulative_histogram(hist_before)
lut = create_lookup_table(cum_hist, img_before)
img_after = image_equalization(img_before, lut)
hist_after = create_histogram(img_after)
plt.subplot(2,2,1); plt.imshow(img_before, cmap='gray'); plt.title('Original Image'); plt.axis('off')
plt.subplot(2,2,2); plt.bar(np.arange(256),hist_before); plt.title('Histogram before')
plt.subplot(2,2,3); plt.imshow(img_after, cmap='gray'); plt.title('Equalized Image'); plt.axis('off')
plt.subplot(2,2,4); plt.bar(np.arange(256),hist_after); plt.title('Histogram equalized')
plt.tight_layout()
plt.show()