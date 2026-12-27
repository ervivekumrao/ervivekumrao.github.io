# Cleanup: files to delete (for Gemini or any agent)

Copying or merging an updated copy of the project does not delete files. Run these from the repository root.

```bash
git rm --ignore-unmatch \
  tools/build_site.js tests/test_builder.test.js tools/serve.js tools/serve_site.js tools/builder/styles.py \
  catalog/projects/jitforge/assets/jitforge-hero-render.jpg \
  catalog/projects/agenticinventory/assets/android-chrome-192x192.png \
  catalog/projects/agenticinventory/assets/android-chrome-512x512.png \
  catalog/projects/agenticinventory/assets/apple-touch-icon.png \
  catalog/projects/agenticinventory/assets/favicon-16x16.png \
  catalog/projects/agenticinventory/assets/favicon-32x32.png \
  catalog/projects/agenticinventory/assets/favicon.ico \
  catalog/projects/agenticinventory/assets/logo-dark.png \
  catalog/projects/agenticinventory/assets/logo-light.png \
  catalog/projects/agenticinventory/assets/logo-mono-black.svg \
  catalog/projects/agenticinventory/assets/logo-mono-white.svg \
  catalog/projects/agenticinventory/assets/logo-small-16.svg \
  catalog/projects/agenticinventory/assets/logo-stacked-dark.svg \
  catalog/projects/agenticinventory/assets/logo-stacked-light.svg \
  catalog/projects/agenticinventory/assets/logo-symbol-512.png \
  catalog/projects/agenticinventory/assets/og-image-dark.png \
  catalog/projects/agenticinventory/assets/og-image-light.png \
  catalog/projects/agenticinventory/assets/site.webmanifest
```

The Agentic Inventory files above are a brand kit the site never loads. Before deleting, ask the owner whether another repository or listing links to them.

Also required: merge the edited versions of `tools/build_site.py`, `tools/builder/renderers.py`, `tools/builder/utils.py`, `tests/test_builder.py`, `requirements.txt` and `catalog/projects/jitforge/project.json`. Deleting without these breaks the build.

Verify:
```bash
python tools/validate_catalog.py
python -m pytest tests
python tools/build_site.py --out dist --fixture tools/fixtures/manifests.sample.json
python tools/check_links.py dist
```
Restore a file with `git checkout <commit> -- <path>`. Untracked local folders (`node_modules/`, `dist/`, `.pytest_cache/`) can be removed by hand.
