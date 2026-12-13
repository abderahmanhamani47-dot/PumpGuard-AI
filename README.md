# PumpGuard AI

### AI-Based Anomaly Detection for Water Pumping Stations

## Project Overview

PumpGuard AI is a personal prototype designed to simulate the monitoring of a water pumping station and detect abnormal operating conditions using Machine Learning.

The project is inspired by the internship topic:

**Automated and Explainable Detection of Operating Conditions and Failures in Pumping Stations.**

## Objectives

- Generate synthetic sensor data.
- Explore and clean collected data.
- Simulate abnormal operating conditions.
- Detect anomalies using Isolation Forest.
- Evaluate the model using Precision, Recall and F1-score.
- Explore explanations of detected anomalies.

## Technologies

- Python
- NumPy
- Pandas
- Matplotlib
- Scikit-learn
- SHAP

## Project Workflow

1. Synthetic Data Generation
2. Data Exploration
3. Data Cleaning
4. Anomaly Simulation
5. Data Visualization
6. Machine Learning Anomaly Detection
7. Model Evaluation
8. Anomaly Explanation

## Machine Learning Model

The project uses Isolation Forest, an unsupervised machine learning algorithm designed to identify unusual observations.

## Evaluation

The model was evaluated using a separate test dataset.

Results obtained on the synthetic test data:

- Accuracy: 82%
- Recall (anomaly class): 100%
- Precision (anomaly class): 19%
- F1-score (anomaly class): 0.32

The results show that the model detected all anomalies in the test set, but also generated false alarms.

## Dataset

The project uses **synthetic data**, not real industrial data from SDEA.

Simulated sensor measurements include:

- Temperature
- Pressure
- Flow
- Vibration

## Limitations

This prototype is an educational project. Its thresholds and simulated sensor values are illustrative and must not be considered real industrial operating limits.

Further work could include improved anomaly detection, automatic fault diagnosis, alert generation and an interactive dashboard.

## Author

Abderrahmane Hamani  
Engineering Student – Computer Science  
Polytech Nancy – Université de Lorraine
