def calc(x, y, z):
    if z == "p":
        a = x * y
    elif z == "m":
        a = x - y
    else:
        a = x + y
    return a


def proc(data):
    d = []
    for i in range(len(data)):
        d.append(data[i] * 2)
    return d
