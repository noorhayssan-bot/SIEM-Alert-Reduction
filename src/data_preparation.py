import pandas as pd
from pathlib import Path

# Chemins
RAW_DIR = Path("data/raw")
PROCESSED_DIR = Path("data/processed")
PROCESSED_DIR.mkdir(parents=True, exist_ok=True)

print("Chargement du dataset CICIDS2017...")

# Récupérer tous les fichiers CSV
files = list(RAW_DIR.glob("MachineLearningCSV/*.csv"))
if not files:
    raise FileNotFoundError("Aucun fichier CSV trouvé dans data/raw/MachineLearningCSV/")

print(f" {len(files)} fichiers trouvés.")

# Charger tous les fichiers CSV
df_list = []
for f in files:
    temp = pd.read_csv(f, low_memory=False)
    temp.columns = temp.columns.str.strip()  # Nettoyer les espaces dans les noms
    df_list.append(temp)

df = pd.concat(df_list, ignore_index=True)

print(f" Dataset chargé : {len(df):,} lignes et {len(df.columns)} colonnes")

# Filtrer uniquement les alertes (enlever le trafic BENIGN)
alerts = df[df['Label'] != 'BENIGN'].copy()

print(f"🔍 {len(alerts):,} alertes détectées (trafic malveillant)")

# Création des colonnes SIEM
alerts['type_alerte'] = alerts['Label'].str.strip()

# Mapping de sévérité selon les types d'attaque
severity_map = {
    'DDoS': 'Haute',
    'DoS Hulk': 'Haute',
    'DoS GoldenEye': 'Haute',
    'DoS slowloris': 'Haute',
    'DoS Slowhttptest': 'Haute',
    'Heartbleed': 'Critique',
    'FTP-Patator': 'Moyenne',
    'SSH-Patator': 'Moyenne',
    'Web Attack – Brute Force': 'Moyenne',
    'Web Attack – XSS': 'Moyenne',
    'Web Attack – Sql Injection': 'Haute',
    'Infiltration': 'Critique',
    'Bot': 'Haute',
    'PortScan': 'Basse'
}

alerts['severite'] = alerts['type_alerte'].map(severity_map).fillna('Moyenne')

# Créer une colonne timestamp fictive (car elle n'existe pas dans le dataset)
# On va créer des timestamps espacés de 1 seconde à partir du 3 juillet 2017
import numpy as np
start_date = pd.Timestamp('2017-07-03 00:00:00')
alerts['timestamp'] = [start_date + pd.Timedelta(seconds=i) for i in range(len(alerts))]

# Ajouter des colonnes utiles pour l'analyse SIEM
alerts['source_ip_anonyme'] = 'IP_' + (alerts.index % 1000).astype(str)  # IPs anonymisées
alerts['destination_port'] = alerts['Destination Port']
alerts['protocol'] = np.where(
    alerts['Flow Duration'] > 1000000,  # ← virgule ici
    'TCP',
    np.where(alerts['Flow Duration'] > 100000, 'UDP', 'ICMP')
)

# Sélectionner les colonnes importantes pour le SIEM
colonnes_siem = [
    'timestamp',
    'type_alerte',
    'severite',
    'source_ip_anonyme',
    'Destination Port',
    'protocol',
    'Flow Duration',
    'Total Fwd Packets',
    'Total Backward Packets',
    'Flow Bytes/s',
    'Flow Packets/s',
    'Label'
]

alerts_siem = alerts[colonnes_siem].copy()

# Sauvegarde
output_file = PROCESSED_DIR / "alerts_siem.csv"
alerts_siem.to_csv(output_file, index=False)

print(f"\n Préparation terminée !")
print(f" {len(alerts_siem):,} alertes SIEM créées")
print(f" Fichier sauvegardé → {output_file}")
print(f"\n Répartition par type d'attaque :")
print(alerts_siem['type_alerte'].value_counts())