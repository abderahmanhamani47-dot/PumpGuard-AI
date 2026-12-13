
import pandas as pd
import shap
import matplotlib.pyplot as plt

from sklearn.ensemble import IsolationForest

# Charger les données
data = pd.read_csv("simulation_data_anomalies.csv")

# Sélectionner les capteurs
X = data[["temperature", "presures", "velocity", "vibration"]]

# Entraîner le modèle
model = IsolationForest(contamination=0.05, random_state=45)
model.fit(X)

# Sélectionner une observation
observation = X.iloc[[100]]

# Créer l'explicateur
background = shap.sample(X, 50, random_state=45)

explainer = shap.Explainer(
    model.decision_function,
    background,
    algorithm="permutation"
)

# Calculer les valeurs SHAP
shap_values = explainer(observation, max_evals=20)

# Afficher l'explication
shap.plots.waterfall(shap_values[0])

plt.show()
