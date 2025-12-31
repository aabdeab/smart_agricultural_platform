# 🌱 Smart Agricultural Platform - Plateforme Agricole Intelligente

## 📋 Résumé du Projet

La **Smart Agricultural Platform** est une solution complète de gestion et de surveillance agricole intelligente qui combine l'intelligence artificielle, l'IoT (Internet des Objets) et l'analyse de données pour optimiser les opérations agricoles. Cette plateforme permet aux agriculteurs de surveiller leurs cultures, gérer l'irrigation, analyser les données des capteurs et recevoir des recommandations automatisées pour améliorer le rendement et l'efficacité.

## 🎯 Objectifs du Projet

- **Surveillance en temps réel** : Suivi continu des paramètres environnementaux (température, humidité, humidité du sol)
- **Automatisation intelligente** : Recommandations automatiques pour l'irrigation et la fertilisation
- **Gestion centralisée** : Interface unifiée pour gérer capteurs, cultures et alertes
- **Analyse prédictive** : Utilisation de l'IA pour optimiser les décisions agricoles
- **Alertes intelligentes** : Notifications automatiques en cas de conditions critiques

## 🏗️ Architecture du Système

### Structure du Projet

```
SmartPlateform/
├── backend/                    # API Backend (FastAPI - Python)
│   ├── main.py                # Point d'entrée de l'application
│   ├── decision_logic.py      # Moteur de décision IA
│   ├── auth/                  # Authentification et sécurité
│   │   └── security.py        # Gestion JWT et bcrypt
│   ├── database/              # Gestion de la base de données
│   │   ├── base.py           # Configuration SQLAlchemy
│   │   ├── models.py         # Modèles de données
│   │   └── init_db.py        # Initialisation et données de démonstration
│   ├── routes/                # Routes API REST
│   │   ├── auth.py           # Authentification
│   │   ├── sensors.py        # Gestion des capteurs
│   │   ├── crops.py          # Gestion des cultures
│   │   ├── irrigation.py     # Planification d'irrigation
│   │   ├── weather.py        # Données météorologiques
│   │   ├── alerts.py         # Système d'alertes
│   │   └── analytics.py      # Analyses et statistiques
│   ├── schemas/               # Schémas Pydantic
│   └── middleware/            # Middlewares (gestion d'erreurs, CORS)
│
├── frontend/                  # Interface Streamlit (Python)
│   └── app.py                # Application web Streamlit
│
├── client/                    # Frontend React (JavaScript)
│   ├── src/
│   └── package.json
│
└── server/                    # Serveur Node.js (WebSocket)
    ├── index.js
    ├── controllers/           # Contrôleurs
    ├── models/                # Modèles Mongoose
    └── routes/                # Routes Express
```

### Technologies Utilisées

#### Backend (Python)
- **FastAPI** : Framework web moderne et performant
- **SQLAlchemy** : ORM pour la gestion de base de données
- **Pydantic** : Validation de données
- **JWT** : Authentification sécurisée
- **bcrypt** : Hachage de mots de passe
- **Uvicorn** : Serveur ASGI haute performance

#### Frontend
- **Streamlit** : Interface web interactive (Python)
- **React** : Framework JavaScript pour SPA
- **Plotly** : Visualisations de données interactives
- **Pandas** : Manipulation de données

#### Base de Données
- **SQLite** : Base de données relationnelle (développement)
- Support pour PostgreSQL/MySQL en production

## 📊 Fonctionnalités Principales

### 1. Gestion des Utilisateurs
- **Inscription et connexion sécurisées**
- **Rôles utilisateurs** : Admin, Utilisateur standard, Observateur
- **Authentification JWT** avec tokens d'accès
- **Gestion de profil**

### 2. Surveillance des Capteurs
- **Enregistrement de capteurs** : Température, humidité, humidité du sol
- **Lecture en temps réel** des données
- **Historique des mesures** avec horodatage
- **Visualisations graphiques** des tendances
- **Statut des capteurs** : Actif, Inactif, Maintenance

