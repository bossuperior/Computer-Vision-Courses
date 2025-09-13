import numpy as np
import matplotlib.pyplot as plt
R = [205,33,42]
W = [244,245,240]
G = [0,140,69]
IT = [[G,W,R]
      ,[G,W,R]]
IT = np.array(IT,dtype=np.uint8) #0-255
print(IT)
plt.imshow(IT, cmap='gray')
plt.show()