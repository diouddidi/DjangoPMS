# 🚢 Port Management System — Django REST API

## Lancer le serveur

```bash
cd port_management
pip install django djangorestframework djangorestframework-simplejwt django-filter drf-spectacular
python manage.py migrate
python seed_data.py        # Données de test
python manage.py runserver
```

## 🔐 Authentification Postman
1. Importer `PORT_MANAGEMENT_POSTMAN.json` dans Postman
2. Lancer: **POST Login** → token sauvegardé automatiquement
3. Toutes les autres requêtes utilisent ce token

**Credentials:** `admin` / `admin123`

## 📡 Endpoints disponibles

| Module | Endpoint | Description |
|--------|----------|-------------|
| Auth | `POST /api/auth/login/` | Obtenir JWT token |
| Auth | `POST /api/auth/refresh/` | Rafraîchir token |
| Ports | `GET/POST /api/ports/` | Liste/Créer ports |
| Ports | `GET /api/ports/{id}/statistiques/` | Stats d'un port |
| Quais | `GET/POST /api/quais/` | Gestion des quais |
| Compagnies | `GET/POST /api/compagnies/` | Compagnies maritimes |
| Navires | `GET/POST /api/navires/` | Flotte de navires |
| Navires | `GET /api/navires/{id}/historique_escales/` | Historique |
| Conteneurs | `GET/POST /api/conteneurs/` | Gestion cargaison |
| Transporteurs | `GET/POST /api/transporteurs/` | Transport terrestre |
| Escales | `GET/POST /api/escales/` | Escales portuaires |
| Escales | `POST /api/escales/{id}/arrivee/` | Enregistrer arrivée |
| Escales | `POST /api/escales/{id}/depart/` | Enregistrer départ |
| Mouvements | `GET/POST /api/mouvements/` | Mouvements conteneurs |
| Alertes | `GET/POST /api/alertes/` | Gestion alertes |
| Alertes | `GET /api/alertes/critiques/` | Alertes critiques |
| Alertes | `POST /api/alertes/{id}/resoudre/` | Résoudre alerte |

## 🔍 Filtres disponibles
Tous les endpoints supportent: `?search=`, `?ordering=`, et les filtres spécifiques
- Navires: `?statut=EN_MER&type_navire=PORTE_CONTENEUR`
- Conteneurs: `?statut=EN_TRANSIT&matiere_dangereuse=true`
- Escales: `?statut=EN_COURS&port=1`

## 📖 Documentation API (Swagger)
`http://localhost:8000/api/docs/`
