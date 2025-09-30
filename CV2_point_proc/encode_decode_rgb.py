from CV2_point_proc.read_image_rgb import read_image_rgb
import matplotlib.pyplot as plt

def encode_bit_image_rgb(image_path1, image_path2):
    a = read_image_rgb(image_path1)
    b = read_image_rgb(image_path2)
    c = (a & 0xF0) | (b & 0xF0) << 4
    print(a.max())
    print(b.max())
    return a, b, c

def decode_bit_image_rgb(a, b):
    # a': 4 MSB of c, 4 LSB set to 0
    a_prime = a & 0xF0
    # b': 4 LSB of c, shifted to 4 MSB, 4 LSB set to 0
    b_prime = b & 0xF0
    return a_prime, b_prime

imagea, imageb, imagec = encode_bit_image_rgb('images/lena_color.png', 'images/lena_fake.png')
imagea_prime, imageb_prime = decode_bit_image_rgb(imagea, imageb)

fig, axs = plt.subplots(1, 5, figsize=(20, 5))
axs[0].imshow(imagea)
axs[0].set_title('Image A')
axs[1].imshow(imageb)
axs[1].set_title('Image B')
axs[2].imshow(imagec)
axs[2].set_title('Image C (MSB of A + MSB of B)')
axs[3].imshow(imagea_prime)
axs[3].set_title("Image A' (MSB of A)")
axs[4].imshow(imageb_prime)
axs[4].set_title("Image B' (MSB of B)")
plt.show()

