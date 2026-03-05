"""
SIEM Alert Reduction — Script principal
Exécute tout le pipeline en 1 commande : python main.py
"""
import time

print("=" * 55)
print("   SIEM ALERT REDUCTION — PIPELINE COMPLET")
print("=" * 55)

start = time.time()

# Étape 1 : Préparation des données
print("\n📂 ÉTAPE 1 — Préparation des données")
from src.data_preparation import run_data_preparation
run_data_preparation()

# Étape 2 : Feature Engineering
print("\n⚙️  ÉTAPE 2 — Feature Engineering")
from src.feature_engineering import run_feature_engineering
run_feature_engineering()

# Étape 3 : Clustering
print("\n🤖 ÉTAPE 3 — Clustering K-Means + DBSCAN")
from src.clustering import run_clustering
run_clustering()

# Étape 4 : Visualisations
print("\n📊 ÉTAPE 4 — Génération des visualisations")
from src.visualization import run_visualization
run_visualization()

elapsed = time.time() - start
print("\n" + "=" * 55)
print(f"   ✅ PIPELINE TERMINÉ en {elapsed/60:.1f} minutes")
print(f"   Figures : reports/figures/")
print(f"   Modèles : models/")
print(f"   Données : data/processed/")
print("=" * 55)