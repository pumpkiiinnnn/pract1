def multiply_by_15(x):
    # 3 сложения и 2 вычитания
    x2 = x + x
    x4 = x2 + x2
    x8 = x4 + x4
    temp = x - x8
    result = x8 - temp
    return result
