import numpy as np
def analyze_data(data):
    average = np.mean(data)
    middle = np.median(data)
    return average, middle
