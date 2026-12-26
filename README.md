# Vivek Umrao — Portfolio & Android App Catalog

Official source repository for [ervivekumrao.github.io](https://ervivekumrao.github.io/), housing a recruiter-facing professional portfolio alongside structured, zero-third-party-request product and app pages with DPM provisioning and APK distribution metadata.

---

## Architecture & Layout

- **`catalog/`**: Source of truth content containing structured JSON definitions (`site.json`, `profile.json`, `experience.json`, and project folders under `catalog/projects/`).
- **`tools/`**: Python-based static site builder (`tools/build_site.py`), catalog validator (`tools/validate_catalog.py`), and link checker (`tools/check_links.py`).
- **`tools/builder/`**: Modular HTML renderers, GitHub API integration, and style injection layers.
- **`static/`**: Unified CSS design system (`static/style.css`) with support for adaptive light/dark mode and zero external font requests.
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

Run the complete validation and test suite locally before pushing changes:

```bash
# 1. Validate catalog JSON files & color contrast rules
python tools/validate_catalog.py

# 2. Run pytest architecture & builder tests
python -m pytest tests

# 3. Build static site into dist/ using sample fixture data
python tools/build_site.py --out dist --fixture tools/fixtures/manifests.sample.json

# 4. Check all internal and external links
python tools/check_links.py dist

# 5. Serve locally for review
python -m http.server -d dist 8000
```

---

## Adding a New Project

1. Create a new directory under `catalog/projects/<slug>/`.
2. Add a `project.json` containing `id`, `name`, `tagline`, `description` (HTML), `tags`, `theme`, and `screenshots`.
3. Place screenshots and vector SVGs in `catalog/projects/<slug>/assets/`.
4. Run `python tools/validate_catalog.py` to verify schema validity and color contrast compliance.

---

## Release Flow & GitHub Actions

- **`ci.yml`**: Automatically validates catalog, runs pytest, builds site, and checks links on every push and pull request.
- **`site.yml`**: Automatically builds and deploys to GitHub Pages on pushes to `main`.
- **`android-release.yml`**: Secure reusable workflow invoked by app repositories to build, sign (zipalign / apksigner), generate manifest metadata, and publish signed APK releases to GitHub Releases.
