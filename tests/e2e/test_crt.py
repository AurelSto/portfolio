"""PORT-T04 | CRT effects and preferences."""

import pytest
from playwright.sync_api import Page, expect


@pytest.fixture(params=[(1280, 800), (390, 844)],
                ids=["desktop", "mobile"])
def browser_context_args(browser_context_args, request):
    width, height = request.param
    return {
        **browser_context_args,
        "viewport": {"width": width, "height": height},
    }


def expect_crt(page: Page, enabled: bool):
    toggle = page.get_by_role("button", name="CRT effects", exact=True)

    expect(toggle).to_be_visible()
    expect(toggle).to_have_attribute(
        "aria-pressed", str(enabled).lower()
    )
    expect(toggle).to_have_text("CRT effects")
    expect(page.locator("#crt-state")).to_be_visible()
    expect(page.locator("#crt-state")).to_have_text("ON" if enabled else "OFF")
    expect(page.locator("html")).to_have_attribute(
        "data-crt", "on" if enabled else "off"
    )
    return toggle


def test_port_t04_toggle_and_persistence(page: Page, site_url: str):
    page.emulate_media(reduced_motion="no-preference")
    page.goto(site_url)

    toggle = expect_crt(page, True)
    cursor = page.locator(".terminal-cursor")
    expect(cursor).to_have_css("animation-name", "terminal-blink")

    toggle.click()
    expect_crt(page, False)
    expect(cursor).to_have_css("animation-name", "none")

    page.reload()
    expect_crt(page, False)

    page.goto(f"{site_url}license.html")
    toggle = expect_crt(page, False)
    toggle.click()
    expect_crt(page, True)

    page.reload()
    expect_crt(page, True)

    page.goto(site_url)
    expect_crt(page, True)
    expect(cursor).to_have_css("animation-name", "terminal-blink")


def test_port_t04_storage_unavailable(page: Page, site_url: str):
    page.add_init_script("""
        Object.defineProperty(window, "localStorage", {
            configurable: true,
            get() {
                throw new DOMException("Storage unavailable", "SecurityError");
            }
        });
    """)

    page.goto(site_url)

    toggle = expect_crt(page, True)
    toggle.click()
    expect_crt(page, False)
    toggle.click()
    expect_crt(page, True)


def test_port_t04_reduced_motion(page: Page, site_url: str):
    page.emulate_media(reduced_motion="reduce")
    page.goto(site_url)

    expect_crt(page, True)
    expect(page.locator(".terminal-cursor")).to_have_css(
        "animation-name", "none"
    )


def test_port_t04_no_javascript(browser, browser_context_args, site_url):
    context = browser.new_context(**{
        **browser_context_args,
        "java_script_enabled": False,
    })

    try:
        page = context.new_page()
        page.goto(site_url)

        expect(page.locator("#crt-toggle")).to_be_hidden()
        expect(page.locator("html")).not_to_have_attribute(
            "data-crt", "on"
        )
        expect(page.locator(".terminal-cursor")).to_have_css(
            "animation-name", "none"
        )
        expect(page.locator("#dashboard h1")).to_be_visible()

        page.goto(f"{site_url}license.html")
        expect(page.locator("#crt-toggle")).to_be_hidden()
        expect(page.locator("html")).not_to_have_attribute(
            "data-crt", "on"
        )
        expect(page.get_by_role(
            "heading", name="License & Attribution"
        )).to_be_visible()

    finally:
        context.close()
