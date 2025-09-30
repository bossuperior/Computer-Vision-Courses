import matplotlib.pyplot as plt
import cv2
from CV2_point_proc.read_image_rgb import read_image_rgb

def show_bit_planes_gray(image_path):
    a = read_image_rgb(image_path)
    plt.figure(figsize=(12, 6))  #Set figure size -> Width, height in inches.
    for idx, nbits in enumerate(range(8, 0, -1), start=1): #8 to 1
        reduced = (a >> (8 - nbits)) << (8 - nbits)
        #Visualization
        plt.subplot(2, 4, idx) #2 rows, 4 columns, idx position
        '''
        idx is simply a counter for the loop iteration.
        -   Place subplots (plt.subplot(2, 4, idx) for 8 panels).
        -   Label images (plt.title(f'{nbits} bits kept')).
        -   Track which iteration you’re in.
        '''
        plt.imshow(reduced)
        levels = 2 ** nbits
        title = f'{nbits}-bit ({levels} levels)'
        if nbits == 8:
            title += '  •  Original'
        plt.title(title)
    plt.tight_layout()
    plt.show()


show_bit_planes_gray('../CV3_histogram_equalization/images/lena_gray.gif')
