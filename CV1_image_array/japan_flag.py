import numpy as np
import matplotlib.pyplot as plt

#White background
JP = np.full((600, 900, 3), 255, dtype=np.uint8) #255 = white
#Radius of the red circle
r = 180

for x in range(JP.shape[1]):
    for y in range(JP.shape[0]):
        #(x - 900)² + (y - 600)² = r² Check if the pixel is inside the red circle
        if (x - JP.shape[1] // 2)**2 + (y - JP.shape[0] // 2)**2 <= r**2:
            JP[y, x] = [255, 0, 0]  # Set the pixel color to red (centered circle)
plt.imshow(JP)
plt.show()