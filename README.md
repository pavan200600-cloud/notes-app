<<<<<<< HEAD
#  Workora DevOps Internship - Flask Notes Application
A small Python web app for Workora DevOps Tasks 1 to 6. It keeps short notes and counts visits.
It is made up for practice.

## Run it on your computer

You need Python 3.10 or newer.

```
python -m venv .venv
.venv\Scripts\activate            (Windows)
source .venv/bin/activate         (Mac or Linux)
pip install -r requirements.txt -r requirements-dev.txt
python app.py
```

Then open http://localhost:8000

## Check it

```
pytest
flake8
```

Both should pass before you change anything.

## Routes

| Route | What it does |
|---|---|
| `GET /` | Home page |
| `GET /health` | Returns `{"status": "ok"}` and whether Redis is connected |
| `GET /version` | Returns the release number from `APP_VERSION` |
| `GET /visits` | Adds one to the visit counter and shows it |
| `GET /api/notes` | Lists all notes |
| `POST /api/notes` | Adds a note: `{"text": "Buy milk"}` (1 to 200 characters) |
| `GET /api/notes/<id>` | Shows one note |
| `DELETE /api/notes/<id>` | Deletes a note |

Try it from a second terminal:

```
curl -X POST -H "Content-Type: application/json" -d "{\"text\": \"Buy milk\"}" http://localhost:8000/api/notes
curl http://localhost:8000/api/notes
```

Notes are kept in memory, so they disappear when the app restarts. That is on purpose: the
visit counter is the part you make permanent with Redis in Task 3.

## Settings

The app reads its settings from environment variables:

| Variable | Default | Used for |
|---|---|---|
| `PORT` | `8000` | The port the app listens on |
| `APP_VERSION` | `dev` | The release number shown on `/version` (Task 4) |
| `REDIS_URL` | not set | For example `redis://redis:6379/0`. Without it, visits are counted in memory (Task 3) |

## What is not here yet

- No `Dockerfile`, `.dockerignore` or `compose.yaml` (Task 3)
- No GitHub Actions workflows (Tasks 2 and 4)
- No Kubernetes or Terraform files (Tasks 5 and 6)

You write these yourself. Never commit passwords, tokens or a real `.env` file.
## Team workflow

This project demonstrates a professional Git and GitHub collaboration workflow as part of the Workora DevOps internship.

### Practices implemented

- Protected the main branch using GitHub rulesets.
- Developed features using separate Git branches.
- Added an About page with an automated test.
- Used pull requests to merge changes into main.
- Created and manually resolved an intentional merge conflict.
- Used clear and descriptive commit messages.
- Deleted merged feature branches.
- Added contribution guidelines in CONTRIBUTING.md.

### Merge conflict resolution

Two documentation branches modified the same title in README.md. The conflict was resolved manually using Git and VS Code by combining the useful information from both changes.

### Testing

The project contains 12 automated tests using pytest. Flake8 is used to check Python code quality.

### Version

The completed Git workflow milestone is tagged as `v1.0.0`.