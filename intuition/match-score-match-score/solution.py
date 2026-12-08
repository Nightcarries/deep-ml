def match(taste, movie):
    sum = 0
    for i in range(0, len(taste)):
        sum += taste[i]*movie[i]
    return sum
    pass
