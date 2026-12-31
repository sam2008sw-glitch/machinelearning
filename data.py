import numpy as np
def create_data():
    data = np.random.randint(0, 26, 100)
    return data
def add_extreme_hours(data):
    extreme_hours = [60,65,70,75,80]
    data = np.append(data,extreme_hours)
    return data
 