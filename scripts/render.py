#!/usr/bin/env python3
"""Zet een getekende cringe-thumbnail (HTML) om naar PNG.

  python scripts/render.py assets/voor-na.html -o thumb.png

Gebruikt Chrome, Chromium of Edge als die er is, en anders Playwright.
Geen van beide? Open het HTML-bestand in je browser en maak een schermafbeelding.
"""
import argparse
import os
import pathlib
import shutil
import subprocess
import sys
import tempfile

BROWSERS = [
    "google-chrome", "google-chrome-stable", "chromium", "chromium-browser", "chrome", "msedge",
    "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome",
    "/Applications/Microsoft Edge.app/Contents/MacOS/Microsoft Edge",
    "C:/Program Files/Google/Chrome/Application/chrome.exe",
    "C:/Program Files (x86)/Microsoft/Edge/Application/msedge.exe",
]


def met_browser(url, doel, schaal):
    for naam in BROWSERS:
        pad = shutil.which(naam)
        if not pad:
            continue
        with tempfile.TemporaryDirectory(ignore_cleanup_errors=True) as profiel:
            opdracht = [pad, "--headless", "--disable-gpu", "--hide-scrollbars", f"--user-data-dir={profiel}",
                        "--window-size=1280,720", f"--force-device-scale-factor={schaal}",
                        "--virtual-time-budget=3000", f"--screenshot={doel}", url]
            if hasattr(os, "geteuid") and os.geteuid() == 0:
                opdracht.insert(1, "--no-sandbox")  # Chrome weigert anders als root in een container
            try:
                subprocess.run(opdracht, capture_output=True, timeout=60)
            except (OSError, subprocess.TimeoutExpired):
                continue
        if doel.is_file():
            return True
    return False


def met_playwright(url, doel, schaal):
    try:
        from playwright.sync_api import sync_playwright
        with sync_playwright() as p:
            browser = p.chromium.launch()
            pagina = browser.new_page(viewport={"width": 1280, "height": 720}, device_scale_factor=schaal)
            pagina.goto(url)
            pagina.wait_for_timeout(500)
            pagina.screenshot(path=str(doel))
            browser.close()
        return True
    except Exception:
        return False


def main():
    p = argparse.ArgumentParser(description="Zet een getekende cringe-thumbnail (HTML) om naar PNG.")
    p.add_argument("html")
    p.add_argument("-o", "--uitvoer", default="cringe-thumbnail.png")
    p.add_argument("--schaal", type=int, default=2, choices=(1, 2, 3), help="2 geeft 2560x1440 (standaard)")
    a = p.parse_args()
    bron, doel = pathlib.Path(a.html).resolve(), pathlib.Path(a.uitvoer).resolve()
    if not bron.is_file():
        sys.exit(f"Bestand niet gevonden: {bron}")
    doel.unlink(missing_ok=True)
    if not (met_browser(bron.as_uri(), doel, a.schaal) or met_playwright(bron.as_uri(), doel, a.schaal)):
        sys.exit(f"Geen browser gevonden. Open {bron} zelf en maak een schermafbeelding.")
    print(f"Klaar: {doel}")


if __name__ == "__main__":
    main()
