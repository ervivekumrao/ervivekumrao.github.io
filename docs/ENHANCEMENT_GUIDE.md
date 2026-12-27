# Enhancement guide (handoff for the next agent)

Use Claude Sonnet 5.6 or a higher model. For app page content, follow `GEMINI_CONTENT_GUIDE.md` instead.

## Current state
- Site: https://ervivekumrao.github.io/ is the portfolio; each project is a child path (`/childsafe/`). Keep every URL and alias stable.
- Source of truth: `catalog/` (content), `tools/build_site.py` + `tools/builder/` (rendering), `static/style.css` (styles). Python is the only builder.
- `.github/workflows/android-release.yml` is called by app repos. Do not rename it or change its inputs or secrets.
- Emails: `vivekumraomain@gmail.com` for the portfolio and recruiters; `manuscriptcode@gmail.com` for app support.
- Theme follows the device until the visitor uses the toggle.
- App `theme` blocks marked `icon-provisional` are placeholders until read from app code.

## Verify every change
```
pip install -r requirements.txt
python tools/validate_catalog.py
python -m pytest tests
python tools/build_site.py --out dist --fixture tools/fixtures/manifests.sample.json
python tools/check_links.py dist
```
Then view home, one app page and one privacy page in light and dark, at 390px and 1280px wide.

## Rules
One task per pull request. Ask the owner before changing claims, legal text, profile facts or URLs. Do not add analytics, cookies or trackers without approval (privacy policies would be affected).

## Backlog, highest value first
| # | Task | Done when |
|---|---|---|
| 1 | App content and real themes (Gemini guide; needs local code paths) | No `icon-provisional` left; owner approved each page |
| 2 | Verify claims such as "100% unbreakable security", end-to-end encryption and "stealth mode" against code and Play policy | Each claim is evidenced, reworded or removed, with owner approval |
| 3 | Confirm every `play_store_url` opens the right listing and titles match it (start with Child Safe and `com.my.admin.app`) | Owner confirmed list |
| 4 | Compress large images (`feature_graphic.png`, JitForge renders, up to 1.5 MB) and set width/height | Each under 300 KB, no layout shift, references updated |
| 5 | Remove the duplicate JitForge render if banner and hero are identical | Validator and link check pass |
| 6 | Add `applicationCategory` and price to app structured data, from owner-confirmed facts | Passes a structured data validator |
| 7 | Move `jobTitle` and other profile facts in the builder into `catalog/` | No personal facts hardcoded in Python |
| 8 | Make a 1200x630 social card for the home page and each app | `og:image` points to it |
| 9 | Give the screenshot viewer a focus trap; add image `width`, `height` and `loading="lazy"` | Keyboard stays in the open viewer; no layout shift |
| 10 | Move inline styles from the renderers into `style.css` and merge the override layer | Screenshots unchanged |
| 11 | In `android-release.yml`, pass inputs to shell steps through `env` | A test release succeeds |
| 12 | Add a README (local preview, adding a project, release flow) | A new contributor can build from it |

## Feature ideas (ask first)
Per-app changelog from release data, a FAQ per app, and a support page that uses the app support email.
