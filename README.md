# Learning Lab

One interactive page per concept. Each page is a Python (marimo) notebook in `apps/`,
and each one is exported into a web app that runs Python inside the browser,
so GitHub Pages can host it for free with no server.

## Daily workflow
```bash
pip install -r requirements.txt
marimo edit apps/fermat.py          # edit a page live in the browser
python build.py                     # build the whole site into _site/
python -m http.server -d _site 8000 # preview at http://localhost:8000
```

## Add a new subject
1. `marimo new` (or copy `apps/fermat.py`) and save it as `apps/<topic>.py`
2. Add an entry to `topics.json`
3. `git push`: the GitHub Action rebuilds and redeploys the site

## First-time GitHub setup
1. Create a repo and push this folder to the `main` branch
2. Repo → Settings → Pages → Source: **GitHub Actions**
3. The site appears at `https://<username>.github.io/<repo>/`
