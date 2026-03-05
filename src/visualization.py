import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
from pathlib import Path

def run_visualization():
    PROCESSED_DIR = Path("data/processed")
    FIGURES_DIR   = Path("reports/figures")
    FIGURES_DIR.mkdir(parents=True, exist_ok=True)

    print("🔄 Chargement des données...")
    df = pd.read_pickle(PROCESSED_DIR / "alerts_fe.pkl")

    sns.set(style="whitegrid")

    # 1. Avant/Après
    fig, axes = plt.subplots(1, 2, figsize=(14, 6))
    type_counts = df['type_alerte'].value_counts()
    axes[0].barh(type_counts.index, type_counts.values, color='#e74c3c')
    axes[0].set_title(f"AVANT — {len(df):,} alertes", fontweight='bold')

    km_counts = df['cluster_kmeans'].value_counts().sort_index()
    axes[1].bar([f"C{i}" for i in km_counts.index],
                km_counts.values, color='#2ecc71')
    axes[1].set_title("APRÈS — 5 clusters K-Means", fontweight='bold')

    plt.suptitle("Réduction du Bruit SIEM", fontsize=14, fontweight='bold')
    plt.tight_layout()
    plt.savefig(FIGURES_DIR / "FINAL_avant_apres.png", dpi=150)
    plt.close()
    print("✅ Graphe Avant/Après sauvegardé")

    # 2. Composition clusters
    cluster_type = pd.crosstab(
        df['cluster_kmeans'],
        df['type_alerte'],
        normalize='index'
    ) * 100

    plt.figure(figsize=(16, 6))
    sns.heatmap(cluster_type, annot=True, fmt=".1f",
                cmap='YlOrRd', linewidths=0.5)
    plt.title("Composition des clusters K-Means (%)", fontweight='bold')
    plt.tight_layout()
    plt.savefig(FIGURES_DIR / "FINAL_composition_clusters.png", dpi=150)
    plt.close()
    print(" Heatmap composition sauvegardée")

    print("\n Toutes les visualisations générées !")

if __name__ == "__main__":
    run_visualization()