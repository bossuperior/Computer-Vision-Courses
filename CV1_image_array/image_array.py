import numpy as np
import matplotlib.pyplot as plt

#Binary Image
BW  = [[0,0,1,0,1,0],
       [1,0,1,0,0,0],
       [1,0,1,1,1,0]]
BW = np.array(BW,dtype=bool) #True/False
print(BW)
plt.imshow(BW, cmap='gray')
plt.show()

#Gray Scale Image
GS  = [[0.75,0.75 ,1 ,0,1  ,0.25],
       [1   ,0.5  ,1 ,0,0.5,0.5],
       [1   ,0    ,1 ,1,1  ,0.25]]
GS = np.array(GS,dtype=float) #float32bit
print(GS)
plt.imshow(GS, cmap='gray')
plt.show()

