import pandas as pd

# Charger les donnees sales
data = pd.read_csv("simulation_data_dirty.csv")

# Creer une copie
data_clean = data.copy()

# Supprimer les doublons
data_clean = data_clean.drop_duplicates()

# Calculer la mediane
median_temperature = data_clean["temperature"].median()

# Remplacer les valeurs manquantes
data_clean["temperature"] = data_clean["temperature"].fillna(median_temperature)

# Verifier le nettoyage
print(data_clean.isnull().sum())
print(data_clean.duplicated().sum())

# Sauvegarder les donnees propres
data_clean.to_csv("simulation_data_clean.csv", index=False)