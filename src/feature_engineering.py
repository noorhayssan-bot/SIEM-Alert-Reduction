import pandas as pd
import numpy as np
from sklearn.preprocessing import LabelEncoder, RobustScaler
import joblib
from pathlib import Path

def run_feature_engineering():
    PROCESSED_DIR = Path("data/processed")
    MODELS_DIR    = Path("models")
    MODELS_DIR.mkdir(exist_ok=True)

    print("🔄 Chargement des alertes...")
    df = pd.read_csv(PROCESSED_DIR / "alerts_siem.csv", low_memory=False)
    df.columns = df.columns.str.strip()

    # Encodage type d'alerte
    le_type = LabelEncoder()
    df['type_enc'] = le_type.fit_transform(df['type_alerte'])

    # Encodage sévérité
    severity_order = {'Basse': 0, 'Moyenne': 1, 'Haute': 2}
    df['sev_enc'] = df['severite'].map(severity_order)

    # Features temporelles
    df['timestamp']  = pd.to_datetime(df['timestamp'], errors='coerce')
    df['hour']       = df['timestamp'].dt.hour
    df['dayofweek']  = df['timestamp'].dt.dayofweek
    df['is_weekend'] = (df['timestamp'].dt.dayofweek >= 5).astype(int)

    # Groupement IP source
    top_src = df['source_ip_anonyme'].value_counts().nlargest(120).index
    df['src_group'] = df['source_ip_anonyme'].apply(
        lambda x: x if x in top_src else 'OTHER'
    )
    le_src = LabelEncoder()
    df['src_enc'] = le_src.fit_transform(df['src_group'])

    # Features numériques
    df['flow_duration_log'] = np.log1p(df['Flow Duration'] / 1_000_000)
    df['total_packets']     = df['Total Fwd Packets'] + df['Total Backward Packets']
    df['fwd_ratio']         = df['Total Fwd Packets'] / (df['Total Backward Packets'] + 1)

    # Features finales
    features = [
        'type_enc', 'sev_enc', 'hour', 'dayofweek', 'is_weekend',
        'src_enc', 'flow_duration_log', 'total_packets', 'fwd_ratio'
    ]

    X = df[features].replace([np.inf, -np.inf], np.nan).fillna(0)

    # Scaling
    scaler = RobustScaler()
    scaler.fit(X)

    # Sauvegarde
    df.to_pickle(PROCESSED_DIR / "alerts_fe.pkl")
    joblib.dump(scaler,  MODELS_DIR / "scaler_robust.pkl")
    joblib.dump(le_type, MODELS_DIR / "le_type.pkl")
    joblib.dump(le_src,  MODELS_DIR / "le_src.pkl")

    print(f"✅ Feature Engineering terminé !")
    print(f"   {len(df):,} alertes préparées")
    print(f"   {len(features)} features créées")
    return df, scaler, features

if __name__ == "__main__":
    run_feature_engineering()