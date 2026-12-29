# Instructions for Gemini
To update any app, library or tool page, read and follow `docs/GEMINI_CONTENT_GUIDE.md`.
Never invent features. Ask before writing when something is unclear.

To remove unused files, follow `docs/CLEANUP.md`.
To test what needs a live environment, follow `docs/LIVE_TEST_PLAN.md`.

# Rules for AI Agents

## Content & Assets
- Work on one project at a time using `app-paths.local.json`; read source repos only and never modify them.
- Keep `id`, `package`, `play_store_url`, `aliases`, builders, CSS, tests, and workflows unchanged unless explicitly asked.
- Never publish secrets, internal endpoints, package internals, class names, or anti-tamper details on public pages.
- App support email (privacy policies, app pages): `manuscriptcode@gmail.com`. Recruiter portfolio email: `vivekumraomain@gmail.com`.
- When replacing an asset (for example `feature_graphic.jpg` with `feature_graphic.png`), verify references across `catalog/`, `tools/`, `tests/`, and `static/` before removing the old file.

## Git
- Do not commit or push unless explicitly asked by the user.
- Never add commit message prefixes (for example, no `feat:`, `fix:`, `chore:`, `refactor:`, `docs:`, `test:`, etc.). Write plain, descriptive commit messages.

## Testing & Verification
- Run all test cases first, then start the live local preview server with the latest built `dist/`.
- On Windows PowerShell, use `.venv\Scripts\python.exe` if `python` is not configured:
  1. `.\.venv\Scripts\python.exe tools/validate_catalog.py`
  2. `.\.venv\Scripts\python.exe -m pytest tests` (or `.\.venv\Scripts\python.exe -m unittest discover -s tests` if `pytest` is not installed in `.venv`)
  3. `.\.venv\Scripts\python.exe tools/build_site.py --out dist --fixture tools/fixtures/manifests.sample.json`
  4. `.\.venv\Scripts\python.exe tools/check_links.py dist`
  5. `.\.venv\Scripts\python.exe -m http.server -d dist 8000`
- Record Phase 1/2 evidence in `.gemini/evidence/<id>.md` and live test status in `.gemini/live-test-report.md` (git-ignored).
