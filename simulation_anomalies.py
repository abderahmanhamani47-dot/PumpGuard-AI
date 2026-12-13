import pandas as pd


data=pd.read_csv("simulation_data_clean.csv")
# 1. Surchauffe : 
data.loc[100:120, "temperature"] = 90

# 2. Baisse de pression : 
data.loc[300:320, "presures"] = 3

# 3. Vibrations anormales :
data.loc[500:520, "vibration"] = 8

# 4. Baisse de debit : 
data.loc[700:720, "velocity"] = 1
data.to_csv("simulation_data_anomalies.csv",index=False)