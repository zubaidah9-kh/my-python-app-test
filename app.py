def simple_add(a, b):
    return a + b

def complex_validator(x, y, z):
    if x > 0:
        if y > 0:
            if z > 0:
                return x + y + z
            elif z < 0:
                return x + y - z
        else:
            for i in range(10):
                if i % 2 == 0:
                    x += i
    return x
