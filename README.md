# AUREL.OS | Aurel Stoicescu

[My portfolio](https://aurels.ro/) covers quality engineering, test management, automation and personal engineering projects. The AUREL.OS redesign is in development on `feature/aurel-os`. The public site may still show the previous version.

## Local preview

From the repository root, use Python 3 to serve only the public directory on loopback.

```sh
python3 -m http.server 8081 --bind 127.0.0.1 --directory html
```

Open [the dashboard](http://127.0.0.1:8081/) or [the licence page](http://127.0.0.1:8081/license.html). Stop the preview with Ctrl+C. The site needs no frontend build or package installation.

## Local validation

Create the isolated testing environment and install its dependencies:

    python3 -m venv .venv
    .venv/bin/python -m pip install -r requirements-dev.txt
    .venv/bin/playwright install chromium
    .venv/bin/python scripts/setup-axe.py

Run the Chromium regression suite:

    .venv/bin/pytest tests/e2e --browser chromium --output=test-results/playwright

The axe-core setup script verifies the pinned browser script checksum
against the upstream release. Axe-core and its licence notices remain
inside the virtual environment, outside the public directory and Git.

Node.js and npm are not required for these browser tests.
Accessibility scans supplement, rather than replace, manual review.

## How it works

The dashboard links to six sections in [index.html](html/index.html). PROFILE stays visible. The other five use native HTML disclosure controls so readers can compare entries and navigate with JavaScript disabled.

[Stylesheets](html/assets/css/) define typography, layout, reusable components and the CRT appearance. Both fonts are bundled locally. [crt.js](html/assets/js/crt.js) controls optional visual effects and remembers the visitor’s preference when browser storage is available.

## Hosting and validation

The previous portfolio used Cloudflare Tunnel, Caddy and Nginx on a home server without inbound website port forwarding. That setup depends on the server being online. Cloudflare terminates public TLS.

The [target architecture](docs/ARCHITECTURE.md) uses Cloudflare Pages for public hosting and private Caddy hosting for the homelab. Only reviewed files from `html/` belong in a release. Publishing, domain cutover and retiring the old route require separate decisions.

Implemented GitHub Actions checks include Python browser tests using pytest and Playwright, axe accessibility checks and Lighthouse CI performance budgets. See the [test plan](docs/TEST-PLAN.md) for coverage. The [requirements](docs/REQUIREMENTS.md) define acceptance criteria. Record test outcomes and release approval separately.

## Project records and reuse

See the [project brief](docs/PROJECT.md), [design system](docs/DESIGN-SYSTEM.md) and [contributor guidance](AGENTS.md).

The [MIT licence](LICENSE) covers original reusable software. See [licensing scope](LICENSING.md) and [third-party notices](THIRD-PARTY-NOTICES.md) for personal content, branding, artwork and fonts. The previous Stellar template by HTML5 UP retains its [original notice](LICENSE.txt).
