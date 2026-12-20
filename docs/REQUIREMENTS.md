# AUREL.OS | Requirements specification

Version: 0.3.2\
Date: 2026-12-20\
Status: Approved requirements baseline  
Task: PORT-03  
Target release: Portfolio v2.0

## 1. Scope and basis

PORT-03 consolidated 60 draft entries into 20 approved requirements in v0.2.0. This revision updates hosting and verification criteria while preserving IDs and priorities, including the exclusion of employer logos. See [the project brief](PROJECT.md) for the agreed scope.

AUREL.OS is a professional portfolio and AI-assisted engineering learning project. It must remain usable without terminal knowledge or gameplay. The existing production website remains unchanged during development.

## 2. Requirements

Must = required for release; Should = desired, with any deferral explicitly agreed. Acceptance criteria describe expected outcomes, not executed tests. Verification methods are proposed: Review = human review; Manual = interactive check; Auto = automated check. Combine checks where practical; one requirement does not imply one test case or GitHub issue.

| ID | Priority | Requirement | Acceptance criteria | Verification |
|---|---|---|---|---|
| FR-01 | Must | Functional dashboard and all six portfolio modules | Dashboard links to PROFILE (professional summary and competencies), CAREER.LOG (chronological career milestones), QA_LAB (test management, quality engineering and automation), HOMELAB (sanitized infrastructure and project examples), LOCAL_AI (LLM and RAG experiments), and DEV_WORKSHOP (development, automation, CI/CD and repositories). All destinations contain reviewed content. | Auto + Review |
| FR-02 | Must | Intuitive navigation and working external links | All six modules are reachable through visible links, with clear return paths and browser back navigation. GitHub, LinkedIn and contact destinations are verified before release. Exclude dummy links, mandatory commands and gameplay. Verify core content, native disclosures and navigation with JavaScript disabled. | Auto + Manual |
| UI-01 | Must | Approved CRT dashboard layout, palette and typography | Desktop layout retains the top status bar, computer/profile hero, two-column by three-row navigation grid and footer. Use approved palette: background #0A0B08, surface #171A10, primary #E8FF32, secondary #929E35, accent #FFC857. Terminal typography remains readable; visual comparison with accepted mockup is approved by owner. | Review |
| UI-02 | Must | Pixel-art computer and consistent text navigation | Show the decorative desktop computer in the header. Keep cards and module headings text-only. Use consistent labelled disclosures outside PROFILE. The cursor remains steady with CRT off or reduced motion requested. | Review |
| UI-03 | Must | Configurable CRT imperfections and effects | Recognizable subtle scanlines, phosphor glow, curvature, noise and simulated stuck/dead pixels. Effects can be reduced or disabled without losing information or functionality; do not obstruct input, impair readability or introduce distracting flicker. | Manual + Review |
| UX-01 | Must | Responsive desktop and mobile experience | Representative narrow and wide layouts remain readable and navigable without unintended overflow or overlap. Exact viewport/device coverage belongs in TEST-PLAN.md. | Auto + Manual |
| UX-02 | Must | Accessible content, keyboard navigation and readable contrast | Target applicable WCAG 2.2 AA criteria, including semantic structure, meaningful alternatives, accessible names, keyboard operation, logical visible focus, contrast, zoom/reflow and reduced-motion preference. Assess with proportionate automated and manual checks; do not claim conformance without evidence. | Auto + Manual |
| CNT-01 | Must | Accurate, reviewed professional and technical content | Owner reviews migrated content, career details and project descriptions; no fabricated achievements, ratings, metrics or test results. Relevant existing content is retained or deliberately omitted. Project examples distinguish outcomes from limitations. | Review |
| CNT-02 | Must | No employer logos or confidential information | Employer names may appear as reviewed text; no employer logos are displayed. No confidential customer/employer information, secrets, private topology or unapproved personal information in public content or graphics. | Review |
| CNT-03 | Must | Appropriate asset licensing and attribution | Retained and new third-party materials have known provenance and required notices; generated assets receive suitability review. | Review |
| PERF-01 | Must | Lightweight website with efficient rendering | Optimize images and runtime work, avoid unnecessary dependencies and layout shifts, and verify agreed performance budgets using reproducible Lighthouse CI preview measurements. Verify cache revalidation and negotiated compression for eligible responses on the release target. Establish numeric thresholds after prototyping and before release testing. | Auto + Review |
| SEC-01 | Must | Secure deployment without unnecessary exposure | Public output contains only intended files; exclude editor backups, metadata, Git data, private docs and secrets. Review dependencies and generated code for material security issues. Verify public HTTPS, restrictive CSP, MIME sniffing protection, referrer policy and staged HSTS. Verify private Caddy access restrictions, a read-only content mount and no published website host ports unless separately approved. No public AI endpoints or new tracking/external runtime resources without approved need. | Review + Manual |
| ARCH-01 | Must | Static-hosting-compatible architecture | The same static content runs on Cloudflare Pages independently of homelab uptime and on private Caddy without requiring an application backend, database or inference service. | Manual |
| ARCH-02 | Must | Modular components and centralized design tokens | Repeated UI patterns reuse components/styles and documented tokens; content, presentation and decorative effects are independently maintainable. | Review |
| ARCH-03 | Must | AI development guardrails | AGENTS.md defines approved scope, design tokens, dependency controls, review rules and restrictions against fabricated evidence or unauthorized actions. Local and cloud AI are complementary assistants; generated code is reviewed. | Review |
| ARCH-04 | Should | Reproducible development setup and documentation | Concise repository instructions describe source layout, prerequisites and preview/build steps; another maintainer can follow them. Mandatory deployment and rollback instructions remain covered by CICD-02. | Review + Manual |
| QA-01 | Must | Risk-based testing and requirements traceability | All Must requirements map to planned verification. Record actual outcomes, evidence, defects and coverage gaps. Release-blocking defects are resolved; residual risks and deferrals require owner approval. Portfolio test IDs remain separate from historical consolidation. | Review |
| QA-02 | Must | Automated critical regression checks | Repeatable checks cover dashboard, six destinations, critical navigation and representative responsive behavior. Representative browser/device compatibility is verified; detailed matrix and test methods belong in TEST-PLAN.md. | Auto + Manual |
| CICD-01 | Must | Version control and automated CI quality checks | Release source and revision are identifiable in the portfolio repository. Include Lighthouse CI budget reporting alongside Playwright and axe-core. Distinguish advisory results from blocking failures. Selected deterministic checks run in GitHub Actions or approved equivalent and visibly fail on errors, without depending on homelab uptime. | Review + Auto |
| CICD-02 | Must | Isolated development, controlled deployment and rollback | Development/preview do not write to production webroot. Identify release revision, target and approval before deployment; preserve recoverable previous release and verify practical rollback in an agreed safe scope. Following approved deployment, smoke-check the correct version, navigation, HTTPS, security headers and asset delivery. Confirm the private deployment stays outside public routing. | Review + Manual |