### 3. Gestion des Cultures
- **Catalogue de cultures** avec informations détaillées
- **Suivi du cycle de vie** : Date de plantation, récolte prévue
- **Gestion de superficie** en hectares
- **Notes et observations**
- **Statut** : Planté, En croissance, Récolté

### 4. Système d'Irrigation Intelligent
- **Planification automatique** basée sur les données
- **Recommandations d'irrigation** par le moteur de décision
- **Calendriers personnalisables** (quotidien, hebdomadaire, personnalisé)
- **Journaux d'exécution** avec consommation d'eau
- **Alertes** en cas de conditions critiques

### 5. Moteur de Décision IA

Le moteur de décision analyse plusieurs paramètres pour fournir des recommandations :

#### Évaluation de l'Irrigation
```python
Paramètres analysés :
- Humidité du sol (60-80% optimal)
- Température ambiante (18-28°C optimal)
- Humidité de l'air (50-70% optimal)

Décisions automatiques :
- CRITIQUE : Humidité < 30% → Irrigation immédiate (150L)
- ÉLEVÉE : Humidité < 60% → Irrigation prochainement (100L)
- MOYEN : Humidité > 90% → Arrêter l'irrigation (risque pourriture)
```

#### Ajustements Intelligents
- **Température élevée** (>30°C) : Augmentation de la quantité d'eau
- **Température basse** (<15°C) : Réduction des besoins en eau
- **Humidité basse** (<40%) : Surveillance accrue
- **Humidité élevée** (>80%) : Réduction de l'irrigation

### 6. Système d'Alertes
- **Alertes automatiques** basées sur les seuils
- **Niveaux de sévérité** : Faible, Moyen, Élevé, Critique
- **Types d'alertes** : Avertissement, Info, Critique, Succès
- **Sources** : Capteur, Météo, Irrigation, Système
- **Notifications en temps réel**
- **Gestion des alertes** : Marquage lu/non lu

### 7. Analyses et Statistiques
- **Tableau de bord** avec indicateurs clés
- **Statistiques en temps réel** :
  - Nombre total de capteurs
  - Capteurs actifs
  - Nombre de cultures
  - Alertes non lues
- **Graphiques interactifs** avec Plotly
- **Données des dernières 24 heures**
- **Export de données**

### 8. Intégration Météo
- **Prévisions météorologiques**
- **Données historiques**
- **Intégration API météo**
- **Impact sur les recommandations d'irrigation**

## 🔒 Sécurité

### Authentification
- **JWT (JSON Web Tokens)** pour l'authentification stateless
- **Tokens avec expiration** (30 minutes par défaut)
- **Refresh tokens** pour renouvellement

### Chiffrement
- **bcrypt** pour le hachage des mots de passe
- **Protection contre les attaques** par force brute
- **Sel unique** pour chaque mot de passe

### Autorisation
- **Contrôle d'accès basé sur les rôles** (RBAC)
- **Permissions granulaires**
- **Isolation des données** par utilisateur

### API
- **CORS configuré** pour les origines autorisées
- **Validation des entrées** avec Pydantic
- **Gestion des erreurs** centralisée
- **Rate limiting** (à implémenter)

## 🚀 Installation et Démarrage

### Prérequis
- Python 3.12+
- Node.js 18+ (pour le frontend React)
- pip (gestionnaire de paquets Python)
- npm (gestionnaire de paquets Node.js)

### Installation

#### 1. Cloner le projet
```bash
git clone <repository-url>
cd SmartPlateform
```

#### 2. Créer un environnement virtuel Python
```bash
python -m venv venv
venv\Scripts\activate  # Windows
# source venv/bin/activate  # Linux/Mac
```

#### 3. Installer les dépendances Python
```bash
pip install -r requirements.txt
```

#### 4. Installer les dépendances Node.js (optionnel - pour React)
```bash
cd client
npm install
cd ..
```

### Configuration

