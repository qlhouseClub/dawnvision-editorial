# DawnVision Editorial Theme

Theme id: `dawnvision-editorial`  
Theme version: `0.1.0-preview.1`  
Release channel: Preview; experimental personal practice, not a stable production dependency  
Evidence date: `2026-08-04`  
Authority class: optional reference-derived theme; binding only when the user explicitly makes it binding

## 1. Design intent

For readers making sense of consequential information, make analysis feel decisive, authored, calm, and worth reading through a high-chroma editorial field, paper-like content surfaces, serif-led hierarchy, strict alignment, and slow atmospheric continuity, while avoiding technology-dashboard clichés, ornamental card grids, tiny display text, uncontrolled blue saturation, and decorative motion that competes with reading.

This is not a general blue skin. The identity comes from the relationship between saturated field and white paper, monumental editorial type and restrained utility structure, full-bleed chapters and disciplined inner axes.

## 2. Evidence and authority

### Primary shipped evidence

- Live site: `https://www.dawnvision.net/`, inspected on 2026-08-04 at `1280x720` and `390x844`
- A private reference implementation was reviewed to distinguish declared tokens, recurring behavior, contextual treatments, and shipped drift. The implementation and its local paths are not included in this public project.
- Public evidence is limited to observations that can be verified from the live site and the rendered proof in this repository.

### Evidence weights

| Weight | Evidence | How to use it |
|---|---|---|
| A — governing | Declared tokens, repeated live cross-page behavior, explicit brand intent | May define the theme grammar |
| B — strong recurring | Repeated component values and consistent composition across signature and ordinary pages | May become a bounded semantic rule |
| C — contextual | A page-specific treatment that supports a local story | Use only when the new project has the same role |
| D — drift | Raw near-token values, accessibility failures, mobile overflow, one-off patches, conflicting legacy aliases | Record and reject; never promote into the theme |

### Observed facts

- The dominant brand field resolves to `#002FA7`; paper is `#FFFFFF`; structural ink is `#0A0A0A`.
- Source Serif 4 with Noto Serif SC fallback carries body, display, masthead, navigation, and most utility labels. Noto Sans SC exists but is rarely used in the shipped interface.
- The desktop homepage uses one paper-white editorial specimen at roughly 70% content width, followed by an oversized black-weight italic proclamation on the blue field.
- At `1280px`, the homepage uses a `64px` horizontal inset. At `390px`, the repeated page inset is `20px`.
- The article listing alternates one full-bleed blue editorial chapter with a white ordinary-reading field. Its ordinary cards are rule-based, square, and largely free of shadow.
- Desktop article grids use two columns; mobile recomposes to one column.
- Labels use uppercase or compact bilingual notation, high tracking, and low visual mass.
- Decorative depth comes from a small family of blurred blue masses moving over roughly 25–35 seconds. They remain behind content and stop under reduced motion.
- The inner navigation uses a translucent white surface and blur, but glass is a localized navigation behavior rather than the global material system.

### Rejected shipped drift

- The live article-list page measured `733px` document width at a `390px` viewport because the numeric pagination strip extended beyond the page. The theme requires wrapping or a locally bounded horizontal scroller with safe start/end padding.
- Several `9px` labels are visible in the shipped source. The reusable theme raises the functional label floor to `11px`; smaller type is permitted only for nonessential print-like micro-detail that is not required to understand or operate the interface.
- Raw hover blues such as `#002580`, `#002480`, and repeated inline colors are consolidated into semantic aliases rather than copied as independent tokens.
- The design document proposed a warm accent, but the shipped system does not use it as a stable cross-page mechanism. This theme therefore has no default warm accent.
- Legacy aliases are implementation compatibility, not theme vocabulary.

## 3. Aesthetic thesis

### Thesis

An intelligence publication can feel contemporary without looking like software infrastructure. Saturated blue creates an unmistakable field; white editorial planes establish evidence and reading; serif typography makes time and authorship visible; strict square geometry prevents the atmosphere from becoming decorative softness.

