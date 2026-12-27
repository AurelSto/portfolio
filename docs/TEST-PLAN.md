# AUREL.OS | Portfolio v2.0 test plan

**Version 0.1.3 · 2026-12-27 · CI scope reduction approved**

Repository `AurelSto/portfolio` · Design basis `feature/aurel-os` at [3112427](https://github.com/AurelSto/portfolio/tree/3112427). Record the actual revision for each execution.

[Requirements 0.3.2](REQUIREMENTS.md) · [Architecture](ARCHITECTURE.md) · [Design system](DESIGN-SYSTEM.md) · [Project brief](PROJECT.md)

## 1. Scope and evidence

The first risk is that a visitor cannot reach or read the work. Next come incorrect or private content, broken attribution, and accidental exposure during deployment. Exercise the public files in `html/` independently of the legacy root site. Exclude live homelab services, AI model execution and historical test consolidation.

All 12 PORT-T identifiers belong to the portfolio. **Initial status for every check is Not run.** Earlier screenshots, owner feedback, link observations and source counts inform the design. They do not establish results on the integrated revision. The failed inference benchmark is historical content to represent accurately.

Approval of the plan does not authorize execution, tool installation, publication or infrastructure changes. Obtain approval for each defined execution scope. Use synthetic data and a clean browser context. Never send a contact message during validation.

## 2. Entry conditions and coverage

Use pytest with Playwright for Python. Record Python, plugin, Playwright and browser versions with the run. Keep accessibility scans separate from the JavaScript-disabled navigation path.

Identify the revision, environment and approved checks. Use a clean loopback preview of the contents of `html/` for local checks. Record any differences from the release candidate. Keep validation outside the production webroot. Use existing tools where available and record missing prerequisites.

| When | Approved coverage | Purpose |
|---|---|---|
| Changed frontend | Python with pytest-playwright, Chromium at 1280×800 and 390×844 CSS pixels | PORT-T01 to T04 core paths including JavaScript disabled, plus automated portions of T05 and T06 |
| Before release | Firefox and WebKit at 1280×800 and 390×844 | Repeat navigation, disclosure, toggle and layout smoke checks on both pages |
| Layout changes or release | Chromium at 320×568, 768×1024 and just below and above 40, 42 and 52 rem | Check card, summary and hero transitions. Use the actual browser font setting to locate breakpoints. |
| Manual candidate review | Desktop Edge on Linux and Android Chrome on a physical phone, portrait and landscape | Keyboard, zoom, touch, scroll, screen edges and visual review. Record actual versions and viewport sizes. |
| Approved deployment stage | Isolated target, then authorized public and private routes | PORT-T10 to T12. Record target-specific gaps separately. |

Use the full matrix only where specified. Repeat affected checks after changes. Emulation alone cannot establish physical-device behaviour. Record unavailable environments as gaps.

## 3. Checks and requirements traceability

Each row gives the action and expected result. The linked requirements remain authoritative. Automated checks run against the preview unless a different target is explicitly approved.

| Proposed ID and method | Requirements | Procedure and expected result |
|---|---|---|
| PORT-T01 · Browser + review | FR-01, FR-02, QA-02 | Follow each dashboard card to its matching heading and return. Open a fragment directly, reload and use Back and Forward. Verify all six unique targets, six returns and visible content. Repeat without JavaScript. No router, commands or game interaction required. |
| PORT-T02 · Browser + keyboard | FR-01, FR-02, UI-02, UX-02, QA-02 | In a fresh context expect PROFILE visible and 8 career, 4 QA, 3 homelab, 3 AI and 3 development disclosures closed. Open two, close one and verify the other stays open. From Hyand follow the QA.04 link. Its summary must be visible and keyboard reachable. Activate it to read the case study. Repeat with scripts disabled. |
| PORT-T03 · Browser + owner review | FR-02, CNT-03, QA-02 | Open the licence page, expand MIT terms, read both font notices and return to the dashboard. Verify project, benchmark, attribution, GitHub and LinkedIn destinations and inspect the mail address. Keep third-party availability out of deterministic CI. A sign-in wall alone leaves the destination unverified. |
| PORT-T04 · Browser + visual | UI-02, UI-03, UX-02 | Start with empty storage. CRT defaults on. Toggle off and back on, checking the label, pressed state, reload and both pages on the same origin. Block storage and verify the current page still toggles. Reduced motion or CRT off leaves a steady cursor. Without JavaScript, the inactive control stays hidden, effects stay off and content remains usable. |
| PORT-T05 · Browser + owner review | UI-01, UI-02, UI-03, UX-01, QA-02 | Compare both pages with the accepted design. Check fonts, colours, status bar, single decorative PC, text-only cards, two-by-three desktop grid, stacked mobile layout and footer. Inspect long labels and expanded panels. Check seven pixel marks, glow, scanlines, glass and curvature with CRT on. No unintended scrolling across the page, clipping, obscured controls or distracting flicker. Repeat with effects off. |
| PORT-T06 · axe-core + manual | UX-01, UX-02, UI-03 | Scan both pages in both effects states, including expanded content. Tab and Shift+Tab through skip links, navigation, summaries, licence and toggle. Verify names, roles, state, reading order, visible focus, contrast and unobstructed activation. Check 200% zoom and reflow at 320 CSS pixels. Review applicable [WCAG 2.2 AA criteria](https://www.w3.org/TR/WCAG22/) and record findings that automation cannot settle. |
| PORT-T07 · Owner + source review | FR-01, CNT-01, CNT-02, CNT-03 | Compare career entries and technical claims with approved sources. Check the failed benchmark, recovery limitations and planned CI wording. Inspect text, SVG, links, metadata and public files for sensitive details or employer logos. Preserve the approved hostname. Match MIT text, personal exclusions, artwork provenance, font files and notices to the release inventory. Record content and rights decisions. |
| PORT-T08 · Engineering review + walkthrough | ARCH-01, ARCH-02, ARCH-03, ARCH-04 | Inspect AGENTS.md, dependency decisions and generated changes. Verify shared tokens and components, separate optional effects and no runtime backend. Have another maintainer follow the README preview instructions from a clean checkout. Record the walkthrough separately so an agreed ARCH-04 deferral cannot mask a Must gap. |
| PORT-T09 · Lighthouse CI + review | PERF-01, CICD-01 | Measure both pages under the protocol below. Review transferred files, font loading, layout shifts and CRT cost. Publish comparable results against approved budgets when available. Require T11 for delivery evidence. |
| PORT-T10 · CI + release review | QA-01, QA-02, CICD-01, SEC-01 | Check a GitHub-hosted run identifies its revision, uses locked tools and performs Playwright, axe and performance reporting without the homelab or deployment credentials. Verify blocking failures surface using existing failure evidence or an approved isolated fixture. Check the public file list, dependency review, traceability, unresolved defects and owner decisions. |
| PORT-T11 · Target review + manual | ARCH-01, SEC-01, PERF-01, CICD-02 | Compare reviewed content on Pages and private Caddy. Verify public HTTPS, effective CSP, nosniff, referrer policy and approved HSTS stage. Check MIME types, revalidation after changes and compression for eligible text. Confirm no unapproved runtime requests, secrets or repository files. Verify restricted private routes, read-only mount and no unapproved published ports. Confirm public delivery is independent of home availability through routing evidence or an approved isolated check. |
| PORT-T12 · Release rehearsal + smoke | CICD-02, SEC-01, ARCH-01 | Before cutover, identify revision, approved target, previous release and routing, recovery trigger and owner. Rehearse recovery in approved isolation. Distinguish initial domain rollback from later Pages rollback. After authorized deployment check revision, root, navigation, licence, assets, genuine 404, HTTPS, headers and cache freshness. Verify private content remains isolated. Stop on failure and preserve evidence for authorized recovery. |

## 4. Performance and release decisions

- **CI scope (2026-12-27).** Dedicated HTML validation, ESLint and Prettier are excluded with owner approval. Reuse existing automated regression checks and Lighthouse budgets instead of introducing additional tooling.

- **Baseline first.** Propose three fresh-profile runs per page with CRT on. Record browser and Lighthouse versions, runner, mobile profile, viewport, throttling, cache state, URL and revision. Retain individual results and medians for LCP, CLS, total blocking time and transfer size. Compare CRT off under matched conditions if investigating rendering cost.
- **Approved budgets (2026-12-27).** Both pages: median LCP <= 2000 ms, CLS <= 0.10, TBT <= 200 ms and transfer size <= 300000 bytes. Individual-run exceedances produce warnings. Median exceedances, missing or invalid measurements and scanner failures fail the CI job. Overall Lighthouse scores remain informational. These are laboratory budgets, not production Core Web Vitals measurements.
- **Before release.** Require evidence for each applicable Must criterion, including manual review. Proposed CI blockers include broken internal paths, inaccessible core navigation, deterministic regression failures and violated approved hard budgets. Resolve blockers and record retests. Obtain owner decisions for residual risks and any ARCH-04 deferral. No unapproved public preview or production change.
- **At release.** Complete pre-deployment checks and obtain explicit owner approval for the revision and target. Keep live-only checks pending until deployment. Close release validation only after recording the live checks. A successful CI run alone cannot authorize release or establish accessibility conformance.

## 5. Execution record

Use one compact record per run with rows per check and environment. Link existing evidence instead of duplicating logs.

| Run / date / tester | Plan version / commit / target | Check / environment | Actual result / status | Evidence / defect / retest |
|---|---|---|---|---|
| — | — | — | — | — |

Use **Not run**, **Blocked**, **Fail**, **Inconclusive** or **Pass**. Record partial coverage explicitly. For failures, include reproduction steps, expected and actual behaviour, impact, affected revision and a redacted evidence link. Connect the fix and retest to the same defect. Preserve earlier outcomes.
