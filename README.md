# Heart Health Prediction - Machine Learning Project

This repository contains a Machine Learning project for heart health analysis and prediction, integrated with a Django web application. It includes supporting datasets and trained model files.

## Machine Learning Overview

- Problem type: Binary classification (heart disease risk prediction)
- Data files: `heart.csv`, `heart_clean.csv`
- ML artifacts: `rfc.pkl`, `DecisionTreeClassifier.pkl`, `encoders/`, `models/`
- Utility script: `rf_algo.py`

## Tech Stack

- Python 3.10+ (recommended)
- Django 4.1.x
- SQLite (default)
- Optional: MySQL (`USE_MYSQL=true`)

## Project Structure

- `manage.py` - Django management entry point
- `projectheart/` - Django project settings and URLs
- `appadmin/`, `appmain/`, `appuser/` - Django apps
- `assets/` - templates and static files
- `media/` - uploaded files
- `db.sqlite3` - default local database

## How To Run

### 1. Clone and open project

```powershell
git clone <your-repo-url>
cd Heart-health
```

### 2. Create and activate virtual environment

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
```

If PowerShell blocks activation, run:

```powershell
Set-ExecutionPolicy -Scope Process -ExecutionPolicy Bypass
```

Then activate again:

```powershell
.\.venv\Scripts\Activate.ps1
```

### 3. Install dependencies

```powershell
pip install --upgrade pip
pip install -r requirements.txt
```

### 4. Apply migrations

```powershell
python manage.py migrate
```

### 5. (Optional) Create admin user

```powershell
python manage.py createsuperuser
```

### 6. Run development server

```powershell
python manage.py runserver
```

Open:

- App: `http://127.0.0.1:8000/`
- Admin: `http://127.0.0.1:8000/admin/`

## Database Configuration

By default, this project uses SQLite via `db.sqlite3`.

To use MySQL instead, set environment variable `USE_MYSQL=true` before running Django commands.

Example (PowerShell):

```powershell
$env:USE_MYSQL = "true"
python manage.py migrate
python manage.py runserver
```

The MySQL credentials are currently read from `projectheart/settings.py` and expect:

- Database: `healthy_heart`
- User: `root`
- Password: `root`
- Host: `localhost`
- Port: `3306`

## Useful Commands

```powershell
python manage.py makemigrations
python manage.py migrate
python manage.py runserver
```

## Notes

- Ensure the virtual environment is active before running commands.
- Keep `DEBUG=True` only for local development.