import pandas as pd
from sklearn.ensemble import IsolationForest

data=pd.read_csv("simulation_data_anomalies.csv")
X=data[["temperature","presures","velocity","vibration"]]
model=IsolationForest(contamination=0.05,random_state=45)

predictions =model.fit_predict(X)


data["anomaly_detected"]=predictions

print(data["anomaly_detected"].value_counts())
data.to_csv("simulation_data_detected.csv",index=False)