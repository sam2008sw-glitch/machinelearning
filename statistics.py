import numpy as np
from scipy import stats
def analyze_data(data):
    average = np.mean(data)
    middle = np.median(data)
    mode_value = stats.mode(data).mode
    return average, middle, mode_value