#### Créer le fichier `.env` dans le dossier `backend/`
```env
# Backend Configuration
BACKEND_HOST=0.0.0.0
BACKEND_PORT=8001

# Security
SECRET_KEY=votre-clé-secrète-très-longue-et-aléatoire-à-changer-en-production
ALGORITHM=HS256
ACCESS_TOKEN_EXPIRE_MINUTES=30

# Database
DATABASE_URL=sqlite:///./smart_agriculture.db

# CORS
ALLOWED_ORIGINS=http://localhost:8501,http://localhost:3000

# Weather API (optionnel)
WEATHER_API_KEY=votre-clé-api-météo
```

### Démarrage

#### Option 1 : Backend + Streamlit (Recommandé pour démo)

**Terminal 1 - Backend :**
```bash
cd backend
uvicorn main:app --reload --port 8001
```

**Terminal 2 - Frontend Streamlit :**
```bash
streamlit run frontend/app.py
```

Accès :
- Backend API : http://localhost:8001
- Documentation API : http://localhost:8001/docs
- Frontend Streamlit : http://localhost:8501

#### Option 2 : Backend + React

**Terminal 1 - Backend :**
```bash
cd backend
uvicorn main:app --reload --port 8001
```

**Terminal 2 - Frontend React :**
```bash
cd client
npm start
```

Accès :
- Backend API : http://localhost:8001
- Frontend React : http://localhost:3000

## 👤 Comptes de Démonstration

Après le premier démarrage, la base de données est automatiquement initialisée avec :

### Compte Administrateur
- **Nom d'utilisateur** : `admin`
- **Mot de passe** : `admin123`
- **Email** : admin@smartagri.com
- **Rôle** : Administrateur

### Compte Démo
- **Nom d'utilisateur** : `demo`
- **Mot de passe** : `demo123`
- **Email** : demo@smartagri.com
- **Rôle** : Utilisateur

### Données de Démonstration Incluses
- 5 capteurs préconfigurés
- 3 cultures d'exemple
- Alertes de test
- Données historiques

## 📡 API Documentation

### Endpoints Principaux

#### Authentification
- `POST /api/auth/register` - Inscription
- `POST /api/auth/login` - Connexion (retourne JWT)

#### Utilisateurs
- `GET /api/users/me` - Profil utilisateur
- `PUT /api/users/me` - Mise à jour du profil
- `GET /api/users` - Liste des utilisateurs (admin)

#### Capteurs
- `GET /api/sensors` - Liste des capteurs
- `POST /api/sensors` - Créer un capteur
- `GET /api/sensors/{id}` - Détails d'un capteur
- `PUT /api/sensors/{id}` - Mettre à jour un capteur
- `DELETE /api/sensors/{id}` - Supprimer un capteur
- `POST /api/sensors/{id}/data` - Ajouter des données

#### Cultures
- `GET /api/crops` - Liste des cultures
- `POST /api/crops` - Créer une culture
- `GET /api/crops/{id}` - Détails d'une culture
- `PUT /api/crops/{id}` - Mettre à jour une culture
- `DELETE /api/crops/{id}` - Supprimer une culture

#### Irrigation
- `GET /api/irrigation/schedules` - Liste des planifications
- `POST /api/irrigation/schedules` - Créer une planification
- `PUT /api/irrigation/schedules/{id}` - Mettre à jour
- `DELETE /api/irrigation/schedules/{id}` - Supprimer
- `GET /api/irrigation/logs` - Historique d'irrigation

#### Alertes
- `GET /api/alerts` - Liste des alertes
- `POST /api/alerts` - Créer une alerte
- `PUT /api/alerts/{id}` - Mettre à jour (marquer comme lu)
- `DELETE /api/alerts/{id}` - Supprimer
- `POST /api/alerts/mark-all-read` - Tout marquer comme lu

#### Météo
- `GET /api/weather` - Données météo
- `POST /api/weather` - Ajouter des données météo

