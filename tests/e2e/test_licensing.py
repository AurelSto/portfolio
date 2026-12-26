"""PORT-T03 | Licence, attribution and external links."""

import re

import pytest
from playwright.sync_api import Page, expect


@pytest.fixture(params=[(1280, 800), (390, 844)],
                ids=["desktop", "mobile"])
def viewport_size(request):
    width, height = request.param
    return {"width": width, "height": height}


@pytest.fixture(params=[True, False], ids=["js-on", "js-off"])
def browser_context_args(browser_context_args, viewport_size, request):
    return {
        **browser_context_args,
        "viewport": viewport_size,
        "java_script_enabled": request.param,
    }


CONTACT_LINKS = {
    "GitHub": "https://github.com/AurelSto",
    "LinkedIn": "https://www.linkedin.com/in/aurel-stoicescu-a0434456",
    "Contact": "mailto:aurel.stoicescu@gmail.com",
}

DASHBOARD_LINKS = {
    **CONTACT_LINKS,
    "portfolio": "https://github.com/AurelSto/portfolio",
    "homelab": "https://github.com/AurelSto/homelab",
    "local-ai": "https://github.com/AurelSto/local-ai",
    "local-ai-dev": "https://github.com/AurelSto/local-ai-dev",
    "Read the benchmark record":
        "https://github.com/AurelSto/local-ai-dev/blob/main/BENCHMARKS.md",
}

ATTRIBUTION_LINKS = {
    **CONTACT_LINKS,
    "HTML5 UP": "https://html5up.net/stellar",
    "Creative Commons Attribution 3.0 Unported":
        "https://creativecommons.org/licenses/by/3.0/",
}

FONT_LICENSES = [
    (
        "Creative Commons CC0 1.0 Universal",
        "assets/fonts/modern-dos/LICENSE.txt",
        "CC0 1.0 Universal",
    ),
    (
        "SIL Open Font License 1.1",
        "assets/fonts/ibm-plex-mono/OFL.txt",
        "SIL OPEN FONT LICENSE Version 1.1",
    ),
]


def test_port_t03_license_navigation(page: Page, site_url: str):
    page.goto(site_url)

    page.get_by_role("link", name="License", exact=True).click()
    expect(page).to_have_url(f"{site_url}license.html")
    expect(page.get_by_role(
        "heading", name="License & Attribution", exact=True
    )).to_be_visible()

    terms = page.locator("details").filter(
        has_text="Read the full MIT License"
    )
    expect(terms.locator("p").first).to_be_hidden()

    terms.locator("summary").click()

    expect(terms.get_by_text("MIT License", exact=True)).to_be_visible()
    expect(terms.get_by_text(
        "The above copyright notice", exact=False
    )).to_be_visible()
    expect(terms.get_by_text(
        "THE SOFTWARE IS PROVIDED", exact=False
    )).to_be_visible()

    page.get_by_role(
        "link", name="Return to dashboard", exact=True
    ).first.click()

    expect(page).to_have_url(f"{site_url}#dashboard")
    expect(page.locator("#dashboard h1")).to_be_in_viewport()


def test_port_t03_font_attribution(page: Page, site_url: str):
    for label, path, expected_text in FONT_LICENSES:
        page.goto(f"{site_url}license.html")

        link = page.get_by_role("link", name=label, exact=True)
        expect(link).to_have_attribute("href", path)

        url = f"{site_url}{path}"

        with page.expect_response(url) as response:
            link.click()

        assert response.value.ok
        expect(page).to_have_url(url)
        expect(page.locator("body")).to_contain_text(expected_text)


def test_port_t03_external_links(page: Page, site_url: str):
    for path, links in [
        ("", DASHBOARD_LINKS),
        ("license.html", ATTRIBUTION_LINKS),
    ]:
        page.goto(f"{site_url}{path}")

        for label, href in links.items():
            link = page.locator("a").filter(
                has_text=re.compile(r"^\s*" + re.escape(label) + r"\s*$")
            )

            expect(link).to_have_count(1)
            expect(link).to_have_attribute("href", href)
