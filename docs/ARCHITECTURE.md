# AUREL.OS | Technical architecture

Version 0.1.1 · 2026-12-17 · PORT-06.7 · Approved architecture

This document describes the target architecture for Portfolio v2.0 at aurels.ro.
It consolidates the PORT-05 decisions. Planned files and checks may still be absent.
The release process requires separate approval and evidence.

## 1. System boundary

Visitors read a static portfolio. The browser renders the dashboard and six sections
from one HTML document. A separate public page carries licensing information.
The site needs no application server, database, inference service or frontend build.

```text
Development checkout
  html/ ──> loopback preview ──> browser and local QA
  source revision ──> GitHub ──> GitHub-hosted CI
  approved revision ──> reviewed public files ──> controlled release

Documented production request path
  visitor ──> Cloudflare ──> Cloudflare Tunnel ──> cloudflared
          ──> Caddy ──> Nginx ──> read-only static files
```

The hosting path reflects the existing deployment records. Recheck it before release.
Retain the read-only content mount and avoid publishing Nginx host ports.
The origin depends on homelab uptime. Hosted CI must be able to check a revision
while the origin is offline. A successful CI run cannot establish live availability.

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
| `html/assets/artwork/` | Reviewed illustrations and reusable visual assets |
| `tests/e2e/` and `playwright.config.ts` | Browser checks and their execution settings |
| `package.json` and `package-lock.json` | Development tools, scripts and locked dependency versions |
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

Review career details, contact destinations and project examples with the owner.
Exclude employer logos, confidential data and invented metrics. The status bar
is decorative. It must never imply that the site monitors live infrastructure.

## 4. CRT rendering and accessibility

The [design system](DESIGN-SYSTEM.md) owns the v0.4 palette, font roles, curvature,
glow, scanlines and seven simulated pixel imperfections. Change those values there
and in the shared tokens together after approval. Keep the visual layer independent
of layout so turning it off leaves text, links and focus indicators in place.

Use CSS for the recessed screen, shadows and static overlays. Keep overlays out
of the accessibility tree and pointer handling. Avoid continuous animation and
geometric distortion. Respect reduced motion and preserve readable fallbacks if
local fonts fail. Use labeled outline icons and meaningful alternatives for
informative artwork. Keep essential text outside images.

**Approved CRT behavior**

- Start with readable content and working links. If JavaScript is unavailable or
  initialization fails, leave decorative effects off and hide the inactive toggle.
- Once the toggle works, restore the visitor’s saved choice from `localStorage`.
  Enable effects by default when no valid preference is available.
- Use a button with a stable accessible name. Keep its pressed state synchronized
  with the visible effects. Apply changes immediately and save only the on/off choice.
- If reading or writing storage fails, keep the toggle functional and retain the
  current choice in memory for the lifetime of the page.

This decision resolves the persistence question in the design system. Prototype
v0.4 remains the visual reference even though it resets the toggle on reload.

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

Use Node.js LTS and npm for tooling. Introduce tools progressively and lock versions
when adopted. The browser receives native HTML, CSS, JavaScript and SVG.

| Review area | Planned evidence | Requirements |
|---|---|---|
| Dashboard and navigation | Playwright with TypeScript, including a JavaScript-disabled path and direct section links | FR-01, FR-02, QA-02 |
| Visual behavior | Compare with v0.4 across representative viewports and both effects states | UI-01–03, UX-01 |
| Accessibility | axe checks plus keyboard, zoom, focus, contrast and motion review | UX-02 |
| Maintainability | HTML validation, ESLint, Prettier and source review | ARCH-01–04 |
| Content and assets | Owner review, source attribution and distribution inventory | CNT-01–03 |
| Performance | Reproducible preview measurements and selective Lighthouse analysis | PERF-01 |
| Release | Revision, CI evidence, approved public file list, rollback and live smoke evidence | SEC-01, QA-01, CICD-01–02 |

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
4. Confirm the deployment target and preserve a recoverable previous release. Account
   for obsolete legacy files and the existing bind mount when choosing the switch method.
5. Verify rollback in an approved safe scope. Obtain release approval before changing
   production. A push, merge or passing workflow does not authorize deployment.
6. After deployment, verify HTTPS, the intended revision, navigation and asset delivery.
   If a check fails, stop, preserve evidence and follow the authorized recovery procedure.

The deployment runbook must define the switch method, stale-file handling, rollback
trigger and recovery verification. Do not pull the entire repository into the web root.

## 8. Decision references

- [Project brief](PROJECT.md) and [requirements](REQUIREMENTS.md) define scope and acceptance.
- [Licensing](../LICENSING.md) separates software, personal material and legacy rights.
- [Third-party notices](../THIRD-PARTY-NOTICES.md) records selected assets and outstanding checks.

The test plan and deployment runbook remain separate deliverables. This document
records no test verdict, production change or release approval.
