from collections import deque
import matplotlib.pyplot as plt
import numpy as np

A = plt.imread("images/lena_gray.gif")[:, :, :3]  # Use only RGB channel [H,W,3]
#Convert from in integer to floating image
A = A / 255.

#Gaussian noise
def noise(A):
    return np.random.randn(*A.shape) #*A.shape = tuple unpacking

def zero_padding(img, pad):
    H, W = img.shape[:2]
    zero_pad = np.zeros((H+pad*2,W+pad*2,3))
    zero_pad[pad:pad + H, pad:pad + W, :] = img #insert original image to center
    return zero_pad

def mirror_padding(img, pad):
    H, W = img.shape[:2]
    mirror_pad = np.zeros((H + pad * 2, W + pad * 2, 3))
    mirror_pad[pad:pad + H, pad:pad + W, :] = img #insert original image to center
    # Top and bottom
    for i in range(pad): #Loops through each index i from 0 to pad-1
        # Stack for top
        stack_top = img[pad - i - 1, :, :] #Selects the (pad - i - 1)-th row of the original image
        mirror_pad[i, pad:pad + W, :] = stack_top #Assigns this row to the i-th row of the padded image
        # Stack for bottom
        stack_bottom = img[H - 1 - (pad - i - 1), :, :]
        mirror_pad[pad + H + i, pad:pad + W, :] = stack_bottom
    # Left and right
    for i in range(pad):
        # Stack for left
        stack_left = mirror_pad[:, pad + i, :]
        mirror_pad[:, i, :] = stack_left
        # Stack for right
        stack_right = mirror_pad[:, pad + W - i - 1, :] #Selects the (pad + W - i - 1)-th column of the original image
        mirror_pad[:, pad + W + i, :] = stack_right #Assigns this column to the (pad + W + i)-th column of the padded image
    return mirror_pad

def circular_padding(img, pad):
    H, W = img.shape[:2]
    circular_pad = np.zeros((H + pad * 2, W + pad * 2, 3)) #3 = RGB channels
    circular_pad[pad:pad + H, pad:pad + W, :] = img
    # Pad top and bottom using deque for rows
    rows = [img[i, :, :] for i in range(H)] #List comprehension to create a list of rows from the original image
    row_deque = deque(rows)
    for i in range(pad):
        # Top
        circular_pad[i, pad:pad + W, :] = row_deque[-pad + i]
        # Bottom
        circular_pad[pad + H + i, pad:pad + W, :] = row_deque[i]
    # Pad left and right using deque for columns
    cols = [img[:, j, :] for j in range(W)]
    col_deque = deque(cols)
    for i in range(pad):
        # Left
        circular_pad[pad:pad + H, i, :] = col_deque[-pad + i]
        # Right
        circular_pad[pad:pad + H, pad + W + i, :] = col_deque[i]
    return circular_pad

def box_filter(img, box_size):
    assert box_size % 2 == 1, "size must be odd"
    H, W = img.shape[:2]
    pad = int(box_size / 2)
    kernel = np.ones((box_size, box_size, 1)) / (box_size * box_size) #1/k
    result = np.zeros_like(img)
    for method_idx, pad_func in enumerate([zero_padding, mirror_padding, circular_padding]):
        padded = pad_func(img, pad)
        for i in range(H):
            for j in range(W):
                region = padded[i:i + box_size, j:j + box_size, :]
                result[i, j, :] = np.sum(region * kernel, axis=(0, 1)) #sum each box filter region
        yield result.copy() #grouped results for each box size

#visualize
filter_sizes = list(range(3, 20, 2)) #odd sizes from 3x3 to 19x19
padding_methods = ['zero', 'mirror', 'circular']
plt.figure(figsize=(12, 4 * len(filter_sizes)))
for row, size in enumerate(filter_sizes): #[3,5,7,...19]
    for col, (method, filtered_img) in enumerate(zip(padding_methods, box_filter(A, size))): #zip to pair method name with filtered image
        plt.subplot(len(filter_sizes), 3, row * 3 + col + 1) #9 rows, 3 columns ,index
        plt.imshow(filtered_img, cmap='gray')
        plt.title(f'{method}_padding {size}x{size}')
        plt.axis('off')
plt.tight_layout()
plt.show()