# 📊 Résultats — SIEM Alert Reduction

## Données
- Dataset : CICIDS2017
- Alertes initiales : 557 646
- Features créées : 9

## K-Means (K=5)
| Cluster | Taille | Type dominant |
|---|---|---|
| 0 | 19 380 | FTP/SSH Patator |
| 1 | 498 391 | DoS Hulk / PortScan |
| 2 | 20 497 | Web Attacks |
| 3 | 19 360 | DDoS / GoldenEye |
| 4 | 18 | Infiltration / Heartbleed |

- **Silhouette Score : 0.879 ⭐**

## DBSCAN (50k sample)
- Clusters trouvés : 12
- Alertes groupées : 43 811 (87.6%)
- Alertes bruit : 6 189 (12.4%)

## Gain SOC
- Réduction : 557 646 alertes → 5 incidents
- Temps analyste économisé : ~99.9%