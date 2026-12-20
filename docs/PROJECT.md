# AUREL.OS | Portfolio v2.0

Version: 0.3.2\
Date: 2026-12-20\
Status: Approved project brief  
Initiation task: PORT-01

## 1. Vision

Transform aurels.ro into a distinctive professional portfolio inspired by vintage CRT terminals, retro operating systems and pixel-art engineering environments.

AUREL.OS combines deliberate visual imperfections with modern engineering quality. It is both a professional presentation of my experience and a practical, AI-assisted software engineering project.

## 2. Objectives

- Present my professional experience in test management, quality assurance and engineering in a clear, credible way.
- Showcase personal homelab, local AI and development projects through accessible technical case studies.
- Develop practical skills in frontend engineering, UI/UX, AI-assisted development, test automation, CI/CD and secure deployment.
- Demonstrate a maintainable engineering lifecycle from requirements and design to release and documentation.
- Preserve the availability and integrity of the existing production website during development.

## 3. Target audience

Primary: recruiters, hiring managers and technical colleagues.

Secondary: QA engineers, developers, homelab enthusiasts, local AI practitioners and visitors interested in retro computing.

The site must remain understandable without familiarity with terminal commands or gaming conventions.

## 4. Design direction

Use prototype v0.4 and [the design system](DESIGN-SYSTEM.md) as the visual baseline. Preserve its top status bar, profile header with pixel-art computer, six-card navigation grid (two columns by three rows on desktop) and footer links. Adapt the layout for smaller screens.

Use fluorescent yellow text, dark green-black surfaces and restrained borders. One pixel-art desktop computer with a blinking cursor introduces the portfolio. Keep navigation cards and module headings text-only.

Approved palette

| Token role | Colour |
|---|---|
| Background | `#0A0B08` |
| Surface | `#171A10` |
| Primary | `#E8FF32` |
| Secondary | `#929E35` |
| Accent | `#FFC857` |

Use subtle scanlines, phosphor glow, screen curvature, noise and a few simulated stuck/dead pixels as decorative effects. Keep effects configurable and independent of functionality. Do not obscure content, reduce contrast below accessibility requirements, intercept input or introduce distracting flicker.

The prototype establishes visual intent, not exact implementation measurements or a final asset set.

## 5. MVP scope

| Module | Purpose |
|---|---|
| 01 / PROFILE | About me, professional identity and relevant competencies |
| 02 / CAREER.LOG | Professional journey and verified career milestones |
| 03 / QA_LAB | Test management, quality engineering and automation practices |
| 04 / HOMELAB | Sanitized infrastructure overview and selected project case studies |
| 05 / LOCAL_AI | Local LLM, RAG and AI engineering experiments |
| 06 / DEV_WORKSHOP | Development, automation, CI/CD and selected repositories |

The MVP includes the CRT dashboard, working navigation, readable content for all six modules, responsive layout, GitHub/LinkedIn/contact links where verified, a reusable component and token system, and lightweight decorative CRT effects. PROFILE remains visible. The other five modules use expandable terminal-log entries.

Navigation must work through ordinary links and keyboard controls. The terminal theme must not require visitors to play a game or enter commands.

## 6. Future enhancements and exclusions

Candidates after the core experience is stable: optional boot sequence, terminal commands as alternative navigation, Easter eggs, sound with explicit opt-in, richer animation and an AUREL.OS development case study.

Not part of the initial MVP: mandatory gameplay, user accounts, live infrastructure telemetry, public local-LLM endpoints, a database/CMS, complex 3D rendering or unnecessary runtime dependencies. Reconsider only for a demonstrated requirement.

Never publish confidential employer/customer information, secrets, private topology or fabricated achievements, skill ratings, measurements or test results.

## 7. Engineering approach

Use the existing portfolio repository (`AurelSto/portfolio`) and production domain (`aurels.ro`). Develop the redesign on `feature/aurel-os`. Keep `main` release-ready. Build a static dashboard and a separate licence page with semantic HTML, anchor links, CSS, SVG and optional JavaScript. No frontend build step is required.

Use a separate Git checkout and serve its `html/` directory on loopback for local preview. Release only reviewed public files from that directory. Keep the existing site in place until an approved cutover.

Use local and cloud AI as complementary development assistants. Establish design tokens and reusable components before generating larger sections. Maintain explicit AI development rules in AGENTS.md. AI must not invent design tokens, requirements, dependencies, evidence or authority to make changes. Review generated code and assets for correctness, security, maintainability and licensing.

Use Cloudflare Pages for public production so visitors can reach the portfolio while the homelab is offline. Retain a separate private Caddy deployment for learning and portability. Both targets use the same static content. Automatic failover is deferred. Cloudflare terminates public TLS and can process visitor requests.

Keep validation separate from publication. Review the [technical architecture](ARCHITECTURE.md) and agree on rollback before changing hosting, DNS or the existing tunnel.

Apply risk-based QA throughout development. Maintain traceability from requirements to test cases, execution evidence and defects. Use Python with pytest and Playwright for browser checks, axe-core for accessibility checks, Lighthouse CI for performance budgets and GitHub-hosted Actions runners for CI. Keep Node.js and npm for supporting QA tools. All QA dependencies stay outside the production runtime. Portfolio testing is separate from the historical homelab/local-ai/local-ai-dev test consolidation.

## 8. Proposed release acceptance criteria

- All six modules and intended public links work; navigation does not depend on decorative effects.
- Content is accurate, reviewed and suitable for public disclosure.
- The approved design direction is recognizable on desktop and adapted appropriately for mobile.
- Keyboard navigation, visible focus, readable contrast and reduced-motion behavior are verified. Target WCAG 2.2 AA for applicable criteria; exact checks belong in the test plan.
- CRT effects can be disabled or reduced without losing information or functionality.
- Define performance budgets and representative browser and device coverage before release testing. Verify them before release.
- Assets, dependencies and generated content receive a proportionate security and licensing review.
- Agreed release-blocking tests pass with recorded evidence; unresolved defects and risks are explicitly assessed.
- Deployment and rollback procedures are documented and approved before production changes.

These criteria are proposals, not test results. Numerical performance thresholds and detailed release gates remain to be defined.

## 9. Roadmap

1. Project initiation and existing website review.
2. Requirements, design system and visual prototyping.
3. Technical architecture and development foundation.
4. Core dashboard and portfolio modules.
5. CRT effects and pixel-art experience.
6. Integrated QA and release readiness (testing also occurs throughout development).
7. CI/CD, deployment and verification.
8. Documentation and retrospective (maintained progressively).

## 10. Decision references

[Requirements](REQUIREMENTS.md) defines release scope. [Design system](DESIGN-SYSTEM.md) records the visual baseline. Consult [Licensing](../LICENSING.md) and [Third-party notices](../THIRD-PARTY-NOTICES.md) before distributing assets. Track implementation progress and verification evidence separately.

## Revision history

- 0.1.0 (2026-12-15) – Initial project brief and six-module scope.
- 0.2.0 (2026-12-17) – Align the brief with the approved visual baseline, development branch, static frontend, QA approach and deployment boundary.
- 0.3.0 (2026-12-18) – Separate hosted production from private deployment and expand QA coverage.
- 0.3.1 (2026-12-20) – Align the project scope with the approved header and text-only modules.
- 0.3.2 (2026-12-20) – Select Python for browser automation to reuse skills across the portfolio and homelab projects.
