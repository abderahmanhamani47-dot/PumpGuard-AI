import numpy as np
import pandas as pd
horaires=pd.date_range(start="01-01-2026",periods=2000,freq="5min")
np.random.seed(45)
temperature=np.random.normal(55,5,2000)
presures=np.random.normal(12,1,2000)
velocity=np.random.normal(5,1,2000)
vibration = np.random.normal(2, 0.5, 2000)
data=pd.DataFrame({"temperature":temperature,"presures":presures,"velocity":velocity,"vibration":vibration,"horaires":horaires})
#ici on essayer de simuler des probléme dans les données pour met en jeu le nettoyage de donner
data.loc[10:15, "temperature"] = np.nan
data.iloc[30:35]
data = pd.concat([data, data.iloc[30:35]], ignore_index=True)
print(data)
data.to_csv("simulation_data_dirty.csv",index=False)
