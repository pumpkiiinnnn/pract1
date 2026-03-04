import math
import tkinter as tk


def draw(shader, width, height):
    image = bytearray((0, 0, 0) * width * height)
    for y in range(height):
        for x in range(width):
            pos = (width * y + x) * 3
            color = shader(x / width, y / height)
            normalized = [max(min(int(c * 255), 255), 0) for c in color]
            image[pos:pos + 3] = normalized
    header = bytes(f'P6\n{width} {height}\n255\n', 'ascii')
    return header + image


def main(shader):
    label = tk.Label()
    img = tk.PhotoImage(data=draw(shader, 256, 256)).zoom(2, 2)
    label.pack()
    label.config(image=img)
    tk.mainloop()


def noise(x, y):
    n = math.sin(x * 12.9898 + y * 78.233) * 43758.5453
    return n - math.floor(n)


def smoothstep(t):
    return t * t * (3 - 2 * t)


def val_noise(x, y, scale=10.0):
    x *= scale
    y *= scale

    x0 = math.floor(x)
    y0 = math.floor(y)

    x1 = x0 + 1
    y1 = y0 + 1

    fx = x - x0
    fy = y - y0

    v00 = noise(x0, y0)
    v10 = noise(x1, y0)
    v01 = noise(x0, y1)
    v11 = noise(x1, y1)

    sx = smoothstep(fx)
    sy = smoothstep(fy)


    nx0 = v00 * (1 - sx) + v10 * sx
    nx1 = v01 * (1 - sx) + v11 * sx

    nxy = nx0 * (1 - sy) + nx1 * sy

    return nxy


def shader(x, y):
    val = val_noise(x, y, scale=8.0)
    return val, val, val


main(shader)