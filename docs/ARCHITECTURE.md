# AUREL.OS | Technical architecture

Version 0.2.2 · 2026-12-20 · PORT-06.7 · Approved architecture

This document describes the target architecture for Portfolio v2.0 at aurels.ro.
It consolidates the PORT-05 decisions. Planned files and checks may still be absent.
The release process requires separate approval and evidence.

## 1. System boundary

Visitors read a static portfolio. The browser renders the dashboard and six sections
from one HTML document. A separate public page carries licensing information.
The site needs no application server, database, inference service or frontend build.

### Deployment targets

| Environment | Delivery and purpose |
|---|---|
| Local preview | Serve `html/` on loopback from the development checkout. |
| Validation | GitHub-hosted runners check the selected revision without a running homelab. |
| Public production | Cloudflare Pages serves the approved static release at `aurels.ro` independently of home power and connectivity. |
| Private homelab | Caddy serves the same static content from a read-only mount for learning and portability. Restrict access to approved private paths. Keep website host ports unpublished. |

The documented legacy route uses Cloudflare Tunnel, cloudflared, Caddy and Nginx.
It requires no inbound website port forwarding. Verify the live route before cutover.
Cloudflare terminates public TLS and can inspect requests. Pages retains this provider
dependency. The private deployment provides no automatic failover.

Check Caddy routes, mounts, shared services and tunnel dependencies before retiring
Nginx. Preserve the old route for an agreed rollback window. Require separate approval
for DNS, routing, infrastructure changes and retirement. Keep unrelated services intact.

### Delivery policy

- Serve only reviewed static files. Keep provider-specific rules such as Pages
  `_headers` out of Caddy's public files. Configure equivalent controls per target.
- Start CSP with a deny-by-default policy. Permit required same-origin scripts,
  styles, images and fonts. Block framing, plug-ins, base URL changes and form
  submissions. Check for violations and unexpected browser requests before enforcement.
- Set `X-Content-Type-Options: nosniff` and a deliberate referrer policy. Review
  unused device permissions. Check MIME types and response headers at the browser.
- Verify public HTTPS and rollback certificate coverage before increasing HSTS
  gradually. Initially omit subdomain coverage and preload.
- Prefer revalidation for HTML and stable asset URLs. Verify updated assets after a
  release and rollback. Defer fingerprinting and long immutable cache lifetimes.
- Use managed Brotli or gzip where available and native Caddy compression privately.
  Verify negotiated delivery for eligible text. Assess WOFF2 savings, licenses and
  rendering before replacing fonts. No mandatory frontend build is introduced.

## 2. Source layout and ownership

Paths are relative to the repository root. The legacy root-level site remains in
place during development. Preview and release the redesign from `html/` only.

| Target path | Responsibility |
|---|---|
| `html/index.html` | Semantic dashboard, portfolio sections, return links and footer |
| `html/license.html` | Public software, content and third-party notices |
| `html/assets/css/tokens.css` | Shared design values from the design system |
| `html/assets/css/base.css` | Local font declarations, typography, document defaults and focus styles |
| `html/assets/css/layout.css` | Screen frame, responsive grid and content flow |
| `html/assets/css/components.css` | Reusable cards, panels, headings and controls |
| `html/assets/css/crt.css` | Decorative effects, off state and reduced-motion behavior |
| `html/assets/js/crt.js` | Effects preference and accessible control state |
| `html/assets/fonts/` | Original font files with bundled notices in their respective directories |
| `html/assets/css/artwork.css` | Header grid, inline SVG sizing and cursor animation and reduced-motion rules |
| `tests/e2e/` | Python browser checks and shared pytest fixtures |
| `package.json` and `package-lock.json` | Node-based development tools and locked dependencies |
| `.github/workflows/ci.yml` and `.github/dependabot.yml` | Hosted checks and dependency update proposals |
| `docs/` and `AGENTS.md` | Engineering decisions, requirements and contributor guidance |

Keep each stylesheet directly loadable. Load tokens and base rules before layout,
components and effects. Shared markup patterns and CSS classes are sufficient for
the current six sections. Revisit templating only if repeated content becomes
difficult to maintain consistently.

## 3. Navigation and content

Use a native link for each complete module card. Give each destination a unique,
stable section ID and a visible heading. Provide a return link to the dashboard.
A visitor can open a section directly, reload it and use browser history without
a client-side router. All core content remains present when JavaScript is disabled.

Follow the order and labels in [the design system](DESIGN-SYSTEM.md). Keep the
two-column desktop grid and allow a single column on narrow screens. Use normal
document scrolling. Keep interactive controls outside card links.

PROFILE stays visible. The other modules use independent `details` entries with
visible `summary` controls. They start collapsed and allow several entries to stay
open. The Hyand link targets `#qa-case-study` on the visible QA.04 summary.
Readers open the entry themselves. Check this path by keyboard and with scripts off.

Review career details, contact destinations and project examples with the owner.
Exclude employer logos, confidential data and invented metrics. The status bar
is decorative. It must never imply that the site monitors live infrastructure.

## 4. CRT rendering and accessibility

The [design system](DESIGN-SYSTEM.md) owns the v0.4 palette, font roles, curvature,
glow, scanlines and seven simulated pixel imperfections. Change those values there
and in the shared tokens together after approval. Keep the visual layer independent
of layout so turning it off leaves text, links and focus indicators in place.

