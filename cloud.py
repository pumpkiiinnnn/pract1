import math
import tkinter as tk



def noise(x, y):
    n = math.sin(x * 12.9898 + y * 78.233) * 43758.5453
    return n - math.floor(n)


def smoothstep(t):
    return t * t * (3 - 2 * t)


def val_noise(x, y, scale=10.0):
    x = x * scale
    y = y * scale

    x0 = int(x)  # левая граница
    y0 = int(y)  # нижняя граница
    x1 = x0 + 1  # правая граница
    y1 = y0 + 1  # верхняя граница

    fx = x - x0
    fy = y - y0

    v00 = noise(x0, y0)  # левый нижний угол
    v10 = noise(x1, y0)  # правый нижний угол
    v01 = noise(x0, y1)  # левый верхний угол
    v11 = noise(x1, y1)  # правый верхний угол

    sx = smoothstep(fx)
    sy = smoothstep(fy)

    nx0 = v00 * (1 - sx) + v10 * sx  # значение на нижней границе
    nx1 = v01 * (1 - sx) + v11 * sx  # значение на верхней границе

    result = nx0 * (1 - sy) + nx1 * sy

    return result


def fbm_noise(x, y):
    total = 0

    # слой 1 крупные облака
    amplitude1 = 1.0  # сила влияния
    frequency1 = 4.0  # частота (размер)
    total += val_noise(x * frequency1, y * frequency1, scale=1.0) * amplitude1

    # слой 2 средние детали
    amplitude2 = 0.5  # в 2 раза слабее
    frequency2 = 8.0  # в 2 раза мельче
    total += val_noise(x * frequency2, y * frequency2, scale=1.0) * amplitude2

    # слой 3 мелкие детали
    amplitude3 = 0.25  # ещё слабее
    frequency3 = 16.0  # ещё мельче
    total += val_noise(x * frequency3, y * frequency3, scale=1.0) * amplitude3

    # слой 4 очень мелкие детали
    amplitude4 = 0.125
    frequency4 = 32.0
    total += val_noise(x * frequency4, y * frequency4, scale=1.0) * amplitude4

    # делим на сумму всех амплитуд
    # 1 + 0.5 + 0.25 + 0.125 = 1.875
    max_value = amplitude1 + amplitude2 + amplitude3 + amplitude4
    result = total / max_value

    return result


def shader(x, y):
    # плотность облака
    cloud = fbm_noise(x, y)

    # цвет неба
    sky_r = 0.4
    sky_g = 0.7
    sky_b = 1.0

    # цвет облака
    cloud_r = 1.0
    cloud_g = 1.0
    cloud_b = 1.0

    # смешиваем цвета
    # если cloud 0 то будет небо
    # если cloud 1 то будет облако
    # если cloud 0.3 то 70% неба + 30% облака
    r = sky_r * (1 - cloud) + cloud_r * cloud
    g = sky_g * (1 - cloud) + cloud_g * cloud
    b = sky_b * (1 - cloud) + cloud_b * cloud

    return r, g, b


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


main(shader)