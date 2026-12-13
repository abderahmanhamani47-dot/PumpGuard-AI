import pandas as pd
import numpy as np
import matplotlib.pyplot as mp
data=pd.read_csv("simulation_data.csv")
print(data.info())
print(data.describe())
print(data.shape)
print(data.isnull().sum())
print(data.duplicated().sum())
print(data.dtypes)
mp.plot(data["temperature"])

mp.title("Temperature Evolution")
mp.xlabel("Measurements")
mp.ylabel("Temperature (°C)")

mp.show()
mp.plot(data["velocity"])

mp.title("velocity Evolution")
mp.xlabel("Measurements")
mp.ylabel("velocity ")

mp.show()
mp.plot(data["presures"])

mp.title("presures Evolution")
mp.xlabel("Measurements")
mp.ylabel("presures ")

mp.show()
print(data.isnull().sum())
print(data.duplicated().sum())
print(data.dtypes)