Use CSS for the recessed screen, shadows and static overlays. Keep overlays out
of the accessibility tree and pointer handling. The only repeating animation is
the decorative SVG cursor. It blinks in discrete steps every 1.1 seconds only
with CRT enabled and `prefers-reduced-motion: no-preference`. Otherwise it stays
steady. Avoid geometric distortion and preserve readable font fallbacks.

**Approved CRT behavior**

- Start with readable content and working links. If JavaScript is unavailable or
  initialization fails, leave decorative effects off and hide the inactive toggle.
- Once the toggle works, restore the visitor’s saved choice from `localStorage`.
  Enable effects by default when no valid preference is available.
- Use a button with a stable accessible name. Keep its pressed state synchronized
  with the visible effects. Apply changes immediately and save only the on/off choice.
- If reading or writing storage fails, keep the toggle functional and retain the
  current choice in memory for the lifetime of the page.

The controller stores `on` or `off` under `aurel-os.crt` in local storage.
The dashboard and licence page share that preference when served from the same origin.

## 5. Development and review

Use a dedicated development checkout on the Ubuntu host. For the initial redesign,
work on `feature/aurel-os` and keep `main` release-ready. Serve only `html/` through
a Python HTTP preview bound to loopback. Keep the preview outside the public tunnel.
A separate directory reduces accidental publication but still shares host permissions.

VS Code is the planned editor. Continue with Ollama and cloud assistants are optional.
Neither development nor CI requires model access. Apply [AGENTS.md](../AGENTS.md)
to generated changes. Review provenance, scope, correctness and sensitive content.
Keep credentials and private infrastructure details outside the repository.

## 6. QA and continuous integration

Use Python with pytest and the official [pytest-playwright plugin](https://playwright.dev/python/docs/intro)
for browser automation. Prefer the synchronous API for these independent journeys.
Use an isolated virtual environment outside `html/` and keep it out of Git.
Record the Python version, pinned test dependencies and matching browser setup
when adopting the tools. Use the same definitions in local and hosted runs.

Keep Node.js LTS and npm for Lighthouse CI, axe-core, ESLint and Prettier.
Run axe-core in the test browser using a pinned local copy. Keep the scanner
out of the deployed pages and run the JavaScript-disabled checks separately.
The production site still serves native HTML, CSS, JavaScript, SVG and fonts.

| Review area | Planned evidence | Requirements |
|---|---|---|
| Dashboard and navigation | Playwright for Python with pytest, including a JavaScript-disabled path and direct section links | FR-01, FR-02, QA-02 |
| Visual behavior | Compare with v0.4 across representative viewports and both effects states | UI-01–03, UX-01 |
| Accessibility | axe checks plus keyboard, zoom, focus, contrast and motion review | UX-02 |
| Maintainability | HTML validation, ESLint, Prettier and source review | ARCH-01–04 |
| Content and assets | Owner review, source attribution and distribution inventory | CNT-01–03 |
| Performance | Lighthouse CI budgets and reproducible preview measurements | PERF-01 |
| Release | Revision, CI evidence, approved public file list, rollback and live smoke evidence | SEC-01, QA-01, CICD-01–02 |

Establish a repeatable default CRT baseline. Record the browser, viewport, runner
and measurement conditions. Start variable timing metrics as warnings. Agree on
numeric budgets and blocking criteria before release testing. Compare CRT on and
off during targeted review. Check provider behaviour separately from local CI.

Run selected deterministic checks against a local preview on a GitHub-hosted runner.
Keep deployment credentials out of validation jobs. Report the revision, checks run,
failures and gaps. Review dependency updates before merging. The test plan will define
the browser matrix, thresholds, execution conditions and release gates. Automated
checks alone cannot establish accessibility conformance or content accuracy.

## 7. Release and rollback

1. Identify the approved source revision and review its evidence and outstanding risks.
2. Prepare a clean public file set from the **contents** of that revision’s `html/`.
   The deployed entry point must be `index.html` at the web root, never `html/index.html`.
3. Check every included file against the release inventory. Exclude Git data, editor
   backups, private documentation, tests, tooling and secrets. Include required notices.
4. Preserve the previous release and routing information. Distinguish the initial
   domain cutover from later Pages rollbacks. Prevent unapproved public previews
   and automatic publication from development branches.
5. Verify rollback in an approved safe scope. Obtain release approval before changing
   production. A push, merge or passing workflow does not authorize deployment.
6. After deployment, verify HTTPS, the intended revision, navigation and asset delivery.
   Verify the license URL, genuine 404 responses, headers, cache behaviour and
   compression. Confirm public delivery has no dependency on the private origin.
   If a check fails, stop, preserve evidence and follow the authorized recovery procedure.

The deployment runbook must define the switch method, stale-file handling, rollback
trigger and recovery verification. Do not pull the entire repository into the web root.

## 8. Decision references

- [Project brief](PROJECT.md) and [requirements](REQUIREMENTS.md) define scope and acceptance.
- [Licensing](../LICENSING.md) separates software, personal material and legacy rights.
- [Third-party notices](../THIRD-PARTY-NOTICES.md) records selected assets and outstanding checks.

The test plan and deployment runbook remain separate deliverables. This document
records no test verdict, production change or release approval.
