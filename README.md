# NetGuard AI

Système de détection d'intrusions réseau par Machine Learning.

## Dataset
UNSW-NB15 (fichiers train et test, disponibles sur Kaggle), à placer dans `data/` sous les noms `unsw_train.csv` et `unsw_test.csv`.

## Modèles et résultats

| Modèle | Accuracy | Rappel | F1 |
|---|---|---|---|
| Decision Tree | 0,864 | 0,956 | 0,885 |
| Random Forest | 0,872 | 0,985 | 0,894 |
| **XGBoost** | **0,873** | 0,982 | **0,895** |

Le meilleur modèle est XGBoost. Les modèles détectent presque toutes les attaques (rappel supérieur à 95 %) mais génèrent environ 9 700 fausses alertes sur 82 332 flux de test.

## Utilisation
1. `pip install -r requirements.txt`
2. Exécuter le notebook `notebooks/netguard.ipynb` (génère le modèle dans `results/`)
3. `streamlit run app/app.py`
4. Importer `results/exemple_flux.csv` dans l'application.

## Limites
Résultats obtenus sur un dataset public en environnement contrôlé, pas sur du trafic réel.