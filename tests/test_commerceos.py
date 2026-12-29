"""Browser regression tests for inventory management.

From the repository root, run
    python -m pip install pytest playwright
    python -m playwright install chromium
    python -m pytest -q tests/test_commerceos.py
"""

import os
from pathlib import Path

import pytest
from playwright.sync_api import sync_playwright


@pytest.fixture(scope="module")
def browser():
    with sync_playwright() as pw:
        browser = pw.chromium.launch(executable_path=os.getenv("CHROMIUM_PATH"))
        yield browser
        browser.close()


@pytest.fixture
def page(browser):
    # Use an isolated origin and storage for each test. No development server required.
    app = Path(__file__).resolve().parents[1] / "index.html"
    page = browser.new_page(viewport={"width": 1150, "height": 850})
    errors = []
    page.on("pageerror", lambda error: errors.append(str(error)))
    page.route("https://app.test/", lambda route: route.fulfill(path=app))
    page.goto("https://app.test/")
    yield page
    page.close()
    assert not errors, errors


def add(p, a, b, c, status):
    for i, v in enumerate((a, b, c)):
        p.fill("#f" + str(i), v)
    p.select_option("#status", status)
    p.click("#form button")
    assert p.input_value("#f0") == ""


def read(p, sel):
    return p.locator(sel).all_text_contents()


def test_stock_editor_validation_and_value(page):
    p = page
    add(p, "Cable", "12", "40", "Active")
    p.click("text=Update stock")
    p.fill(".item input", "-5")
    p.click("text=Save stock")
    assert p.locator(".item input:invalid").count() == 1
    p.click("text=Cancel")
    assert read(p, ".stats strong") == ["1", "12", "480.00"]
    for value, total in [("1.5", "60.00"), ("0", "0.00")]:
        p.click("text=Update stock")
        p.fill(".item input", value)
        p.click("text=Save stock")
        p.reload()
        assert read(p, ".stats strong") == ["1", value, total]
        assert p.locator(".item select").input_value() == "Active"


def test_editing_filtered_stock_preserves_the_other_product(page):
    add(page, "Notebook", "10", "25", "Active")
    add(page, "Pen", "5", "10", "Archived")
    page.fill("#search", "Pen")
    page.click("text=Update stock")
    page.fill(".item input", "8")
    page.press(".item input", "Enter")
    assert read(page, ".stats strong") == ["2", "18", "330.00"]
    page.reload()
    assert read(page, ".item p") == ["10 · 25", "8 · 10"]
    assert page.locator(".item select").last.input_value() == "Archived"


def test_stock_notice_only_tracks_active_products(page):
    add(page, "Paper", "0", "15", "Archived")
    assert not page.inner_text("#stockNotice")
    page.select_option(".item select", "Active")
    assert page.inner_text("#stockNotice").endswith(": 1")
    assert "Out of stock" in page.inner_text(".item")
    page.click("text=Update stock")
    page.fill(".item input", "20")
    page.click("text=Save stock")
    assert not page.inner_text("#stockNotice")
    assert "Out of stock" not in page.inner_text(".item")
