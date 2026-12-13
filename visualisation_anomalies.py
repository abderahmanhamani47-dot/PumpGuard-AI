import pandas as pd
import matplotlib.pyplot as plt

data = pd.read_csv("simulation_data_anomalies.csv")

plt.plot(data["temperature"])
plt.title("Temperature Evolution")
plt.xlabel("Measurements")
plt.ylabel("Temperature")
plt.show()