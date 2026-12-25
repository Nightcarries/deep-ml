def best_slope(xs, ys):
    # xs, ys: the points, point i is (xs[i], ys[i])
    # return the slope of the line y = slope * x that fits them best
    num = 0
    den = 0
    for x,y in zip(xs,ys):
        num += x*y
        den += x**2
    return num/den
