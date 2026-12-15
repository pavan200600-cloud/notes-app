# Contributing to the notes app

Thank you for helping. This file explains how to propose a change, so that every change is easy to review and safe to merge.

## What you need first

Before contributing, make sure you have the following installed:

- Python 3.10 or newer
- Git
- Visual Studio Code or another code editor
- A GitHub account

Clone the repository and open the project:

```bash
git clone https://github.com/pavan200600-cloud/notes-app.git
cd notes-app
```

## Run the app and the checks

Create a Python virtual environment:

```powershell
python -m venv .venv
```

Activate the virtual environment on Windows:

```powershell
.\.venv\Scripts\Activate.ps1
```

Install the required dependencies:

```bash
pip install -r requirements.txt -r requirements-dev.txt
```

Run the application:

```bash
python app.py
```

Open http://localhost:8000 in your browser.

Run the automated tests and code quality checks:

```bash
python -m pytest
flake8
```

Both checks must pass before opening a pull request.

## Propose a change

1. Start from an up-to-date main branch.

   ```bash
   git switch main
   git pull origin main
   ```

2. Create a separate branch with a descriptive name.

   ```bash
   git switch -c feature/short-name
   ```

   Use branch names such as `feature/about-page`, `fix/validation-error` or `docs/update-readme`.

3. Write clear and descriptive commit messages.

   Examples:

   - `feat: add about page`
   - `fix: resolve merge conflict`
   - `docs: update README`
   - `test: add automated test`
   - `chore: update project configuration`

4. Push your branch to GitHub and open a pull request targeting main.

   ```bash
   git push -u origin feature/short-name
   ```

   Use the provided pull request template. Describe what changed, why the change is needed, how it was tested and any important information for the reviewer.

## How a change gets merged

The main branch is protected, and changes must be submitted through pull requests.

The repository maintainer or assigned reviewer checks the proposed changes. All tests and Flake8 checks must pass before merging.

If a merge conflict occurs, the contributor must resolve it and explain what was changed, what was kept and why in the pull request.

Once the changes have been reviewed and all requirements are satisfied, the repository maintainer merges the pull request and deletes the merged branch.

Never push changes directly to the protected main branch.

Do not commit passwords, API tokens, virtual environments or real `.env` files.

## Reporting a problem

If you discover a bug, open an issue in the GitHub repository.

Include the following information:

- A clear and descriptive issue title.
- A description of the problem.
- Steps to reproduce the issue.
- Expected behaviour.
- Actual behaviour.
- Error messages or screenshots, if available.
- Python version and operating system.

Providing these details helps contributors understand and resolve the problem efficiently.