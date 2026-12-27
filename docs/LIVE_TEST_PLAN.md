# Live test plan (for Gemini)

These items could not be tested while building: there was no GitHub run, deployed site, real device or app source. Local tests passing does not prove any of them.

## Rules
- Ask the owner before pushing to `main` (it deploys the live site), publishing a release, changing repository settings or touching a physical device.
- One fix per pull request. Add a test for each bug where possible.
- Record each item as PASS, FAIL or BLOCKED with evidence (run link, screenshot, tool score) in `.gemini/live-test-report.md`. Never mark PASS without running it.

## Phase 1: before merging (work on a branch)
| # | Test | Pass when |
|---|---|---|
| 1 | Run the commands in `GEMINI_CONTENT_GUIDE.md`, Phase 4, on the owner's machine | All succeed |
| 2 | Open a pull request | `ci.yml` is green |
| 3 | Build without `--fixture` with a `GITHUB_TOKEN` set | Real releases load; no crash for apps with none |
| 4 | Preview on current Chrome, Firefox, Edge, Safari and a real Android phone | No sideways scroll or broken layout in light and dark |
| 5 | Touch and interaction: gallery arrows and swipe, lightbox, project search and filters, theme toggle, "more highlights" | All work by touch and by keyboard |
| 6 | Screen reader (TalkBack or NVDA) on home and one app page | Headings in order; every control has a spoken name |
| 7 | Disable JavaScript; then enable "reduce motion" | All content visible; nothing animates under reduce motion |
| 8 | Print preview of home and one privacy page | No blank or faded blocks. Collapsed highlights are expected to need opening first |

## Phase 2: after the owner approves the merge
| # | Test | Pass when |
|---|---|---|
| 9 | `site.yml` run | Build and deploy are green |
| 10 | Every URL in `/sitemap.xml`, plus old alias URLs, `/robots.txt` and a made-up path | Pages load, aliases redirect, made-up path shows the custom 404 |
| 11 | Browser network tab on home and app pages | No third-party requests; no 404s |
| 12 | Lighthouse, mobile, on home, one app page and one library page | Accessibility, SEO and Best Practices at least 95; Performance at least 90 |
| 13 | Share links in LinkedIn Post Inspector and a chat app | Correct title, text and image (home has no image yet: create one) |
| 14 | Schema.org validator on home, app and library pages | No errors |
| 15 | Every Play Store and GitHub link | Opens the right listing or repository |
| 16 | Portfolio "Email" and app "App Support" links | Correct address for each |
| 17 | Dependabot tab in repository insights | Both ecosystems checked without errors |

## Phase 3: release and device flow (owner approval required)
| # | Test | Pass when |
|---|---|---|
| 18 | Run `android-release.yml` from one app repository with a test version | Signed APK and manifest published; site rebuild shows it |
| 19 | Compare the APK's SHA-256 and signing certificate with the page | Exact match |
| 20 | Scan the provisioning QR on a spare, factory-reset device or suitable emulator. Never use a personal device | App is set as Device Owner |

## Phase 4: content and improvement
1. Follow `GEMINI_CONTENT_GUIDE.md` for each app: verify features, limits, colours and claims against code, using demo data for screenshots.
2. Fix failures from the phases above, highest user impact first.
3. Then take tasks from `ENHANCEMENT_GUIDE.md`.

## Report back
Summarise passes, failures with fixes proposed, blocked items with what you need, and questions.

## Starter prompt
> Follow docs/LIVE_TEST_PLAN.md. Do Phase 1 only, report results, and wait for my approval before anything that affects the live site.