### Anti-thesis

- Not a neon-on-dark technology interface
- Not a rounded SaaS card dashboard
- Not a glassmorphism theme
- Not a blue gradient skin
- Not newspaper nostalgia or faux print texture
- Not an excuse to place every label in uppercase microtype

### Signature moves

1. **Field and paper:** one dominant Klein-blue field contains or precedes a white reading specimen.
2. **Editorial scale break:** one italic, high-weight serif statement creates a strong scale jump after or beside a restrained utility block.
3. **Full-bleed chapter:** a saturated chapter surface spans the viewport while its content remains on the same inner alignment axis as the white sections.
4. **Tracked evidence label:** small, high-tracking labels identify issue, category, source, or time without becoming pills.
5. **Slow chromatic depth:** a few blurred same-family blue masses create depth; no rainbow gradient and no constant foreground animation.

### Deliberate restraint

- Routine content blocks are mostly flat, white, square, and separated by rules or spacing.
- Shadows are reserved for overlays, floating utilities, or temporary system feedback.
- Radius is not a brand motif. Structural surfaces use `0`; compact controls may use `2–6px`.
- One blue family owns brand emphasis. Status colors remain semantic and must not be replaced with brand blue.
- Long-form text sits on a quiet paper surface without decorative texture behind it.

## 4. Palette topology

Use color by proportion and role:

| Role | Default | Typical proportion | Usage |
|---|---|---:|---|
| Dominant field | `brand.field` | 45–70% of a signature moment | Hero, chapter, major editorial emphasis |
| Paper | `surface.paper` | 25–50% | Reading, forms, ordinary product states |
| Structural ink | `text.primary` | Small but persistent | Titles, copy, rules, hierarchy |
| On-field text | `text.onBrand` family | Small | White hierarchy on blue |
| Support blue | `brand.deep`, `brand.bright`, ambient blue alphas | Decorative and state-bounded | Hover, depth, ambient forms |
| Surprise | none by default | 0% | Add only from the project's own brand or semantic needs |

Rules:

- Never place the brand blue on a near-black page as the default theme; the original system deliberately uses white and blue fields rather than a dark mode.
- Do not use brand blue for success, warning, destructive, or categorical data unless the project semantics explicitly assign it.
- Use luminance, spacing, rules, and shape boundaries to separate similar blue values.
- Decorative blue masses may exceed the viewport only when clipped by their owning decorative container.
- Critical copy on blue uses the approved on-brand hierarchy and contrast testing. Low-opacity white is for secondary or decorative text only.
- Meaningful supporting copy may not use the decorative `onBrandFaint` role. If a sentence contributes to comprehension, use `onBrandSecondary` or a higher-contrast role.

## 5. Typography grammar

### Roles

- **Display and editorial title:** Source Serif 4, Noto Serif SC fallback; 700–900; italic only for authored emphasis.
- **Reading:** Source Serif 4, Noto Serif SC fallback; 400–600; comfortable measure and `1.65–1.75` leading.
- **Branded utility label:** the serif display stack may remain for masthead, issue, category, and navigation labels when tracking and size remain readable.
- **Instrumental UI:** use Noto Sans SC or the project-approved sans for form fields, dense filters, tabular controls, and error recovery. This is an accessibility refinement of the shipped language, not a new visual axis.

Functional controls must be deliberately authored even when native semantics are retained. Give fields visible labels when context is not self-evident, remove user-agent ornament only when it is replaced with a project-consistent SVG affordance, and verify default, hover, focus-visible, disabled, and selected states. A themed page with untouched browser-default controls is incomplete.

### Hierarchy