#### Analytics
- `GET /api/analytics/dashboard` - Statistiques du tableau de bord
- `GET /api/analytics/sensor-summary` - Résumé des capteurs
- `GET /api/analytics/irrigation-recommendations` - Recommandations

### Documentation Interactive
Accédez à la documentation Swagger UI : http://localhost:8001/docs

## 🗄️ Modèle de Données

### Entités Principales

#### User (Utilisateur)
- id, email, username, full_name
- hashed_password, role, is_active
- created_at, updated_at
- Relations : sensors, crops

#### Sensor (Capteur)
- id, name, type, location, status
- user_id (propriétaire)
- created_at, updated_at
- Relations : owner, data

#### SensorData (Données Capteur)
- id, sensor_id, value, unit
- timestamp
- Relation : sensor

#### Crop (Culture)
- id, name, variety
- planting_date, expected_harvest_date
- area, status, notes, user_id
- created_at, updated_at
- Relations : owner, irrigation_schedules

#### IrrigationSchedule (Planification Irrigation)
- id, crop_id, name, schedule_type
- duration_minutes, water_amount
- is_active, start_time, days
- created_at, updated_at
- Relations : crop, logs

#### Alert (Alerte)
- id, title, message, type, severity
- is_read, source, extra_data
- created_at, resolved_at

#### Weather (Météo)
- id, location, temperature, humidity
- precipitation, wind_speed, conditions
- forecast_date, timestamp

## 🔧 Dépannage

### Erreur bcrypt
Si vous rencontrez des erreurs avec bcrypt :
```bash
pip uninstall bcrypt passlib -y
pip install bcrypt==3.2.2 passlib==1.7.4
```

### Port déjà utilisé
Changez le port dans la commande :
```bash
uvicorn main:app --reload --port 8002
```

### Base de données corrompue
Supprimez et recréez la base :
```bash
Remove-Item backend\smart_agriculture.db -Force
# Redémarrez uvicorn pour la recréer
```

### Problème d'authentification
Réinitialisez la base de données et utilisez les comptes de démonstration.

## 📈 Évolutions Futures

### Fonctionnalités Planifiées
- [ ] Support multi-langues complet
- [ ] Application mobile (React Native)
- [ ] Intégration IoT en temps réel (MQTT)
- [ ] Machine Learning pour prédictions avancées
- [ ] Cartographie GPS des champs
- [ ] Gestion de drones agricoles
- [ ] Intégration avec services cloud (AWS IoT, Azure IoT)
- [ ] Rapports PDF automatiques
- [ ] Notifications push mobiles
- [ ] Support multi-fermes

### Améliorations Techniques
- [ ] Migration vers PostgreSQL/MySQL
- [ ] Conteneurisation Docker
- [ ] CI/CD Pipeline
- [ ] Tests automatisés complets
- [ ] Cache Redis pour performances
- [ ] WebSocket pour mises à jour en temps réel
- [ ] Rate limiting et throttling
- [ ] Logging structuré (ELK Stack)
- [ ] Monitoring (Prometheus + Grafana)

## 👨‍💻 Contribution

Les contributions sont les bienvenues ! Pour contribuer :

1. Forkez le projet
2. Créez une branche (`git checkout -b feature/AmazingFeature`)
3. Committez vos changements (`git commit -m 'Add AmazingFeature'`)
4. Pushez vers la branche (`git push origin feature/AmazingFeature`)
5. Ouvrez une Pull Request

## 📝 Licence

Ce projet est sous licence MIT. Voir le fichier `LICENSE` pour plus de détails.

## 📧 Contact

Pour toute question ou suggestion :
- Email : contact@smartagri.com
- GitHub Issues : [Ouvrir un ticket]

## 🙏 Remerciements

- FastAPI pour le framework backend
- Streamlit pour l'interface utilisateur rapide
- La communauté open-source Python

---

**Version** : 1.0.0  
**Date de dernière mise à jour** : 31 décembre 2025  
**Statut** : En développement actif
