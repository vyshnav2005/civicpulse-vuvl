# CivicPulse

CivicPulse is a Django web application for reporting and tracking civic issues in a community. Residents can submit an issue with a category, location, description, optional reporter details, and a photo. The dashboard summarizes issue activity and provides a searchable, filterable issue list.

## Features

- Dashboard with total, open, in-progress, resolved, and recent issue counts
- Issue reporting form with category, location, description, reporter details, and photo upload
- Issue search and filtering by status or category
- Issue detail pages with status updates
- Django admin interface for managing categories and issues
- Responsive civic issue tracking interface

## Tech stack

- Python
- Django
- SQLite
- HTML and CSS
- Django TestCase
- Playwright

## Getting started

### Prerequisites

- Python 3.12 or later
- Node.js and npm

### Backend setup

Create and activate a virtual environment:

```powershell
py -m venv .venv
.\\.venv\\Scripts\\Activate.ps1
```

Install the Python dependencies:

```powershell
py -m pip install --upgrade pip
py -m pip install "Django>=6.1,<6.2" Pillow
```

Apply the database migrations:

```powershell
py manage.py migrate
```

Optional: create an administrator account:

```powershell
py manage.py createsuperuser
```

Start the development server:

```powershell
py manage.py runserver
```

Open `http://127.0.0.1:8000/`.

## Application routes

| Route | Purpose |
| --- | --- |
| `/` | Community dashboard |
| `/issues/` | Browse, search, and filter issues |
| `/issues/new/` | Report a new civic issue |
| `/issues/<id>/` | View an issue and update its status |
| `/admin/` | Manage categories and issues |

## Running tests

Run the Django test suite:

```powershell
py manage.py test
```

Install the Playwright development dependencies and browser binaries:

```powershell
npm install
npx playwright install
```

Run the browser tests:

```powershell
npx playwright test
```

The Playwright configuration currently includes Chromium, Firefox, and WebKit projects. Update the example tests and `baseURL` before using them against a local CivicPulse server.

## Week 4 data findings

See the [CivicPulse findings report](report/findings.md) for the data analytics snapshot, six charts, methodology, key findings, and three recommendations.

## Project structure

```text
config/                 Django project settings and root URLs
pulse/                  Civic issue application
pulse/models.py         Category and Issue models
pulse/forms.py          Issue reporting form
pulse/views.py          Dashboard and issue views
pulse/templates/pulse/  Django templates
static/css/             Application styles
tests/                  Playwright browser tests
db.sqlite3              Local SQLite database
manage.py               Django management entry point
```

## Configuration notes

- The included settings use SQLite and are intended for local development.
- The Django secret key and `DEBUG` setting are development defaults and should be changed before production deployment.
- Uploaded issue photos are stored under `issue_photos/` by Django's `ImageField`.
