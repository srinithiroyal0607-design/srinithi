# Django Personal Portfolio

A responsive, admin-managed personal portfolio built with Django 5.2, SQLite, Bootstrap 5 and custom CSS.

## 1. Requirements
- Python 3.10 or newer
- pip
- A browser

## 2. Run locally (Windows)
```powershell
cd django_portfolio
py -m venv .venv
.venv\Scripts\activate
python -m pip install --upgrade pip
pip install -r requirements.txt
copy .env.example .env
python manage.py migrate
python manage.py createsuperuser
python manage.py runserver
```
Open http://127.0.0.1:8000/ and admin at http://127.0.0.1:8000/admin/.

## 3. Run locally (macOS/Linux)
```bash
cd django_portfolio
python3 -m venv .venv
source .venv/bin/activate
python -m pip install --upgrade pip
pip install -r requirements.txt
cp .env.example .env
python manage.py migrate
python manage.py createsuperuser
python manage.py runserver
```

## 4. Add your information
Sign in to `/admin/`. Add a Site Profile first, then create Skills, Education, Experience, Projects, Certificates and Social Links. Mark content as **Visible** to publish it. Upload your portrait and project/certificate images directly in the admin. Add your resume PDF to the Site Profile.

All content is stored in SQLite. Uploaded files are stored under `media/`.

## 5. Production checklist
- Set `DJANGO_SECRET_KEY` to a unique secret.
- Set `DJANGO_DEBUG=False`.
- Set `DJANGO_ALLOWED_HOSTS` to your real host name(s), comma-separated.
- Run `python manage.py check --deploy`.
- Run `python manage.py collectstatic --noinput`.
- Back up `db.sqlite3` and `media/` regularly.
- Do not use Django's development server as a production server.

## 6. Free hosting: PythonAnywhere (SQLite)
PythonAnywhere supports Django and SQLite. Free-plan features, storage, outbound access and web-app limits can change; check its current plan page before deploying. SQLite and uploaded media live on the host's filesystem, so keep backups and avoid simultaneous heavy writes.

1. Create a PythonAnywhere account and upload this project (GitHub is easiest: push the extracted project to a private/public repository, then clone it in a Bash console).
2. In Bash:
```bash
cd ~
git clone https://github.com/YOUR_USERNAME/YOUR_REPOSITORY.git portfolio
cd ~/portfolio
python3 -m venv ~/.virtualenvs/portfolio
source ~/.virtualenvs/portfolio/bin/activate
pip install -r requirements.txt
```
3. In the **Web** tab, create a manual-config web app using a Python version supported by your account. Set the virtualenv path to `/home/YOUR_USERNAME/.virtualenvs/portfolio`.
4. Edit the WSGI configuration file shown in the Web tab. Add your project directory and settings module:
```python
import os, sys
path = '/home/YOUR_USERNAME/portfolio'
if path not in sys.path:
    sys.path.insert(0, path)
os.environ['DJANGO_SETTINGS_MODULE'] = 'portfolio_project.settings'
from django.core.wsgi import get_wsgi_application
application = get_wsgi_application()
```
5. In the Bash console, set production environment variables before migrations (replace values):
```bash
export DJANGO_SECRET_KEY='PASTE-A-LONG-RANDOM-SECRET'
export DJANGO_DEBUG='False'
export DJANGO_ALLOWED_HOSTS='YOUR_USERNAME.pythonanywhere.com'
cd ~/portfolio
source ~/.virtualenvs/portfolio/bin/activate
python manage.py migrate
python manage.py createsuperuser
python manage.py collectstatic --noinput
```
For persistent settings, put the same `os.environ[...] = ...` values in the WSGI file before `get_wsgi_application()`, or use the environment-variable facility if available on your plan.
6. In the Web tab, add static mapping `/static/` to `/home/YOUR_USERNAME/portfolio/staticfiles` and media mapping `/media/` to `/home/YOUR_USERNAME/portfolio/media`.
7. Click **Reload**, then visit `https://YOUR_USERNAME.pythonanywhere.com/` and `/admin/`.
8. Upload images/resume in admin. Back up `db.sqlite3` and `media/` periodically.

If the free tier does not meet your needs, use another Django-capable host with persistent filesystem storage. Many free application tiers use ephemeral filesystems or sleep when idle; those are poor fits for SQLite + uploaded media unless persistent storage is explicitly provided.

## 7. Important notes
- Bootstrap is loaded from its official CDN; internet access is needed for Bootstrap assets.
- This project is a starting portfolio. Replace all sample text and contact details in the admin before publishing.
- Never commit `.env`, `db.sqlite3`, private uploads, or production secrets to a public repository.
