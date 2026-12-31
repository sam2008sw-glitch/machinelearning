from statistics import analyze_data
from data import create_data, add_extreme_hours
from diagram import show_histogram

data = create_data()

print("före extrema värden:")

average,middle, mode_value = analyze_data(data)

print("medelvärde:", average)
print("median:", middle)
print("typvärde:", mode_value)

show_histogram(data)

data = add_extreme_hours(data)

print("efter extrema värdlen:",)

average,middle, mode_value = analyze_data(data)

print("medelvärde:", average)
print("median:", middle)
print("typvärde:", mode_value)

show_histogram(data)