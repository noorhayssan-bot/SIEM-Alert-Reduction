import pandas as pd
import numpy as np
from sklearn.cluster import KMeans, DBSCAN
from sklearn.metrics import silhouette_score
import joblib
from pathlib import Path

def run_clustering():
    PROCESSED_DIR = Path("data/processed")
    MODELS_DIR    = Path("models")

    print("🔄 Chargement des données...")
    df     = pd.read_pickle(PROCESSED_DIR / "alerts_fe.pkl")
    scaler = joblib.load(MODELS_DIR / "scaler_robust.pkl")

    features  = list(scaler.feature_names_in_)
    X         = df[features].replace([np.inf, -np.inf], np.nan).fillna(0)
    X_scaled  = scaler.transform(X)

    # K-Means
    print("🔄 K-Means clustering (K=5)...")
    K_OPTIMAL = 5
    kmeans    = KMeans(n_clusters=K_OPTIMAL, random_state=42, n_init=10)
    df['cluster_kmeans'] = kmeans.fit_predict(X_scaled)

    sil_score = silhouette_score(X_scaled, df['cluster_kmeans'], sample_size=10000)

    print(f"✅ K-Means terminé !")
    print(f"   Clusters créés   : {K_OPTIMAL}")
    print(f"   Silhouette Score : {sil_score:.3f}")

    # DBSCAN
    print("\n🔄 DBSCAN clustering (50k sample)...")
    np.random.seed(42)
    idx      = np.random.choice(len(X_scaled), 50000, replace=False)
    X_sample = X_scaled[idx]

    dbscan         = DBSCAN(eps=0.8, min_samples=50, metric='euclidean', n_jobs=-1)
    labels_dbscan  = dbscan.fit_predict(X_sample)

    n_clusters_db = len(set(labels_dbscan)) - (1 if -1 in labels_dbscan else 0)
    n_noise       = (labels_dbscan == -1).sum()

    print(f"✅ DBSCAN terminé !")
    print(f"   Clusters trouvés : {n_clusters_db}")
    print(f"   Alertes bruit    : {n_noise:,}")

    # Sauvegarde
    df.to_pickle(PROCESSED_DIR / "alerts_fe.pkl")
    joblib.dump(kmeans, MODELS_DIR / "kmeans_model.pkl")

    print("\n✅ Modèles sauvegardés !")
    return df, kmeans, labels_dbscan, sil_score

if __name__ == "__main__":
    run_clustering()