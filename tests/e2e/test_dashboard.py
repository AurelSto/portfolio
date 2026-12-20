"""PORT-T01 | Dashboard navigation | FR-01, FR-02, QA-02."""

import pytest
from playwright.sync_api import Page, expect

MODULES = {
    "profile": "01 / PROFILE",
    "career": "02 / CAREER.LOG",
    "qa-lab": "03 / QA_LAB",
    "homelab": "04 / HOMELAB",
    "local-ai": "05 / LOCAL_AI",
    "dev-workshop": "06 / DEV_WORKSHOP",
}


@pytest.fixture(params=[(1280, 800), (390, 844)], ids=["desktop", "mobile"])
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


def expect_destination(page: Page, site_url: str, fragment: str):
    expect(page).to_have_url(f"{site_url}#{fragment}")
    section = page.locator(f"section#{fragment}")
    expect(page.locator(f"#{fragment}")).to_have_count(1)
    heading = section.get_by_role("heading", level=2, name=MODULES[fragment], exact=True)
    expect(heading).to_be_in_viewport()
    content = section.locator(".terminal-panel p" if fragment == "profile" else "summary").first
    expect(content).to_be_visible()
    expect(content).not_to_have_text("")
    return section


@pytest.mark.parametrize("fragment", MODULES)
def test_port_t01_module_round_trip(page: Page, site_url: str, fragment: str):
    page.goto(site_url)
    nav = page.get_by_role("navigation", name="Portfolio modules")
    expect(nav.get_by_role("link")).to_have_count(len(MODULES))
    expect(page.locator('a[href="#dashboard"]')).to_have_count(len(MODULES))

    card = nav.get_by_role("link", name=MODULES[fragment])
    expect(card).to_have_attribute("href", f"#{fragment}")
    card.click()
    section = expect_destination(page, site_url, fragment)

    back = section.get_by_role("link", name="Return to dashboard")
    expect(back).to_have_attribute("href", "#dashboard")
    back.click()
    expect(page).to_have_url(f"{site_url}#dashboard")
    expect(page.locator("#dashboard h1")).to_be_in_viewport()


def test_port_t01_direct_link_and_history(page: Page, site_url: str):
    page.goto(f"{site_url}#qa-lab")
    expect_destination(page, site_url, "qa-lab")
    page.goto(f"{site_url}#dashboard")
    expect(page.locator("#dashboard h1")).to_be_in_viewport()
    page.goto(f"{site_url}#qa-lab")
    expect_destination(page, site_url, "qa-lab")
    page.reload()
    expect_destination(page, site_url, "qa-lab")

    page.go_back()
    expect(page).to_have_url(f"{site_url}#dashboard")
    expect(page.locator("#dashboard h1")).to_be_in_viewport()
    page.go_forward()
    expect_destination(page, site_url, "qa-lab")
