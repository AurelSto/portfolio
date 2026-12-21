"""PORT-T02 | Content disclosures and keyboard navigation."""

import pytest
from playwright.sync_api import Page, expect

DISCLOSURE_COUNTS = {
    "profile": 0,
    "career": 8,
    "qa-lab": 4,
    "homelab": 3,
    "local-ai": 3,
    "dev-workshop": 3,
}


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


def tab_to(page, target, max_tabs=80):
    """Reach a target using keyboard navigation only."""
    for _ in range(max_tabs):
        if target.and_(page.locator(":focus")).count() == 1:
            return
        page.keyboard.press("Tab")

    expect(target).to_be_focused()


def test_port_t02_profile_visibility(page: Page, site_url: str):
    page.goto(f"{site_url}#profile")

    profile = page.locator("#profile")

    expect(profile.locator(".terminal-panel p").first).to_be_visible()
    expect(profile.get_by_role(
        "heading", name="CORE_COMPETENCIES"
    )).to_be_visible()
    expect(profile.locator("details")).to_have_count(0)


def test_port_t02_initial_disclosure_states(page: Page, site_url: str):
    page.goto(site_url)

    for fragment, count in DISCLOSURE_COUNTS.items():
        section = page.locator(f"#{fragment}")

        expect(section.locator("details")).to_have_count(count)
        expect(section.locator("details[open]")).to_have_count(0)
        expect(section.locator("summary")).to_have_count(count)

        for summary in section.locator("summary").all():
            expect(summary).to_be_visible()
            expect(summary).not_to_have_text("")


def test_port_t02_independent_disclosures(page: Page, site_url: str):
    page.goto(f"{site_url}#qa-lab")

    first = page.locator("#qa-lab details").filter(has_text="QA.01")
    second = page.locator("#qa-lab details").filter(has_text="QA.02")

    first_panel = first.locator(".terminal-panel")
    second_panel = second.locator(".terminal-panel")

    first.locator("summary").click()
    expect(first_panel).to_be_visible()

    second.locator("summary").click()
    expect(first_panel).to_be_visible()
    expect(second_panel).to_be_visible()

    first.locator("summary").click()
    expect(first_panel).to_be_hidden()
    expect(second_panel).to_be_visible()

    second.locator("summary").click()
    expect(second_panel).to_be_hidden()


def test_port_t02_keyboard_navigation(page: Page, site_url: str):
    page.goto(f"{site_url}#career")

    hyand = page.locator("#career details").filter(
        has_text="HYAND ROMANIA"
    )
    hyand_summary = hyand.locator("summary")

    tab_to(page, hyand_summary)
    expect(hyand_summary).to_be_focused()
    page.keyboard.press("Enter")

    link = hyand.get_by_role(
        "link", name="See the QA_LAB case study."
    )
    expect(link).to_be_visible()
    expect(link).to_have_attribute("href", "#qa-case-study")

    tab_to(page, link)
    page.keyboard.press("Enter")

    expect(page).to_have_url(f"{site_url}#qa-case-study")

    case_summary = page.locator("#qa-case-study")
    case_panel = page.locator("#qa-lab details").filter(
        has_text="QA.04"
    ).locator(".terminal-panel")

    expect(case_summary).to_be_in_viewport()
    expect(case_panel).to_be_hidden()

    tab_to(page, case_summary)
    expect(case_summary).to_be_focused()
    page.keyboard.press("Enter")

    expect(case_panel).to_be_visible()
    expect(case_panel).not_to_have_text("")
