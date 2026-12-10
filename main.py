import numpy as np
from statistics import analyze_data
from data import create_data
from diagram import show_histogram
data_analyze = create_data()
print("Antal värden:", len(data_analyze))
print("Första tio värdena:", data_analyze[:10])
average,middle,mode_value = analyze_data(data_analyze)
print("medelvärdet:", average)
print("median:", middle)
print("typvärde:", mode_value)
show_histogram(data_analyze)