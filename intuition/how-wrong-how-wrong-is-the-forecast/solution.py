import math
def wrongness(forecast, actual):
    # forecast, actual: temperatures, one per day
    # return how wrong the forecast was (0 = perfect)
    squared_errors = [(f - a) ** 2 for f, a in zip(forecast, actual)]
    return math.sqrt(sum(squared_errors) / len(squared_errors))
    pass
