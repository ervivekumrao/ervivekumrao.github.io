# Vivek Umrao — Portfolio & Android App Catalog

Official source repository for [ervivekumrao.github.io](https://ervivekumrao.github.io/), housing a recruiter-facing professional portfolio alongside structured, product and app pages with DPM provisioning and APK distribution metadata.

---

## Architecture & Layout

- **`catalog/`**: Source of truth content containing structured JSON definitions (`site.json`, `profile.json`, `experience.json`, and project folders under `catalog/projects/`).
- **`tools/`**: Python-based static site builder (`tools/build_site.py`) and shared builder modules.
- **`tools/builder/`**: Modular HTML renderers, GitHub API integration layers.
- **`static/`**: Unified CSS design system (`static/style.css`) with device-based light/dark mode and self-hosted fonts.
- **`.github/workflows/`**: Automated CI (`ci.yml`), site deployment (`site.yml`), and reusable Android APK release pipelines (`android-release.yml`).

---

## Local Setup & Development

Prerequisites: Python 3.12+ and `uv` (recommended).

1. Clone the repository:
   ```bash
   git clone https://github.com/ervivekumrao/ervivekumrao.github.io.git
   cd ervivekumrao.github.io
   ```

2. Install dependencies:
   ```bash
   pip install -r requirements.txt
   # or with uv:
   uv pip install -r requirements.txt
   ```

---

## Validation & Testing Commands

Run the test suite and build the site locally before pushing changes:

```bash
python tools/validate_catalog.py

# 1. Run pytest architecture & builder tests
python -m pytest tests

# 2. Build static site into dist/ using sample fixture data
python tools/build_site.py --out dist --fixture tools/fixtures/manifests.sample.json

# Check internal links
python tools/check_links.py dist

# 3. Serve locally for review
python -m http.server -d dist 8000
```

---

## Adding a New Project

1. Create a new directory under `catalog/projects/<slug>/`.
2. Add a `project.json` containing `id`, `name`, `tagline`, `description` (HTML), `tags`, `theme`, and `screenshots`.
3. Place screenshots and vector SVGs in `catalog/projects/<slug>/assets/`.
4. Run `python -m pytest tests` to verify catalog asset invariants and builder behavior.

---

## Release Flow & GitHub Actions

- **`ci.yml`**: Runs pytest and builds the site with sample fixture data on every push and pull request.
- **`site.yml`**: Automatically builds and deploys to GitHub Pages on pushes to `main`.
- **`android-release.yml`**: Secure reusable workflow invoked by app repositories to build, sign (zipalign / apksigner), generate manifest metadata, and publish signed APK releases to GitHub Releases.
