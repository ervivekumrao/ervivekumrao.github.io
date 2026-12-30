#!/usr/bin/env python3
"""Zero-cost static site generator for the app hub.

Inputs : catalog/site.json, catalog/projects/<id>/{project.json,privacy.md,assets/*}, static/*
         + release manifests (manifest.json assets) from this repo's GitHub Releases.
Outputs: <out>/index.html, apps/<id>/, libs/<id>/, api/catalog.json, style.css

Usage  : python tools/build_site.py --out dist                 (CI: reads Releases via API)
         python tools/build_site.py --out dist --fixture tools/fixtures/manifests.sample.json   (offline)
"""
from __future__ import annotations
import argparse
import json
import os
import shutil
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

CATALOG = ROOT / "catalog"

from tools.builder.utils import esc, get_project_titles, get_project_category_badge
from tools.builder.github_api import fetch_manifests
from tools.builder.renderers import Site, _asset_url, render_project, render_profile_sections


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--out", default="dist")
    ap.add_argument("--fixture", help="JSON list of manifests (offline testing)")
    a = ap.parse_args()

    cfg = json.loads((CATALOG / "site.json").read_text(encoding="utf-8"))
    out = ROOT / a.out
    shutil.rmtree(out, ignore_errors=True)
    out.mkdir(parents=True)
    site = Site(out, cfg)
    if (ROOT / "static").is_dir():
        shutil.copytree(ROOT / "static", out, dirs_exist_ok=True)

    if a.fixture:
        manifests = json.loads(Path(a.fixture).read_text(encoding="utf-8"))
    else:
        manifests = fetch_manifests(os.environ.get("HUB_REPO", "ervivekumrao/ervivekumrao.github.io"), os.environ.get("GITHUB_TOKEN"))
    by_app: dict[str, list[dict]] = {}
    for m in manifests:
        by_app.setdefault(m["app_id"], []).append(m)
    for v in by_app.values():
        v.sort(key=lambda m: m["version_code"], reverse=True)

    projects = []
    for pj in sorted((CATALOG / "projects").glob("*/project.json")):
        p = json.loads(pj.read_text(encoding="utf-8"))
        if p.get("published", True):
            projects.append((p, pj.parent))
    projects.sort(key=lambda t: (t[0].get("order", 100), t[0]["name"].lower()))

    sections = {"app": [], "library": [], "other": []}
    for p, root in projects:
        versions = by_app.get(p["id"], [])
        if not versions and isinstance(p.get("release"), dict):
            versions = [p["release"]]
        render_project(site, p, versions, root)
        pid = p["id"]
        ptype = p.get("type", "app")
        badge = f"v{esc(versions[0]['version_name'])}" if versions else ""

        main_title, sub_title = get_project_titles(p)
        cat_badge = get_project_category_badge(p)

        do = p.get("device_owner", {})
        is_dpm = do.get("enabled", False)
        dpm_badge_html = "<span class='app-badge-dpm'>🛡️ Device Owner (DPM)</span>" if is_dpm else ""

        icon_dark = p.get("icon_dark") or ("icon_dark.svg" if (root / "assets" / "icon_dark.svg").exists() else None)
        icon_light = p.get("icon_light") or ("icon_light.svg" if (root / "assets" / "icon_light.svg").exists() else None)

        icon_card = ""
        if icon_dark and icon_light and icon_dark != icon_light:
            dark_url = _asset_url(site, pid, icon_dark, root / "assets")
            light_url = _asset_url(site, pid, icon_light, root / "assets")
            icon_card = f"""
<img src='{dark_url}' class='theme-dark-only' alt='{esc(main_title)} icon'>
<img src='{light_url}' class='theme-light-only' alt='{esc(main_title)} icon'>
"""
        elif (root / "assets" / "icon.svg").exists():
            icon_url = site.url(f"{pid}/assets/icon.svg")
            icon_card = f"<img src='{icon_url}' alt='{esc(main_title)} icon'>"
        elif (root / "assets" / "icon.png").exists():
            icon_url = site.url(f"{pid}/assets/icon_tab.svg")
            icon_card = f"<img src='{icon_url}' alt='{esc(main_title)} icon'>"

        proj_url = site.url(f"{pid}/")

        raw_tags = p.get("tags", [])
        ignored_tags = {"android app", "android library", "system utility"}
        filtered_tags = [t for t in raw_tags if t.lower() not in ignored_tags]
        display_tags = filtered_tags[:5] if filtered_tags else raw_tags[:5]
        chips_html = "".join(f"<span class='app-chip'>{esc(t)}</span>" for t in display_tags)

        footer_left = []
        if p.get("play_store_url"):
            footer_left.append(f"<a href='{esc(p['play_store_url'])}' target='_blank' rel='noopener noreferrer' class='app-chip-store'>Google Play</a>")
        elif badge:
            footer_left.append(f"<span class='app-chip'>{badge}</span>")
        elif p.get("visibility") == "public":
            footer_left.append("<span class='app-chip-open'>Open Source</span>")

        footer_right = []
        if p.get("visibility") == "public" and p.get("repo"):
            footer_right.append(f"<a href='https://github.com/{esc(p['repo'])}' target='_blank' class='btn-source' rel='noopener noreferrer'>GitHub &nearr;</a>")
        footer_right.append(f"<a href='{proj_url}' class='btn-details'>Explore Product &rarr;</a>")

        subtitle_html = f"<div class='app-subtitle'>{esc(sub_title)}</div>" if sub_title else ""

        search_terms = f"{main_title} {sub_title} {p.get('tagline', '')} {' '.join(p.get('tags', []))}".lower()

        card_markup = (
            f"<div class='app-card-wrapper' data-category='{ptype}' data-search='{esc(search_terms)}'>"
            f"  <div class='card app-card'>"
            f"    <div class='app-card-top'>"
            f"      <div class='app-card-header'>"
            f"        <div class='app-icon-wrapper'>{icon_card}</div>"
            f"        <div class='app-badges'>"
            f"          <span class='app-badge-cat'>{esc(cat_badge)}</span>"
            f"          {dpm_badge_html}"
            f"        </div>"
            f"      </div>"
            f"      <div class='app-title-group'>"
            f"        <h3 class='app-main-title'><a href='{proj_url}'>{esc(main_title)}</a></h3>"
            f"        {subtitle_html}"
            f"      </div>"
            f"      <p class='app-description'>{esc(p.get('tagline'))}</p>"
            f"      <div class='app-chips'>{chips_html}</div>"
            f"    </div>"
            f"    <div class='app-card-footer'>"
            f"      <div class='app-footer-left'>{''.join(footer_left)}</div>"
            f"      <div class='app-footer-right'>{''.join(footer_right)}</div>"
            f"    </div>"
            f"  </div>"
            f"</div>"
        )
        sections.get(ptype, sections["other"]).append(card_markup)

    # Load catalog profile and experience metadata
    profile = json.loads((CATALOG / "profile.json").read_text(encoding="utf-8")) if (CATALOG / "profile.json").exists() else {}
    experience = json.loads((CATALOG / "experience.json").read_text(encoding="utf-8")) if (CATALOG / "experience.json").exists() else {}

    body = render_profile_sections(site, profile, experience)
    body += (
        "<section id='projects' style='margin-top:3.5rem'>"
        "<h2 style='font-size:1.85rem;font-weight:800;margin-bottom:0.25rem;letter-spacing:-0.02em'>Featured Software &amp; Open Source Projects</h2>"
        "<p class='mut' style='margin-top:0;margin-bottom:1.5rem'>A portfolio of standalone Android applications, open-source libraries, and platform tools engineered by Vivek Umrao.</p>"
        "<div class='project-controls'>"
        "  <div class='search-wrapper'>"
        "    <span class='search-icon'>🔍</span>"
        "    <input type='text' id='project-search' class='search-input' placeholder='Search projects by name, keyword, or tech tag...' aria-label='Search projects'>"
        "  </div>"
        "  <div class='filter-tabs' role='group' aria-label='Filter Projects'>"
        "    <button class='filter-tab active' data-filter='all' type='button' aria-pressed='true'>All Projects</button>"
        "    <button class='filter-tab' data-filter='app' type='button' aria-pressed='false'>📱 Android Apps</button>"
        "    <button class='filter-tab' data-filter='library' type='button' aria-pressed='false'>📦 Libraries &amp; SDKs</button>"
        "    <button class='filter-tab' data-filter='other' type='button' aria-pressed='false'>⚙️ Systems &amp; Tools</button>"
        "  </div>"
        "</div>"
    )
    for key, title in (("app", "Android Applications"), ("library", "Libraries & SDKs"), ("other", "Enterprise Systems & Tools")):
        if sections[key]:
            body += (
                f"<div class='project-section-wrapper' data-sec-category='{key}'>"
                f"  <h3 style='margin-top:2.25rem;font-size:1.35rem;font-weight:700'>{title}</h3>"
                f"  <div class='grid'>{''.join(sections[key])}</div>"
                f"</div>"
            )
    body += "</section>"

    site.write("index.html", site.page(cfg.get("name", "Home"), body, cfg.get("tagline", ""), path=""))

    route_map = {}
    for p, root in projects:
        pid = p["id"]
        subpages = [n for n in ("privacy", "license") if (root / f"{n}.md").exists()]
        route_map[site.url(f"{pid}/").lower()] = site.url(f"{pid}/")
        for n in subpages:
            route_map[site.url(f"{pid}/{n}/").lower()] = site.url(f"{pid}/{n}/")
        for alias in p.get("aliases", []):
            route_map[site.url(f"{alias}/").lower()] = site.url(f"{pid}/")
            if "privacy" in subpages:
                route_map[site.url(f"{alias}/privacy/").lower()] = site.url(f"{pid}/privacy/")

    routes_json = json.dumps(route_map, ensure_ascii=False, separators=(",", ":")).replace("<", "\\u003c")
    redirect_script = (
        "<script>(function(){"
        f"var routes={routes_json};"
        "var p=location.pathname.toLowerCase();"
        "var k=p.endsWith('/')?p:p+'/';"
        "var target=routes[k];"
        "if(target&&target!==location.pathname){"
        "location.replace(target+location.search+location.hash);"
        "}"
        "})();</script>"
    )
    not_found = (redirect_script
                 + "<div class='proj-hero-card'><h1>Page not found</h1>"
                 f"<p>This address does not exist. <a href='{site.url('')}'>Go to the home page</a>.</p></div>")
    site.write("404.html", site.page("Page not found", not_found))
    site_url = cfg.get("site_url", "").rstrip("/")
    if site_url:
        paths = [""]
        for p, root in projects:
            paths.append(f"{p['id']}/")
            paths += [f"{p['id']}/{n}/" for n in ("privacy", "license") if (root / f"{n}.md").exists()]
        locs = "".join(f"<url><loc>{esc(site_url + site.url(x))}</loc></url>" for x in paths)
        site.write("sitemap.xml", f'<?xml version="1.0" encoding="UTF-8"?><urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">{locs}</urlset>')
        site.write("robots.txt", f"User-agent: *\nAllow: /\nSitemap: {site_url}{site.url('sitemap.xml')}\n")


    site.write("api/catalog.json", json.dumps({
        "projects": [p for p, _ in projects],
        "latest": {k: v[0] for k, v in by_app.items()}}, indent=2))
    print(f"built {len(projects)} projects, {len(manifests)} releases -> {out}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
