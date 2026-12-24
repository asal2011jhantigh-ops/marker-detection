import matplotlib.pyplot as plt
from matplotlib.ticker import MultipleLocator
from PIL import Image
import numpy as np


image = Image.open(
    r"C:\Users\USER\Pictures\Camera Roll\WIN_20261216_15_48_09_Pro.jpeg"
)

image_array = np.array(image)

figure, axis = plt.subplots()

axis.xaxis.set_major_locator(MultipleLocator(50))
axis.yaxis.set_major_locator(MultipleLocator(50))
axis.grid(True)

height, width, channels = image_array.shape

print(height, width)

block_size = 50

x_count = width // block_size
y_count = height // block_size

result_image = image_array.copy()

max_red_count = 0
max_block_x = 0
max_block_y = 0


for x in range(x_count):

    for y in range(y_count):

        block = image_array[
            y * block_size:(y + 1) * block_size,
            x * block_size:(x + 1) * block_size,
            :
        ]

        red_condition = (
            (block[:, :, 0] > 150) &
            (block[:, :, 0] > block[:, :, 1] * 1.3) &
            (block[:, :, 0] > block[:, :, 2] * 1.3)
        )

        red_pixel_count = np.sum(red_condition)

        if red_pixel_count > max_red_count:

            max_red_count = red_pixel_count

            max_block_x = x * block_size
            max_block_y = y * block_size


def draw_box(image_array, y, x):

    border_width = 7

    image_array[
        y:y + block_size,
        x:x + border_width,
        :
    ] = [0, 0, 0]

    image_array[
        y:y + block_size,
        x + block_size - border_width:x + block_size,
        :
    ] = [0, 0, 0]

    image_array[
        y:y + border_width,
        x:x + block_size,
        :
    ] = [0, 0, 0]

    image_array[
        y + block_size - border_width:y + block_size,
        x:x + block_size,
        :
    ] = [0, 0, 0]


draw_box(result_image, max_block_y, max_block_x)

print("تعداد پیکسل قرمز:", max_red_count)
print("y:", max_block_y)
print("x:", max_block_x)

plt.imshow(result_image)
plt.show()