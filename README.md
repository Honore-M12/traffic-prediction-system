# Traffic Prediction System

**Régulation intelligente des feux de circulation par prédiction du trafic**

Projet du module *Artificial Intelligence and Big Data* — ENSA Marrakech, RSSP-5, année universitaire 2026 – 2027.
Encadrant : Pr. Hamada El Kabtane.

![Python](https://img.shields.io/badge/Python-3.12-3776AB?logo=python&logoColor=white)
![SUMO](https://img.shields.io/badge/SUMO-1.28.0-2E7D32)
![scikit-learn](https://img.shields.io/badge/scikit--learn-1.9.1-F7931E?logo=scikit-learn&logoColor=white)
![Streamlit](https://img.shields.io/badge/Streamlit-dashboard-FF4B4B?logo=streamlit&logoColor=white)

Un feu à cycle fixe applique le même programme à l'heure de pointe, la nuit ou un jour férié. Ce projet part de la question suivante :

> Comment prédire le trafic à partir de données historiques, et utiliser cette prédiction pour réguler les feux plus efficacement qu'un cycle fixe ?

Le dépôt contient la chaîne complète, de la mesure à l'écran : préparation des données, comparaison de huit modèles de prédiction, module de décision sous contraintes de sécurité, simulation SUMO et tableau de bord interactif.

## Sommaire

- [Résultats clés](#résultats-clés)
- [Architecture](#architecture)
- [Structure du dépôt](#structure-du-dépôt)
- [Installation](#installation)
- [Utilisation](#utilisation)
- [Fonctionnement de chaque composant](#fonctionnement-de-chaque-composant)
- [Résultats détaillés](#résultats-détaillés)
- [Limites](#limites)
- [Reproductibilité](#reproductibilité)
- [Documentation](#documentation)
- [Données et références](#données-et-références)
- [Équipe](#équipe)

## Résultats clés

| | Résultat |
|---|---|
| **Modèle retenu** | Régression linéaire (choisie parmi 8 modèles par grille pondérée) |
| **Prédiction** | Débit des 5 prochaines minutes, MAE 19,99 véhicules / 5 min, soit environ 4,9 % du trafic |
| **Gain sur la persistance** | −13,1 % d'erreur sur le jeu de test (−13,6 % sur la validation) |
| **Temps d'attente** | 12,25 s → 8,06 s par véhicule, **−34,3 %** face à un cycle fixe de 90 s (18 journées simulées) |
| **Face au meilleur cycle fixe** | Gain d'environ **8 à 12 %** seulement (meilleur cycle fixe testé : 55 s) |
| **Coût** | Nombre d'arrêts par véhicule **+14 %** |
| **Domaine d'usage** | Moins bon que le cycle fixe quand l'axe est saturé (2 700 véh/h au pic) |

Les deux chiffres (34 % et 8 à 12 %) doivent toujours être cités ensemble. Tous les résultats viennent d'une simulation sur un carrefour fictif, sans validation sur site réel (voir [Limites](#limites)).

## Architecture

Le système est une chaîne de composants indépendants qui ne communiquent que par des fichiers aux formats documentés. Un composant peut être modifié sans casser les autres tant qu'il respecte le format convenu.

![Architecture globale](docs/img/architecture.png)

| Composant | Lit | Produit |
|---|---|---|
| Préparation des données | Données brutes | `train.csv`, `val.csv`, `test.csv` |
| Modèle de prédiction | Les trois fichiers ci-dessus | `models/best_model.pkl`, `results/metrics*.csv`, `results/predictions_test.csv`, `results/feature_importance.csv` |
| Module de décision | Le débit prévu | Durées de vert |
| Simulation SUMO | Le trafic, le modèle, le module de décision | `results/simulation.csv`, `results/simulation_summary.csv` |
| Tableau de bord | Tous les fichiers de résultats et le modèle | Pages interactives |

La source de prédiction utilisée par la simulation est interchangeable : modèle appris, persistance, prévision parfaite ou fichier de prédictions. Cela permet de tester ce que la prévision apporte réellement à la régulation.

## Structure du dépôt

```
traffic-prediction-system/
├── data/
│   ├── raw/                  traffic_weather_full2020.csv (jeu brut Kaggle, 17 colonnes)
│   └── processed/            dataset_A_cleaned.csv, train.csv, val.csv, test.csv
├── notebooks/
│   ├── 01_analyse_et_nettoyage.ipynb   préparation des données
│   └── 03_models.ipynb                 8 modèles, comparaison, sélection, export
├── src/
│   └── features.py           variables, pipeline, charger_donnees_modele(), construire_entree(), RegresseurBorne
├── models/
│   ├── best_model.pkl        modèle final (pipeline complète, un seul fichier)
│   └── model_info.json       colonnes d'entrée, conventions, performances, versions, seuils
├── regulation/
│   ├── config.py             tous les paramètres et hypothèses, commentés
│   ├── decision.py           module de décision, predict_green_time()
│   ├── predictors.py         sources de prédiction (modèle, persistance, CSV)
│   ├── features.py           préparation des colonnes d'entrée du modèle
│   ├── network.py            construction du réseau SUMO
│   ├── demand.py             débit du dataset -> véhicules SUMO
│   ├── run_sumo.py           simulation cycle fixe contre régulation adaptative (TraCI)
│   ├── visualiser.py         deux fenêtres sumo-gui côte à côte
│   ├── indicators.py         calcul des indicateurs
│   └── check_model.py        vérification du modèle rechargé
├── sumo_scenario/            réseau SUMO du carrefour fictif (c.net.xml, ...)
├── dashboard/
│   ├── app.py                page d'accueil
│   ├── donnees.py, style.py  chargement des données (cache), style commun
│   ├── pages/                2_Exploration, 3_Comparaison_modeles, 4_Meilleur_modele,
│   │                         5_Regulation_feux, 6_Prediction
│   └── assets/               icône et vidéo de la simulation
├── results/                  sorties du modèle et de la simulation (CSV, figure)
├── result_view/              indicateurs du créneau visualisé dans sumo-gui
├── docs/                     rapport, présentation et fiches par composant
├── test_decision.py          test des bornes de sécurité du module de décision
└── requirements.txt
```

## Installation

**Prérequis**

- Python 3.12
- SUMO 1.28 avec la variable d'environnement `SUMO_HOME` définie. Nécessaire uniquement pour la simulation et la visualisation sumo-gui ; le dashboard et le modèle n'en ont pas besoin.

**Étapes**

```bash
git clone https://github.com/Honore-M12/traffic-prediction-system.git
cd traffic-prediction-system

python -m venv .venv
source .venv/bin/activate          # Windows : .venv\Scripts\activate

pip install -r requirements.txt    # modèle, régulation, simulation
pip install streamlit plotly       # dashboard
pip install matplotlib seaborn xgboost lightgbm jupyter   # notebooks seulement
```

La version de scikit-learn est fixée à `1.9.1` : un modèle sauvegardé ne se recharge de façon fiable qu'avec les versions qui l'ont produit (enregistrées dans `models/model_info.json`).

**Toutes les commandes se lancent depuis la racine du dépôt.** Le fichier `best_model.pkl` fait référence à `src/features.py`, qui doit donc rester importable depuis la racine.

## Utilisation

### Lancer le tableau de bord

```bash
streamlit run dashboard/app.py
```

Six pages : accueil (indicateurs clés et filtres), exploration des données, comparaison des modèles, qualité du meilleur modèle, régulation des feux (cycle fixe contre adaptative) et prédiction interactive.

| Accueil | Prédiction interactive |
|---|---|
| ![Accueil du dashboard](docs/img/dashboard_accueil.png) | ![Page de prédiction](docs/img/dashboard_prediction.png) |

Le dashboard ne recalcule rien de lourd : il lit les fichiers de `results/` et `models/`.

### Lancer la simulation SUMO

```bash
# Test rapide, sans modèle (prédiction = débit des 5 minutes précédentes)
python -m regulation.run_sumo --data data/processed/test.csv

# Avec le modèle sauvegardé, sur les 18 journées de test (30 à 40 minutes)
python -m regulation.run_sumo --data data/processed/test.csv \
  --predictor model --model-info models/model_info.json --days all --rebuild-net
```

| Option | Rôle |
|---|---|
| `--predictor` | `persistence` (défaut), `oracle` (prévision parfaite), `csv` (avec `--predictions`) ou `model` (avec `--model-info`) |
| `--days 2020-05-19,2020-05-23` | journées à simuler ; `all` pour les 18 journées |
| `--peak-vph 1500` | demande de l'axe principal au pic (défaut 2 100 véh/h) |
| `--fixed-green 34 --fixed-side-green 16` | verts du cycle fixe de référence (défaut 56 s / 24 s, cycle 90 s) |
| `--seed 42` | graine (résultats identiques à chaque lancement) |
| `--rebuild-net` | reconstruit le réseau SUMO |
| `--gui` | ouvre sumo-gui |

Les sorties sont écrites dans `results/simulation.csv` (une ligne par tranche de 5 minutes) et `results/simulation_summary.csv` (indicateurs par journée et globaux).

### Visualiser la simulation dans sumo-gui

```bash
python -m regulation.visualiser --data data/processed/test.csv \
  --predictor model --model-info models/model_info.json
```

Deux fenêtres côte à côte avancent sur exactement le même trafic : cycle fixe à gauche, régulation adaptative à droite. Les véhicules sont colorés selon leur temps d'attente (vert, jaune, rouge). Options principales : `--window 17:00-18:30`, `--day 2020-05-23`, `--delay 100`, `--successif`, `--headless`.

### Vérifier le modèle

```bash
python -m regulation.check_model --data data/processed/test.csv \
  --model-info models/model_info.json --predictions results/predictions_test.csv
```

Le contrôle recalcule la MAE sur `test.csv` : on doit retrouver **19,991**, avec un écart de 0 avec `results/predictions_test.csv`.

### Tester le module de décision

```bash
python test_decision.py
```

Vérifie que les bornes de sécurité (verts de 10 à 60 s, cycle de 40 à 120 s) ne sont jamais dépassées pour tous les débits et toutes les heures, et que plus de trafic donne plus de vert à l'axe principal.

### Utiliser la prédiction dans son propre code

```python
from regulation.decision import predict_green_time

# Débit prévu déjà connu
predict_green_time({"hour": 17, "minute": 30, "predicted_flow": 740})

# Débit calculé par le modèle à partir de l'historique
from regulation.predictors import ModelPredictor, load_model_info
info = load_model_info("models/model_info.json")
model = ModelPredictor("models/" + info["fichier"], info["variables_entree"])
# historique : DataFrame d'au moins 36 observations passées (pas de 5 min),
# colonnes traffic_flow et speed_kmh
predict_green_time({"historique": historique, "instant": "2020-05-19 17:30",
                    "temp_celsius": 18, "wind_speed_kmh": 10, "precip_mm": 0,
                    "weather_condition": "Fair", "ferie": False}, predictor=model)
```

Retour : `predicted_flow`, `congestion_level` (`faible`, `moyen`, `élevé`) et `congestion_color`, `load_ratio`, `green_main_s` (axe principal), `green_secondary_s` (rue latérale), `clearance_s`, `cycle_s`, `offsets_s`.

Conventions à respecter : `week_day` va de 1 (lundi) à 7 (dimanche), donc `isoweekday()` et non `weekday()` ; le modèle exige au moins 36 observations d'historique ; `holidays` vaut 1 pour les jours fériés et pour tous les week-ends, comme dans le jeu de données.

## Fonctionnement de chaque composant

### 1. Données

Jeu *US Traffic Data with Weather and Calendar* : 34 823 mesures toutes les 5 minutes, du 1er février au 31 mai 2020, sur un tronçon autoroutier de Los Angeles (capteurs PeMS), avec météo horaire et calendrier. Après nettoyage : 34 820 lignes, 9 colonnes conservées sur 17, unités SI, aucune valeur extrême supprimée.

Découpage **chronologique** 70 / 15 / 15 (jamais mélangé) :

| Fichier | Lignes | Période |
|---|---|---|
| `train.csv` | 24 374 | 1er février au 25 avril |
| `val.csv` | 5 223 | 25 avril au 13 mai |
| `test.csv` | 5 223 | 13 mai au 31 mai |

Règle centrale : ne jamais utiliser le futur. Les variables d'historique ne regardent que le passé, et la vitesse mesurée au même instant que le débit est écartée (fuite de données).

![Débit moyen journalier](docs/img/debit_journalier.png)

Le confinement de 2020 crée un changement de régime : 502 véhicules / 5 min en février, 333 en avril. Les trois jeux n'ont donc pas le même niveau de trafic.

### 2. Modèle de prédiction

Huit modèles de six familles, comparés à trois références simples (persistance, moyenne par heure, moyenne globale) : régression linéaire, Decision Tree, Random Forest, XGBoost, LightGBM, KNN, SVM, MLP. Tous passent par la même pipeline, réglés par validation croisée temporelle. Le choix suit une grille pondérée fixée avant les résultats :

| Critère | Poids |
|---|---|
| Performance | 40 % |
| Généralisation | 20 % |
| Temps de prédiction | 15 % |
| Robustesse | 15 % |
| Interprétabilité | 5 % |
| Temps d'entraînement | 5 % |

La régression linéaire arrive première dans les quatre pondérations testées (score d'environ 91 sur 100). Le classement est serré : LightGBM a une MAE un peu plus basse (écart de 2,8 %, statistiquement réel mais faible en pratique). Le modèle final est réentraîné sur train + validation et évalué une seule fois sur le test.

Importance des variables (permutation) : historique du débit 98,9 %, calendrier 1,1 %, vitesse passée et météo sans effet mesurable. Le trafic des 5 prochaines minutes se déduit donc du trafic des minutes précédentes.

### 3. Module de décision

Pour chaque tranche de 5 minutes, il cherche le cycle et le partage du vert qui minimisent le retard total estimé (formule du retard uniforme du Highway Capacity Manual), dans des bornes de sécurité :

| Contrainte | Valeur |
|---|---|
| Vert minimum | 10 s |
| Vert maximum | 60 s |
| Durée de cycle | 40 à 120 s |
| Dégagement après chaque vert | 5 s (4 s de jaune, 1 s de tout-rouge) |

La demande de la rue latérale n'est pas mesurée : le contrôleur n'en connaît que la tendance horaire, majorée d'une marge de prudence (`SIDE_SAFETY` = 1,3). Tous les paramètres sont dans `regulation/config.py`.

### 4. Simulation SUMO

Carrefour fictif construit à partir des données (qui ne décrivent qu'un tronçon, sans distinction de voies) : un axe principal à sens unique, 2 voies, 50 km/h, croisé par une rue latérale à double sens, un seul carrefour à feux, tout le monde va tout droit. Le débit du jeu de données est converti en véhicules (arrivées de Poisson, graine fixée). **Les deux scénarios reçoivent exactement le même fichier de véhicules** : l'écart mesuré vient de la seule régulation.

![Cycle fixe contre régulation adaptative dans SUMO](docs/img/sumo_cycle_fixe_vs_adaptatif.png)

Indicateurs : temps d'attente moyen (principal), longueur des files, vitesse moyenne, arrêts par véhicule, émissions de CO₂.

### 5. Tableau de bord

Application Streamlit et Plotly en six pages, avec filtres communs (période, jours, plages horaires, type de jour) et code couleur vert, orange, rouge pour le niveau de trafic (faible jusqu'à 303 véhicules / 5 min, moyen jusqu'à 537, élevé au-delà). La page de prédiction construit l'entrée du modèle avec `construire_entree`, interroge `best_model.pkl` et affiche le débit prévu avec son niveau de congestion. La page de régulation intègre la vidéo de la simulation.

## Résultats détaillés

### Prédiction (jeu de test, évalué une seule fois)

| Modèle | MAE | RMSE | R² | Erreur / trafic |
|---|---|---|---|---|
| **Régression linéaire (finale)** | **19,99** | 27,92 | 0,974 | 4,92 % |
| Persistance | 23,01 | 31,62 | 0,967 | 5,66 % |
| Moyenne par heure | 45,33 | 60,70 | 0,877 | 11,16 % |

L'écart avec la persistance (−3,02 véhicules, intervalle de confiance à 95 % de −3,35 à −2,75) est statistiquement fiable : le modèle la bat dans les 6 blocs du test.

![Débit réel et prédit](results/figure_reel_predit.png)

### Régulation (18 journées, 618 551 véhicules, cycle fixe de 90 s)

| Indicateur | Cycle fixe | Régulation adaptative | Évolution |
|---|---|---|---|
| Temps d'attente moyen (s / véhicule) | 12,25 | 8,06 | −34,3 % |
| Longueur moyenne des files (véhicules) | 4,71 | 3,13 | −33,6 % |
| Vitesse moyenne (km/h) | 33,83 | 35,61 | +5,3 % |
| Arrêts par véhicule | 0,548 | 0,625 | +14,0 % (dégradation) |
| CO₂ (g / véhicule) | 149,4 | 145,1 | −2,9 % |

Le gain est positif tous les jours (de −28,3 % le 30 mai à −38,2 % le 17 mai). L'objectif du cahier des charges (−15 %) est atteint face au cycle de 90 s. La régulation fait moins bien que le cycle fixe dans seulement 2,8 % des tranches de 5 minutes.

![Comparaison du 14 mai 2020](docs/img/comparaison_14_mai.png)

### Honnêteté sur la comparaison

Le cycle de 90 s est un plan classique, pas un plan optimisé. En essayant d'autres réglages sur le 19 mai, le meilleur cycle fixe est de 55 s (31 s de vert pour l'axe, 14 s pour la rue latérale) :

| Cycle fixe | 40 s | 45 s | 50 s | 55 s | 60 s | 70 s | 80 s | 90 s | 110 s |
|---|---|---|---|---|---|---|---|---|---|
| Attente moyenne (s) | 44,1 | 12,7 | 9,8 | 9,2 | 9,5 | 10,4 | 12,1 | 12,5 | 15,3 |

Face à ce meilleur cycle, le gain tombe à environ 8 à 12 %, sous l'objectif de 15 %.

### Gain selon l'heure

| Heure | Débit (véh / 5 min) | Attente fixe | Attente adaptative | Gain |
|---|---|---|---|---|
| 3 h | 147 | 10,0 s | 5,3 s | 47 % |
| 8 h | 450 | 10,6 s | 6,3 s | 41 % |
| 12 h | 574 | 11,9 s | 7,8 s | 34 % |
| 16 h | 617 | 14,2 s | 10,6 s | 25 % |
| 20 h | 417 | 12,5 s | 7,1 s | 43 % |

Le gain est le plus faible aux heures les plus chargées, précisément quand la régulation serait la plus utile.

### Robustesse (journée du 19 mai)

| Variante | Résultat |
|---|---|
| Autre graine aléatoire | gain de 32,0 % (contre 32,6 %) |
| Trafic plus léger (1 500 véh/h au pic) | gain de 43,8 % |
| **Trafic plus lourd (2 700 véh/h au pic, axe saturé)** | **attente de 18,6 s à 23,2 s : la régulation fait moins bien que le cycle fixe** |

![Durées de vert adaptatives](docs/img/durees_vert.png)

## Limites

- **Données courtes et particulières** : quatre mois, un seul tronçon, un changement de régime lié au confinement. Les scores ne représentent pas une année normale. Validation et test durent 18 jours chacun.
- **Carrefour fictif** : les données ne distinguent pas les voies, la demande de la rue latérale est reconstruite à partir d'une hypothèse de répartition. Le niveau de charge de l'axe (2 100 véh/h au pic) est un choix de conception.
- **Aucune validation sur un carrefour réel.**
- **Marge de prudence calibrée sur le test** : `SIDE_SAFETY` a été réglée sur la journée du 19 mai, qui appartient à la période de test.
- **Test non vierge** : il avait déjà été consulté une fois dans une version antérieure du travail.
- **Apport du modèle non isolé** : la simulation compare le système complet à un cycle fixe. Elle ne sépare pas ce qui vient de la qualité de la prévision de ce qui vient du simple fait d'adapter les feux à l'heure et au niveau de trafic.
- **Coût en arrêts** : +14 %, probablement dû aux cycles plus courts (explication plausible, non vérifiée).
- **Domaine d'usage borné** : moins bonne que le cycle fixe quand l'axe est saturé.
- **Un seul horizon de prédiction** (5 minutes) ; hyperparamètres réglés sur des grilles réduites ; SVM entraîné sur un tiers des données et non réglé.

## Perspectives

1. Isoler l'apport de la prévision par une étude d'ablation (prévision constante, moyenne par heure, persistance, modèle appris, prévision parfaite).
2. Horizons plus longs (15 minutes, une heure), où un modèle non linéaire pourrait devenir plus utile.
3. Mesurer la rue latérale par des détecteurs au lieu de la reconstruire.
4. Traiter la saturation : cycles plus longs quand l'axe approche de sa capacité.
5. Prédiction par voie, puis coordination de plusieurs carrefours.
6. Intervalles de prédiction (régression par quantiles) pour fixer les bornes de vert avec une marge de sécurité.
7. Apprentissage par renforcement, et élargissement des données (plus de mois, plusieurs capteurs, une année normale).

## Reproductibilité

- Graine aléatoire fixée à **42** partout (réglage des modèles, simulation, tirages statistiques).
- Versions ayant produit le modèle, enregistrées dans `models/model_info.json` : Python 3.12.10, pandas 3.1.1, NumPy 2.5.4, scikit-learn 1.9.1, LightGBM 4.7.0. SUMO 1.28.0.
- Le modèle est livré en un seul fichier, vérifié avant export par trois contrôles automatiques : mêmes prédictions après rechargement, rechargement dans un processus Python séparé, ligne d'entrée construite depuis l'historique identique à celle de l'entraînement.
- Les variables d'historique sont calculées une seule fois, dans `src/features.py`, importé par le notebook, la simulation et le dashboard.

## Documentation

| Document | Contenu |
|---|---|
| [`docs/rapport_projet.pdf`](docs/rapport_projet.pdf) | Rapport complet du projet |
| [`docs/presentation.pdf`](docs/presentation.pdf) | Présentation de soutenance |
| [`docs/honore.md`](docs/honore.md) | Données : source, nettoyage, variables, découpage, dictionnaire |
| [`docs/joel.md`](docs/joel.md) | Machine learning : 8 modèles, sélection, évaluation, livraison |
| [`docs/godwin.md`](docs/godwin.md) | Régulation et simulation : module de décision, SUMO, résultats, dépannage |
| [`docs/mireille_fouchi.md`](docs/mireille_fouchi.md) | Tableau de bord : pages, filtres, intégration |

## Données et références

- Shoaei, M. *US Traffic Data with Weather and Calendar Dataset*. Kaggle. https://www.kaggle.com/datasets/maryamshoaei/us-traffic-data-with-weather-and-calendar-dataset
- Shoaeinaeini, M., Ozturk, O. et Gupta, D. (2022). *Twitter-informed Prediction for Urban Traffic Flow Using Machine Learning*. 2022 6th International Conference on Universal Village (UV), IEEE. DOI : 10.1109/UV56588.2022.10185516. Les auteurs demandent la citation de cet article à qui exploite leurs données.
- Eclipse SUMO et TraCI : https://eclipse.dev/sumo/docs/TraCI/

## Équipe

Projet réalisé collectivement par cinq étudiants de l'ENSA Marrakech.

| Membre | Rôle |
|---|---|
| AGBEVO Kodjo Honoré | Lead et data engineering : jeu de données, nettoyage, variables, découpage chronologique, organisation du dépôt |
| BIHAHO Kossi | Machine learning : comparaison des modèles, sélection, interprétabilité, export du modèle |
| OKE ASSOGBA O. H. Godwin | Régulation et simulation : module de décision, scénario SUMO, indicateurs |
| IRERA Furaha Jospine | Tableau de bord Streamlit (avec Mireille) |
| RAKOTOMANGA Manohisoa Mireille | Tableau de bord Streamlit (avec Furaha) |

Encadrement : Pr. Hamada El Kabtane.
