"""Capture documentation screenshots with Playwright.

Spins up nothing itself — expects the app already running on PORT (default
5000). Saves PNGs into docs/assets/. Used to generate README imagery.

    python scripts/capture_screenshots.py
"""

from __future__ import annotations

import os
import sys
from pathlib import Path

from playwright.sync_api import sync_playwright

BASE = os.environ.get("BASE_URL", "http://127.0.0.1:5000")
OUT = Path(__file__).resolve().parent.parent / "docs" / "assets"
OUT.mkdir(parents=True, exist_ok=True)

DESKTOP = {"width": 1440, "height": 900}
MOBILE = {"width": 390, "height": 844}

# Freeze infinite animations so captures are deterministic.
FREEZE_CSS = "*{animation:none !important;transition:none !important}"
REVEAL_JS = (
    "document.querySelectorAll('.reveal').forEach(e=>e.classList.add('is-visible'));"
    "document.querySelectorAll('[data-count]').forEach(e=>{e.textContent=e.getAttribute('data-count');});"
)


def set_theme(page, theme: str) -> None:
    page.add_init_script(f"try{{localStorage.setItem('mbs-theme','{theme}')}}catch(e){{}}")


def shoot(page, path: str, name: str, full_page=True) -> None:
    page.goto(f"{BASE}{path}", wait_until="networkidle")
    page.evaluate(REVEAL_JS)
    page.wait_for_timeout(1300)  # let animated counters reach their target
    page.add_style_tag(content=FREEZE_CSS)
    page.evaluate(REVEAL_JS)
    page.wait_for_timeout(150)
    page.screenshot(path=str(OUT / name), full_page=full_page)
    print(f"  saved {name}")


def login(page) -> None:
    page.goto(f"{BASE}/login", wait_until="networkidle")
    page.fill("input[name=username]", "demo")
    page.fill("input[name=password]", "demo123")
    page.click("button[type=submit]")
    page.wait_for_load_state("networkidle")


def main() -> int:
    with sync_playwright() as p:
        browser = p.chromium.launch()

        # ── Light theme, desktop ───────────────────────────────────────
        ctx = browser.new_context(viewport=DESKTOP, device_scale_factor=2)
        page = ctx.new_page()
        set_theme(page, "light")
        page.goto(BASE)  # apply init script
        print("Light / desktop:")
        shoot(page, "/", "landing.png")
        login(page)
        shoot(page, "/dashboard", "dashboard.png")
        shoot(page, "/candidates", "candidates.png", full_page=False)
        shoot(page, "/candidates/add", "add-candidate.png")
        ctx.close()

        # ── Dark theme, desktop ────────────────────────────────────────
        ctx = browser.new_context(viewport=DESKTOP, device_scale_factor=2)
        page = ctx.new_page()
        set_theme(page, "dark")
        page.goto(BASE)
        print("Dark / desktop:")
        login(page)
        shoot(page, "/dashboard", "dashboard-dark.png")
        ctx.close()

        # ── Mobile ─────────────────────────────────────────────────────
        ctx = browser.new_context(viewport=MOBILE, device_scale_factor=2)
        page = ctx.new_page()
        set_theme(page, "light")
        page.goto(BASE)
        print("Light / mobile:")
        login(page)
        shoot(page, "/dashboard", "mobile-dashboard.png", full_page=False)
        ctx.close()

        browser.close()
    print("Done.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
