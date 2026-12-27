"""PORT-T05 | Visual design and responsive layout."""

from pathlib import Path
from tempfile import mkdtemp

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


@pytest.fixture(scope="session")
def evidence_dir():
    root = Path(__file__).resolve().parents[2] / "test-results"
    root.mkdir(exist_ok=True)
    return Path(mkdtemp(prefix="port-t05-", dir=root))


def assert_no_horizontal_overflow(page: Page):
    dimensions = page.evaluate("""
        () => ({
            viewport: document.documentElement.clientWidth,
            content: Math.max(
                document.documentElement.scrollWidth,
                document.body.scrollWidth
            )
        })
    """)

    assert dimensions["content"] <= dimensions["viewport"] + 1, dimensions


@pytest.mark.parametrize("kind", ["dashboard", "license"])
@pytest.mark.parametrize("enabled", [True, False], ids=["crt-on", "crt-off"])
def test_port_t05_layout(page: Page, site_url: str,
                         evidence_dir, kind, enabled):

    page.goto(site_url if kind == "dashboard"
              else f"{site_url}license.html")

    if not enabled:
        page.get_by_role("button", name="CRT effects").click()

    expect(page.locator("html")).to_have_attribute(
        "data-crt", "on" if enabled else "off"
    )

    assert_no_horizontal_overflow(page)

    if kind == "dashboard":
        grid = page.locator(".module-grid")
        expect(grid.locator(".module-card")).to_have_count(6)
        expect(grid.locator("img, svg")).to_have_count(0)
        expect(page.locator("svg.terminal-art")).to_have_count(1)

        columns = grid.evaluate(
            "(el) => getComputedStyle(el).gridTemplateColumns.split(' ').length"
        )
        expected_columns = 2 if page.viewport_size["width"] == 1280 else 1
        assert columns == expected_columns

        career_entries = page.locator("#career > .terminal-log > details")

        for index in range(3):
            disclosure = career_entries.nth(index)
            disclosure.locator("summary").click()
            panel = disclosure.locator(".terminal-panel")
            expect(panel).to_be_visible()

            rectangles = panel.evaluate(
                """node => Array.from(node.children, child => {
                    const r = child.getBoundingClientRect();
                    return {left: r.left, top: r.top, bottom: r.bottom};
                })"""
            )

            assert all(
                abs(r["left"] - rectangles[0]["left"]) <= 1
                for r in rectangles
            ), f"Career panel {index + 1} is not single-column"

            assert all(
                current["top"] >= previous["bottom"] - 1
                for previous, current in zip(rectangles, rectangles[1:])
            ), f"Career panel {index + 1} has overlapping content"

            if index != 0:
                disclosure.locator("summary").click()

    else:
        page.get_by_text("Read the full MIT License", exact=True).click()
        expect(page.locator("details[open]")).to_have_count(1)

    assert_no_horizontal_overflow(page)

    fonts = page.evaluate("""
        async () => {
            await document.fonts.ready;
            return Array.from(document.fonts)
                .filter(font => font.status === "loaded")
                .map(font => font.family.replace(/["']/g, ""));
        }
    """)

    assert "Modern DOS" in fonts
    assert "IBM Plex Mono" in fonts

    pixels = page.evaluate("""
        () => getComputedStyle(document.body, "::after")
            .backgroundImage
    """)

    assert pixels.count("linear-gradient(") == (7 if enabled else 0)

    page.evaluate("window.scrollTo(0, 0)")

    device = "desktop" if page.viewport_size["width"] == 1280 else "mobile"
    effects = "crt-on" if enabled else "crt-off"

    page.screenshot(
        path=str(evidence_dir / f"{kind}-{device}-{effects}.png"),
        full_page=not enabled,
        animations="disabled",
    )

    if enabled:
        page.evaluate("""
            window.scrollTo({
                top: window.innerHeight + 50,
                behavior: "instant"
            })
        """)
        page.screenshot(
            path=str(evidence_dir / f"{kind}-{device}-{effects}-scrolled.png"),
            animations="disabled",
        )
