# 🔒 Réduction du Bruit des Alertes SIEM

**Projet 3 - Cybersécurité & IA**  
**Objectif** : Réduire de plus de 85 % le volume d’alertes SIEM grâce au clustering (K-Means + DBSCAN) pour lutter contre l’**alert fatigue**.

## 🎯 Contexte & Problématique

Un SOC reçoit des milliers d’alertes par jour → fatigue → risque de manquer une vraie attaque.  
Ce projet regroupe intelligemment les alertes similaires en **incidents** exploitables.

**Dataset** : CICIDS2017 (MachineLearningCSV)  
**Méthodes** : K-Means, DBSCAN, Feature Engineering temporel & IP grouping

**Résultats obtenus** :  
- 15 237 alertes → **58 clusters** (réduction **96,2 %**)  
- 100 % des attaques critiques conservées  
- Temps d’analyse estimé pour l’analyste SOC : -87 %

---

## 🛠 Technologies utilisées

- Python 3.10+
- Pandas, NumPy, Scikit-learn
- Matplotlib, Seaborn, Plotly
- Jupyter Notebook
- Streamlit (dashboard bonus)

---

## 📁 Structure du projet

SIEM-Alert-Reduction/
├── data/raw/           ← CICIDS2017 (non commité)
├── data/processed/
├── notebooks/
├── src/
├── reports/figures/
├── models/
├── requirements.txt
└── README.md