import matplotlib.pyplot as plt
import numpy as np
from PIL.ImageOps import grayscale

A = plt.imread("images/lena_gray.gif")[:, :, :3]  # Use only RGB channel [H,W,3]
#Convert from in integer to floating image
A = A / 255.

#Gaussian noise
def noise(A):
    return np.random.randn(*A.shape) #*A.shape = tuple unpacking

j = 1 #Initialize j for subplot indexing
for k in range(8,256,16):
    N = np.zeros_like(A) #create an array of zeros with the same shape as A
    for i in range(k):
        N +=  noise(A)
    N/=k
    plt.subplot(4,4,j); plt.imshow(A+N,cmap='gray'); plt.title(str(k))
    j+=1
plt.show()