## 3. Implementation decisions and open details

- [Design system](DESIGN-SYSTEM.md) records the selected fonts, tokens, components and CRT settings.
- The static frontend uses ordinary HTML anchors for all six modules. Preview the public directory locally. Use Playwright for Python with pytest for browser automation and GitHub Actions for CI.
- FR-02 verification remains pending. Include dashboard and return links, the Hyand case study link and independent disclosures in the JavaScript-disabled check.
- TEST-PLAN.md: risk-based coverage, representative browser/device and viewport matrix, evidence format, performance measurement conditions and release gates. Record candidate limits separately from approved thresholds. Baseline the default CRT experience before setting release gates.
- Backlog: optional boot sequence, terminal commands, Easter eggs, sound (opt-in), richer animations and AUREL.OS case study. Not required for v2.0.
- Exclusions: mandatory gameplay, accounts, live infrastructure telemetry, public AI endpoints, database/CMS and complex 3D runtime. Changes require separate approval.

## 4. Release acceptance

All Must requirements must meet agreed acceptance criteria with proportionate evidence. Should deferrals and residual risks are reviewed explicitly; no unresolved release-blocking defects. Owner approves public content, visual direction and production release. No test verdict is inferred from implementation completion.

## 5. Draft migration reference

For review continuity only; v0.1.0 was never approved as a requirements baseline. The v0.2.0 consolidation retired the earlier draft requirement identifiers. Historical test identifiers remain unchanged.

| Previous draft entries | Consolidated destination |
|---|---|
| FR-01–07 | FR-01 |
| FR-08–10, UX-07 | FR-02 |
| UI-01–03 | UI-01 |
| UI-04, UI-07 | UI-02 |
| UI-05–06 | UI-03 |
| UX-01 | UX-01 |
| UX-02–06 | UX-02 |
| CNT-01–02, CNT-06 | CNT-01 |
| CNT-03–04 | CNT-02 |
| CNT-05 | CNT-03 |
| PERF-01–04 | PERF-01; test-plan details |
| SEC-01–05 | SEC-01 |
| ARCH-01 | ARCH-01 |
| ARCH-02–03 | ARCH-02 |
| ARCH-04 | ARCH-03 |
| ARCH-06 | ARCH-04 |
| QA-01, QA-04–05 | QA-01; release acceptance |
| QA-02–03 | QA-02; test-plan details |
| CICD-01–02 | CICD-01 |
| ARCH-05, CICD-03–05 | CICD-02 |
| FUT-01–05 | Backlog and exclusions |

## 6. Revision history

- 0.2.0 – Approved PORT-03 baseline with 19 Must requirements and one Should requirement (ARCH-04).
- 0.2.1 – Record the technical decisions and preserve the original requirements table. Production parity, final content and live ingress verification remain open.
- 0.3.0 – Update PERF-01, SEC-01, ARCH-01 and CICD-01–02 for managed production, private hosting and QA. No deployment or test result is implied.
- 0.3.1 – Align UI-02 with the approved artwork change and clarify the existing FR-02 verification scope.
- 0.3.2 – Switch browser automation to Python. Requirement IDs, priorities and acceptance criteria remain unchanged.

Reference for accessibility assessment: https://www.w3.org/TR/WCAG22/.
