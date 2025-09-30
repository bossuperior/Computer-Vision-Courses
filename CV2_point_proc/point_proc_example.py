import numpy as np
import matplotlib.pyplot as plt
from CV2_point_proc.read_image_rgb import read_image_rgb

#Original
A = read_image_rgb("images/lena_gray.gif")
print(A.max())
print(A.dtype)
#Convert from in integer to floating image
A = A / 255.
print(A.max())
print(A.dtype) #float64(double)

#log
A_log = 0.5 * np.log(1 + A) #Log Transformations
A_exp = 1.2 * A ** 0.25 #Exponential Transformations
A_neg = 1. - A #Linear Negative

#2x2 pixel start index = 1 ,grid = 2x2
plt.subplot(2,2,1); plt.imshow(A); plt.title('original')
plt.subplot(2,2,2); plt.imshow(A_log); plt.title('log')
plt.subplot(2,2,3); plt.imshow(A_exp); plt.title('exp')
plt.subplot(2,2,4); plt.imshow(A_neg); plt.title('neg')
plt.tight_layout()
plt.show()



