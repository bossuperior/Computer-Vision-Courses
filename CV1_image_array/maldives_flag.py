import matplotlib.pyplot as plt
import numpy as np

G = [0, 132, 61]
W = [255, 255, 255]
R = [200, 16, 46]
# Red background
MD = np.full((600, 900, 3), R, dtype=np.uint8)
# Rectangle
w = MD.shape[0] * 1 / 2  # width = 300
l = MD.shape[1] * 2 / 3  # length = 600
# Circle
r = 100  # 1/6
cx = MD.shape[1] // 2  # center x
cy = MD.shape[0] // 2  # center y
shift_cxw = MD.shape[1] * 1 / 24  # shift circle center x to the right

for x in range(MD.shape[1]):
    for y in range(MD.shape[0]):
        # Green rectangle
        if (cx - l / 2 <= x <= cx + l / 2) and (cy - w / 2 <= y <= cy + w / 2):
            MD[y, x] = G
            # White circle
            if (x - (cx + shift_cxw)) ** 2 + (y - cy) ** 2 <= r ** 2:
                MD[y, x] = W
                # Green circle
                if (x - (cx + shift_cxw * 2)) ** 2 + (y - cy) ** 2 <= r ** 2:
                    MD[y, x] = G

plt.imshow(MD)
plt.show()
