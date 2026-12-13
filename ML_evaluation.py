import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.ensemble import IsolationForest
from sklearn.metrics import confusion_matrix, classification_report
data=pd.read_csv("simulation_data_detected.csv")

data["true_anomaly"]=0

data.loc[100:120,"true_anomaly"]=1
data.loc[300:320,"true_anomaly"]=1
data.loc[500:520,"true_anomaly"]=1
data.loc[700:720,"true_anomaly"]=1
X=data[["temperature","presures","velocity","vibration"]]

Y=data["true_anomaly"]

X_train,X_test,Y_train,Y_test=train_test_split(
    X,Y,test_size=0.2,random_state=45,stratify=Y

)
X_train_normal=X_train[Y_train==0]
model=IsolationForest(contamination="auto",
    random_state=45)
model.fit(X_train_normal)
predictions=model.predict(X_test)
y_pred = (predictions == -1).astype(int)

# 11. Afficher la matrice de confusion
print("Matrice de confusion :")
print(confusion_matrix(Y_test, y_pred))

# 12. Afficher le rapport de classification
print("Rapport de classification :")
print(classification_report(Y_test, y_pred))
