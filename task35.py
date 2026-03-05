import random

def fast_mul(x, y):
    negative = (x < 0) ^ (y < 0)
    x, y = abs(x), abs(y)

    result = 0
    while y:
        if y % 2 == 1:
            result = result + x
        x = x + x
        y = y // 2
    return -result if negative else result
for i in range(10):
    a, b = random.randint(1,10), random.randint(1,10)
    assert fast_mul(a, b) == a * b
print("good!")
