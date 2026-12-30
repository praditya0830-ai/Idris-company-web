"""29 Dec 2026: the site's Sign in goes to the Studio account panel, and "Apply for Design Partner" preselects yes."""
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent


def test_sign_in_links_to_the_studio_account_panel():
    html = (ROOT / "index.html").read_text(encoding="utf-8")
    assert 'id="navSignIn" href="https://praditya0830-ai.github.io/Idris-studio/?signin=1"' in html
    assert 'id="drawerSignIn"' in html


def test_apply_for_design_partner_preselects_yes():
    html = (ROOT / "index.html").read_text(encoding="utf-8")
    js = (ROOT / "assets" / "site.js").read_text(encoding="utf-8")
    assert 'data-partner="yes" id="applyPartner"' in html
    assert "function preselectPartner" in js and "#f-partner" in js
    assert 'name="design_partner"' in html and '<option value="yes">' in html
