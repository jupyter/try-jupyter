"""Tests for the kernels in the launcher."""

import pytest
from playwright.sync_api import Page


@pytest.mark.parametrize("section", ["Notebook", "Console"])
def test_launcher_default_kernel(page: Page, base_url: str, section: str) -> None:
    page.goto(f"{base_url}/lab/index.html", wait_until="networkidle", timeout=60000)

    title = page.locator(".jp-Launcher-sectionTitle", has_text=section)
    labels = page.locator(".jp-Launcher-section", has=title).locator(".jp-LauncherCard-label")

    # The xeus kernels show up in the launcher after the Pyodide kernel.
    labels.filter(has_text="(XPython)").wait_for(timeout=60000)

    assert "(XPython)" in labels.first.inner_text()
