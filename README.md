# API Python simple

Petite API REST développée avec Python et FastAPI. Elle expose une route
d'accueil et une route de vérification de santé, avec des tests unitaires
automatisés.

## Prérequis

- Python 3.9 ou une version plus récente
- `pip`

## Installation

Depuis la racine du projet, créez et activez un environnement virtuel, puis
installez les dépendances :

```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
```

Sous Windows (PowerShell), activez l'environnement avec :

```powershell
.venv\Scripts\Activate.ps1
```

## Démarrer l'API

```bash
uvicorn app:app --reload
```

L'API est disponible à <http://127.0.0.1:8000>. La documentation interactive
OpenAPI/Swagger se trouve à <http://127.0.0.1:8000/docs> et la documentation
ReDoc à <http://127.0.0.1:8000/redoc>.

## Routes

| Méthode | Route | Réponse |
|---|---|---|
| `GET` | `/` | `{"message": "Bienvenue sur l'API Python"}` |
| `GET` | `/health` | `{"status": "ok"}` |

## Tests unitaires

Avec l'environnement virtuel activé, lancez les tests depuis la racine du
projet :

```bash
python -m pytest
```

Les tests vérifient le code HTTP et le contenu JSON des deux routes.
