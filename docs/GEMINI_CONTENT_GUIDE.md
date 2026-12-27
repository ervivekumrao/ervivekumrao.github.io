# Guide: updating product pages from source code

## Setup
The owner copies `app-paths.example.json` to `app-paths.local.json`. Keys are folder names in `catalog/projects/`; values are local source folders (an app may have several: parent, child, server).

## Rules
- Work on **one project at a time**. Read the source folders; never modify them.
- Code is the source of truth. Old page text, READMEs and comments are hints only.
- This site is public and app code is private. Never publish secrets, endpoints, package internals, class names or anti-tamper details.
- Do not edit builders, CSS, tests, workflows, `id`, `package`, `play_store_url` or `aliases`.

## Phase 1: investigate
Record findings in `.gemini/evidence/<id>.md` (git-ignored) as: claim | file:line | confirmed / unsure.
1. Build files: applicationId, versionName, minSdk, targetSdk, flavors, dependencies. Note which flavor ships to Play.
2. Manifest: permissions, services, receivers, device admin, accessibility, foreground service types.
3. UI: navigation graph, every screen, menus, settings, `strings.xml`, onboarding.
4. Trace each feature from a reachable screen to working logic. Stubs, TODOs, debug-only, disabled flags and unreachable code are **not** features.
5. Gating: free, ads, in-app purchase, subscription, account, device owner, Android version, OEM restrictions.
6. Limitations: what needs setup, permission, network or a second device; what fails on newer Android versions.
7. Look: `colors.xml` (and `values-night`), `themes.xml`, Compose `Color.kt`/`Theme.kt`/`Shape.kt`, fonts, launcher icon.

## Phase 2: ask, then stop
Send the owner a numbered list of: unsure claims, conflicts between code, current page, privacy policy and Play listing, and features that look unfinished. Include the version you found. **Wait for answers before editing.**

## Phase 3: write `catalog/projects/<id>/project.json`
- `tagline`: one sentence, under 160 characters. `tags`: at most 8.
- `description` (HTML, keep the existing structure and classes): intro paragraph; "Core Features" grid of `card` blocks; "Getting Started" steps; "Requirements" (Android version, permissions and why); "Limitations".
- Plain, specific wording. No "100%", "unbreakable", "best" or claims without evidence.
- `theme`: replace the provisional one. Set `"source": "app-code"`, `brand` = app primary colour, `accent_light` / `accent_dark` = the app's light and dark primary (adjust lightness only as far as the validator requires), `radius` = the app's card corner radius as an integer. If the app uses dynamic colour, use its fallback scheme. Report the app font if it differs; do not add fonts yourself.
- Screenshots: use real captures from the app (ask the owner, or capture from an emulator with demo data only, never real names, numbers or locations). Add files to `assets/` and list them in `screenshots`. Keep the icon identical to the app's.

## Contacts
App support is `manuscriptcode@gmail.com` (privacy policies, app pages). `vivekumraomain@gmail.com` is for the recruiter-facing portfolio only.

## Privacy policy and license
Do not edit `privacy.md` or `license.md` on your own. Report mismatches (collected data, permissions, third-party SDKs, encryption claims, contact address) and propose a diff for approval.

## Phase 4: verify
```
pip install -r requirements.txt
python tools/validate_catalog.py
python -m pytest tests
python tools/build_site.py --out dist --fixture tools/fixtures/manifests.sample.json
python tools/check_links.py dist
python -m http.server -d dist 8000
```
Check the page in light and dark, desktop and phone width. The sample fixture shows fake release data; do not copy it into content. Finish with a short summary of changes and open items.

## Libraries and tools
Same phases. Replace manifest and UI checks with public API, build targets, CLI commands, README examples that actually run, and supported versions.

## Starter prompt
> Follow docs/GEMINI_CONTENT_GUIDE.md for the project `childsafe` using app-paths.local.json. Do Phase 1 and 2 only, then wait for my answers.