| Role | Responsive intent | Weight | Leading | Tracking |
|---|---|---:|---:|---:|
| Masthead/display | `clamp(2.65rem, 6.5vw, 5.1rem)` | 900 | `0.95` | `-0.02em` |
| Chapter title | `clamp(2rem, 4.2vw, 3.4rem)` | 900 | `1.0` | `-0.025em` |
| Page title | `clamp(1.75rem, 3vw, 2.85rem)` | 700–900 | `1.12` | `-0.015em` |
| Card title | `clamp(1.15rem, 1.6vw, 1.4rem)` | 700 | `1.3` | `-0.01em` |
| Body | `1.0625rem` default | 400 | `1.7` | normal |
| Deck/intro | `clamp(1rem, 1.2vw, 1.125rem)` | 400 | `1.65` | normal |
| Label/meta | `0.6875–0.75rem` | 600–700 | `1.4` | `0.12–0.22em` |

Do not imitate the theme by italicizing every heading. Italic is a controlled authored voice used for one major statement, selected decks, or a focal chapter title.

## 6. Layout grammar

### Shared axes

- Wide shell: up to `1200px`
- Editorial content: up to `1080px`
- Reading measure: up to `720px`
- Desktop gutter: `clamp(24px, 5vw, 64px)`
- Mobile major-region inset: `20px`
- Spacing uses the published 4px-derived token set. Do not introduce near-values to tune one screenshot.

### Focal models

- Signature landing state: broad chromatic field, white paper specimen, oversized editorial statement.
- Editorial chapter: full-bleed blue region, one dominant title, one constrained article lead, one small evidence/action row.
- Ordinary index: white field, full-width section label or rule, one featured item, two-column editorial list that becomes one column on mobile.
- Reading state: blue or white title chapter followed by a quiet `720px` paper column.

### Negative space

Negative space separates editorial chapters and controls reading tempo. It must not become a generic empty hero. Every large void must isolate the specimen, slow the reader before the statement, or distinguish the expressive shell from the utility core.

### Edge behavior

- Full-bleed fields and decorative ambient shapes may touch the viewport.
- Text, SVG icons, controls, focus rings, brand marks, and meaningful media stay within the page or region safe inset.
- A white paper specimen may be asymmetric but may not collide with the viewport.
- Pagination wraps or scrolls inside a bounded region; the document itself must not overflow horizontally.
- Component interiors have their own safe areas. Select text, placeholder/default value, SVG affordance, and focus indicator must not visually touch the field boundary.
- Size a desktop select from its localized default/placeholder and longest built-in option, plus approved left content inset, icon gap, icon width, and right inset. On small screens, constrain that intrinsic width to the available region and recompose or wrap the group; never clip the value or shrink its internal safe area.

## 7. Shape, icon, and material grammar

- Structural surfaces: square, no shadow, rule-led.
- Compact controls: `2px`, `4px`, or `6px` radius when it improves touch or grouping.
- Circular shape is reserved for a singular floating utility or ambient decoration, not for all buttons or badges.
- Icons use one SVG family with `24x24` viewBox, outline construction, round line caps and joins, and a consistent `2px` stroke unless the project system specifies otherwise.
- Native control affordances must not leak a second icon grammar. When a select arrow or equivalent user-agent mark conflicts with the project, replace it with the approved SVG family while preserving the native control and keyboard behavior.
- Do not use emoji as interface or decorative symbols.
- Glass behavior is allowed only for a sticky navigation or overlay that needs continuity with content behind it. It is not a page-wide surface treatment.

## 8. Motion and interaction

### Motion roles

- `150ms`: hover, focus, and compact state feedback
- `250ms`: component state transition
- `400ms`: banner, overlay, or chapter reveal
- `24–32s`: ambient background drift with small translation and scale change

Rules:

- Ambient motion stays behind content, uses the blue family, and never changes reading geometry.
- Foreground interaction uses direct transitions, not float or bounce.
- Preserve object identity across open/close and selected/detail transitions.
- Stop ambient motion and reduce all nonessential transitions under `prefers-reduced-motion: reduce`.
- Hover effects have focus-visible and touch equivalents where relevant.

