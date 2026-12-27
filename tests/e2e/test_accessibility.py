"""PORT-T06 | Automated accessibility validation."""

import base64
import hashlib
import json
import sys
from pathlib import Path
from tempfile import mkdtemp

import pytest
from playwright.sync_api import Page, expect


AXE_VERSION = "4.14.0"
AXE_CHECKSUM = "IMCf4Veoo0ow4kGqofza3mV3NPCKs3ns++t9RcxG6Hg="


@pytest.fixture(scope="session")
def axe_script():
    script = (
        Path(sys.prefix) / "share/axe-core"
        / AXE_VERSION / "axe.min.js"
    )

    assert script.is_file(), "Missing pinned axe-core installation"

    checksum = base64.b64encode(
        hashlib.sha256(script.read_bytes()).digest()
    ).decode()

    assert checksum == AXE_CHECKSUM, "axe-core checksum mismatch"
    return script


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
    return Path(mkdtemp(prefix="port-t06-", dir=root))


def scan(page: Page):
    return page.evaluate("""
        async () => {
            await document.fonts.ready;

            return await axe.run(document, {
                runOnly: {
                    type: "tag",
                    values: [
                        "wcag2a", "wcag2aa",
                        "wcag21a", "wcag21aa",
                        "wcag22aa"
                    ]
                }
            });
        }
    """)


@pytest.mark.parametrize("kind", ["dashboard", "license"])
@pytest.mark.parametrize("enabled", [True, False],
                         ids=["crt-on", "crt-off"])
def test_port_t06_accessibility(
    page: Page, site_url, axe_script, evidence_dir,
    kind, enabled
):
    page.goto(site_url if kind == "dashboard"
              else f"{site_url}license.html")

    if not enabled:
        page.get_by_role("button", name="CRT effects").click()

    expect(page.locator("html")).to_have_attribute(
        "data-crt", "on" if enabled else "off"
    )

    page.add_script_tag(path=axe_script)
    assert page.evaluate("axe.version") == AXE_VERSION

    device = "desktop" if page.viewport_size["width"] == 1280 else "mobile"
    effects = "crt-on" if enabled else "crt-off"

    findings = []

    for state in ("normal", "expanded"):
        if state == "expanded":
            details = page.locator("details")
            assert details.count() > 0
            details.evaluate_all(
                "(nodes) => nodes.forEach(node => node.open = true)"
            )

        result = scan(page)

        report = evidence_dir / f"{kind}-{device}-{effects}-{state}.json"
        report.write_text(json.dumps(result, indent=2), encoding="utf-8")

        assert result["passes"], "No passing accessibility rules evaluated"

        for rule in result["violations"]:
            findings.append(
                f"{state}: {rule['id']} ({len(rule['nodes'])} nodes)"
            )

    assert not findings, "\\n".join(findings)
