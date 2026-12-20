# AUREL.OS | Design system

Version: 0.3.0\
Date: 2026-12-20\
Status: Approved visual baseline for implementation  
Task: PORT-04.6

## 1. Design intent

Deliberate visual imperfections. Uncompromising engineering quality.

The approved v0.4 prototype established the palette, typography, screen shape and dashboard layout. The later approved AUREL.OS preview refined the header and introduced the terminal log. Follow the component descriptions below for the current design.

## 2. Design tokens

Approved palette:

| CSS token | Value | Role |
|---|---|---|
| `--color-background` | `#0A0B08` | Screen background |
| `--color-surface` | `#171A10` | Cards and content panels |
| `--color-primary` | `#E8FF32` | Main phosphor text and terminal prompt |
| `--color-secondary` | `#929E35` | Secondary labels and borders, subject to contrast |
| `--color-accent` | `#FFC857` | Focus, emphasis and selected status details |

Proposed shared spacing scale: 4, 8, 12, 16, 24, 32, 48 CSS px. Start with 1px card borders, square card corners, 16px grid gaps and responsive screen padding `clamp(1.5rem,5vw,3.5rem)` as in v0.4. Prefer relative units for typography and responsive spacing. Use shared tokens rather than repeated hard-coded values. Additional colours or effects require a documented role; do not invent tokens in generated code.

## 3. Typography

Accepted families: Modern DOS (Jayvee Enaguas) for display; IBM Plex Mono for readable content. Use Modern DOS 8×16 Regular (`ModernDOS8x16.ttf`) and IBM Plex Mono Regular (`IBMPlexMono-Regular.ttf`), as visually accepted in the local prototype. Prefer regular weight; avoid artificial bold if it damages pixel shapes.

| Role | Family | Proposed starting size |
|---|---|---|
| Main AUREL.OS title | Modern DOS | 40–64px, responsive |
| Module heading | Modern DOS | 28–36px |
| Navigation card title | Modern DOS | 20–28px |
| Body / descriptions | IBM Plex Mono | 16px, line-height 1.6 |
| Card subtitles / footer | IBM Plex Mono | 14px |
| Status bar | IBM Plex Mono | 12–14px |

Use a system monospace fallback; allow wrapping and browser zoom. Use uppercase for short terminal labels, sentence case for paragraphs. Limit line length to roughly 70 characters where practical. Self-host approved font files, using the original regular TTF files for this release; verify actual font license, embedding rights, provenance and required notices before adoption. Modern DOS and IBM Plex Mono source references: https://www.dafont.com/modern-dos.font and https://github.com/IBM/plex. Prior package inspection reported Modern DOS CC0 1.0 and IBM Plex Mono SIL OFL 1.1 with bundled notices. Prototype v0.4 uses local TTF references, weight 400 and `font-display: swap`. Preserve original notices and verify production asset provenance before publication. No conversion is required for this baseline.

## 4. Layout and components

Center the screen within 70rem. Use normal document scrolling. The dashboard switches from two columns to one at 40rem, the entry summaries stack at 42rem and the hero stacks at 52rem. Check long labels, zoom and focus outlines near the curved edges.

| Component | Purpose and behavior |
|---|---|
| CRTScreen | Screen frame and independent decorative effects layer; wraps content without clipping or intercepting controls |
| StatusBar | Three decorative indicators and AUREL.OS version; no fake live status |
| ProfileHero | Inline desktop computer, name, role and two-line personal tagline |
| ModuleCard | Whole-card native link with number, title and subtitle. Keep hover and keyboard focus visible. |
| SectionHeader | Consistent heading and dashboard return link |
| TerminalPanel | Readable technical content, project summaries and diagrams |
| TerminalLog | Amber identifier, Modern DOS title, secondary description and disclosure triangle. Show expanded content inside a terminal panel. |
| FooterLinks | Verified GitHub, LinkedIn and contact destinations; accessible CRT toggle may sit nearby |

Dashboard labels and order:

| Title | Subtitle |
|---|---|
| 01 / PROFILE | About me |
| 02 / CAREER.LOG | Professional journey |
| 03 / QA_LAB | Testing & quality |
| 04 / HOMELAB | Infrastructure |
| 05 / LOCAL_AI | LLMs & RAG |
| 06 / DEV_WORKSHOP | Development & CI/CD |

These are conceptual components, not a framework decision. Use native links and buttons with accessible names; decorative status squares are not interactive controls. Maintain clear return paths and browser navigation.

## 5. CRT effects

Accepted prototype settings (not physical measurements):

| Effect | Preference | Approved prototype implementation mapping |
|---|---|---|
| Glow | 73% | Prototype formula: 12.17px blur, primary colour alpha 0.73; tune for legibility |
| Scanlines | 30% | Overlay opacity 0.30; repeating 1px dark line / 3px gap |
| Simulated pixel imperfections | 7 | Seven fixed 2px marks at opacity 0.65; avoid text and controls |
| Corner curvature | Enhanced v0.2 curvature | `clamp(38px,8vw,100px)`; recessed bezel, inset shadows and edge vignette; no geometric warping |
| Effects | Enabled by default | Accessible on/off control; no information loss when off |

Keep screen effects static and independent of pointer input. The cursor is the sole motion exception described below. When CRT is off, remove the overlays and glow. The footer toggle remembers the setting when storage is available. See [CRT behaviour](ARCHITECTURE.md#4-crt-rendering-and-accessibility) for fallback rules. Verify contrast with effects enabled.

## 6. Artwork and icons

Use one decorative inline SVG computer beside the name on desktop and above it on narrow screens. Keep the computer hidden from assistive technology. Only its cursor blinks, and only with CRT on and no reduced-motion preference. Keep all module cards and section headings text-only. Omit room illustrations and employer logos.

## 7. Visual acceptance and AI rules

For formal verification, review the implementation against UI-01, UI-02, UI-03, UX-01, UX-02, CNT-02, CNT-03, PERF-01 and ARCH-02. Confirm recognizable layout, readable Modern DOS headings, IBM Plex Mono body, six links, responsive behavior, visible keyboard focus, accessible contrast, usable effects-off mode, no distracting motion and no employer logos. Target applicable WCAG 2.2 AA criteria; detailed tests and performance budgets belong in TEST-PLAN.md. No conformance or test pass is claimed here.

AI-generated components must reuse this document's tokens, labels and patterns. Flag missing values rather than silently adding dependencies or inventing content. Keep visual code independent of deployment and production files. Detailed AI workflow belongs in AGENTS.md.

## 8. Visual acceptance and outstanding checks

The owner accepted the consolidated preview with the simplified computer and terminal log. PROFILE stays visible. The other five modules use independent disclosures, initially closed. Visual approval of the preview does not establish keyboard, responsive, contrast or performance results for the integrated site.

PORT-04.6 established the visual baseline. Use this specification for implementation alongside [the requirements](REQUIREMENTS.md).

## Revision history

- 0.1.0: Initial design system for visual prototyping.
- 0.2.0: Record approved v0.4 baseline, selected local font variants, enhanced curvature and seven decorative pixel imperfections; distinguish visual acceptance from pending engineering verification.
- 0.2.1 – Record adoption of the visual baseline and clarify the original TTF format.
- 0.3.0 – Record the simplified desktop computer, terminal log, responsive layout and CRT preference.