## 9. Responsive composition

At mobile widths:

- Recompose multi-column editorial lists into one column.
- Keep a `20px` page/major-region inset and at least `16px` compact-control inset unless the project system specifies more.
- Reduce display type through `clamp()` while preserving the scale jump; do not simply shrink the desktop screenshot.
- Allow the white specimen to become full content width inside the safe area.
- Keep navigation labels complete. Use a second row, bounded horizontal navigation, or a menu according to task priority; never reveal half a label.
- Preserve the blue-field/white-paper relationship without forcing every section to alternate color.
- Verify `320px`, the target mobile width, and the widths immediately around material breakpoints.

## 10. Theme token and asset map

- Semantic and primitive tokens: `src/tokens.json`
- CSS custom properties: `src/tokens.css`
- Reusable theme classes and component grammar: `src/theme.css`
- Representative signature and ordinary state: `preview/index.html`

Use the assets as a translation aid. In an existing project, map the semantic roles to its approved tokens instead of importing a second token system.

## 11. Agent application checklist

- Theme fit and authority are recorded.
- The output keeps the field/paper relationship, editorial scale break, shared alignment axis, and rule-led ordinary state.
- Brand blue is not used as a universal status color.
- No dark-neon technology default, rounded card mosaic, or all-surface glass treatment has appeared.
- Functional text is at least `11px`; reading text and line measure remain comfortable.
- Serif emphasis and italic are controlled rather than universal.
- SVG icons share one grammar; no emoji decoration is present.
- Buttons and fields use explicit semantic foreground/background pairs; inherited link color and user-agent control styling have been audited.
- Select width accounts for its localized default/placeholder and built-in option content; text and SVG affordance retain approved internal insets at every supported width.
- Ordinary controls have visible grouping, deliberate spacing, and complete default, hover, focus-visible, disabled, and selected-state rules rather than appearing as unthemed browser defaults.
- Decorative ambient layers are clipped, pointer-inert, and reduced-motion safe.
- Desktop and mobile retain safe insets; the document has no horizontal overflow.
- A signature state and an ordinary utility state have both been rendered and reviewed.

## 12. Validation record

The representative preview was opened and visually inspected on 2026-08-04 in a browser at `1280x800`, `900x900`, `390x844`, and `320x700`.

| Viewport | Document width | Minimum measured non-decorative viewport gap | Result |
|---|---:|---:|---|
| `1280x800` | `1280px` | `64px` | pass |
| `900x900` | `900px` | `45px` | pass |
| `390x844` | `390px` | `20px` | pass |
| `320x700` | `320px` | `20px` | pass after narrow-navigation grid correction |

No protected heading, paragraph, link, button, select, or functional SVG crossed the viewport. The signature and ordinary states were visually inspected at desktop and mobile sizes. The standalone bundled boundary script could not resolve its Playwright package in this checkout, so the documented browser-based geometry fallback was used; partial-glyph and optical review remained manual.

### Component safe-area regression — theme `0.1.0-preview.1`

The button foreground now resolves explicitly to white on brand blue instead of inheriting the paper surface link color. The meaningful blue-field tagline uses the higher-contrast `onBrandSecondary` role. Native select semantics remain intact while the user-agent arrow is replaced by the theme SVG grammar.

| Viewport | Select widths | Value start inset | Reserved trailing area | SVG edge inset | Result |
|---|---:|---:|---:|---:|---|
| `1280x800` | `194px`, `176px` content-driven | `16px` | `48px` | `16px` | pass |
| `390x844` | `335px`, `335px` container-bound | `16px` | `48px` | `16px` | pass |
| `320x700` | `265px`, `265px` container-bound | `16px` | `48px` | `16px` | pass |

At desktop, the two controls resolve to different intrinsic widths from their built-in option content. At narrow widths, both recompose to the available region while preserving a `20px` page inset and the same internal content and icon safe areas. Native selection was exercised through both controls and the visible values updated successfully.
