# AUREL.OS | Design system

Version: 0.2.1  
Date: 2026-12-17  
Status: Approved visual baseline for implementation  
Task: PORT-04.6

## 1. Design intent

Deliberate visual imperfections. Uncompromising engineering quality.

The user-approved `index-v0.4.html` (2026-12-15) is the visual reference, superseding the earlier mockup and prototypes for visual implementation. Preserve the desktop status bar, pixel-art computer and profile hero, six-card grid (two columns by three rows), and footer. Use a classic DOS terminal aesthetic, not a bright arcade interface. The professional content must remain usable without terminal knowledge. Basis: PROJECT.md v0.1.0, REQUIREMENTS v0.2.0 (accepted in conversation), subsequent CRT and typography selections.

## 2. Design tokens

Approved palette:

| CSS token | Value | Role |
|---|---|---|
| `--color-background` | `#0A0B08` | Screen background |
| `--color-surface` | `#171A10` | Cards and content panels |
| `--color-primary` | `#E8FF32` | Main phosphor text and key icons |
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

Proposed desktop screen max width 1120px, centered with flexible outer margins. Use ordinary document scrolling; do not force a fixed-height monitor. Start with a two-column card grid; switch to one column when content no longer fits (initial breakpoint 640px). The hero may stack at narrow widths. No horizontal overflow or clipped labels. Avoid placing decorative effects over usable focus outlines.

| Component | Purpose and behavior |
|---|---|
| CRTScreen | Screen frame and independent decorative effects layer; wraps content without clipping or intercepting controls |
| StatusBar | Three decorative indicators and AUREL.OS version; no fake live status |
| ProfileHero | Pixel-art computer, name/title, reviewed professional description, ready prompt |
| ModuleCard | Whole-card native link with labeled monochrome outline icon, title and subtitle; visible hover/focus |
| SectionHeader | Consistent heading and dashboard return link |
| TerminalPanel | Readable technical content, project summaries and diagrams |
| PixelArtScene | Responsive illustration with appropriate alternative text or decorative semantics |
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

The mappings reflect the approved v0.4 appearance. The earlier 39% curvature and six-pixel settings are superseded. Preserve the appearance unless accessibility or later approved design changes require adjustments. Add restrained static vignette and noise if useful. Keep glow, scanlines, imperfections and curvature in an independent CSS layer. Prefer static effects; no flicker, flashing, continuous animation loop or heavy canvas/WebGL dependency. Respect reduced-motion preferences. Effects must not intercept pointer events or appear in accessibility output. Check contrast and readability with effects enabled, not just against base tokens. Reduce intensity if needed to meet accessibility requirements. Off mode removes decorative overlays and glow while preserving all functionality. The prototype toggle is in the footer and does not persist across reloads. Persistence remains an architecture decision.

## 6. Artwork and icons

Use original pixel-art computer and atmospheric Homelab Server Room inspired by the accepted dark green/black, amber-lit reference. No bright blue laboratory theme and no employer logos. Other scenes are optional future enhancements. Keep illustrations separate from live text and controls. Use crisp pixel scaling when appropriate, optimized assets with explicit dimensions, and avoid confidential infrastructure or customer details. Illustrations are conceptual, not proof of actual hardware configuration. Use consistent monochrome outline SVG icons with labels; document provenance and license for any third-party icons or assets.

## 7. Visual acceptance and AI rules

For formal verification, review the implementation against UI-01, UI-02, UI-03, UX-01, UX-02, CNT-02, CNT-03, PERF-01 and ARCH-02. Confirm recognizable layout, readable Modern DOS headings, IBM Plex Mono body, six links, responsive behavior, visible keyboard focus, accessible contrast, usable effects-off mode, no distracting motion and no employer logos. Target applicable WCAG 2.2 AA criteria; detailed tests and performance budgets belong in TEST-PLAN.md. No conformance or test pass is claimed here.

AI-generated components must reuse this document's tokens, labels and patterns. Flag missing values rather than silently adding dependencies or inventing content. Keep visual code independent of deployment and production files. Detailed AI workflow belongs in AGENTS.md.

## 8. Visual acceptance and outstanding checks

Visual acceptance: the user approved v0.2 curvature, v0.3 typography and v0.4 with seven pixel imperfections on 2026-12-15. This is design acceptance, not formal functional, responsive, accessibility or performance test evidence. The exact font loading in the user's browser was not independently inspected. Existing SVG artwork and module copy are preliminary; final content, asset provenance, LinkedIn and contact destinations remain pending. Prototype source review found stale document title (v0.3) and fallback notice in v0.4; correct during implementation rather than altering the accepted reference. Spacing and responsive settings remain implementation defaults subject to verification.

PORT-04.6 established the visual baseline. Use this specification for implementation alongside [the requirements](REQUIREMENTS.md).

## Revision history

- 0.1.0: Initial design system for visual prototyping.
- 0.2.0: Record approved v0.4 baseline, selected local font variants, enhanced curvature and seven decorative pixel imperfections; distinguish visual acceptance from pending engineering verification.
- 0.2.1 – Record adoption of the visual baseline and clarify the original TTF format.
