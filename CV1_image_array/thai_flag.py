import numpy as np
import matplotlib.pyplot as plt

R = [[165,25,49]]*9
W = [[244,245,248]]*9
B = [[45,42,74]]*9
TH = [R,
      W,
      B,
      B,
      W,
      R]
TH = np.array(TH, dtype=np.uint8) #0-255
print(TH)
plt.imshow(TH, cmap='gray')
plt.show()