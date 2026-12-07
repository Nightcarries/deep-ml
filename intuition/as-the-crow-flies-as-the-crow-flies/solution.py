def distance(a, b):
    sum = 0
    for i in range(0, len(a)):
        sum += (a[i]-b[i])**2
    return sum**0.5
    pass
