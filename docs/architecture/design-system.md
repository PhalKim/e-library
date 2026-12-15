# Design system

The interface should feel like a well-kept reading room: calm, trustworthy, and focused on knowledge. The palette borrows from physical library materials instead of generic SaaS blues, and every text color pair meets WCAG 2.2 AA.

## Palette rationale

| Token | Hex | Why |
| --- | --- | --- |
| `--lib-primary` | `#1F4E5F` | Deep teal-blue, like library ink and cloth bindings. Calm and authoritative; white text on it reaches 9.1:1. |
| `--lib-primary-hover` / `-active` | `#183F4D` / `#12313C` | Darker steps of the same hue so state changes never rely on color shifts alone. |
| `--lib-secondary` | `#6B4E3D` | Bound leather. Used sparingly for secondary emphasis. |
| `--lib-accent` | `#B8862B` | Brass reading lamp. Decoration and the focus outline on dark navigation, never body text. |
| `--lib-accent-text` | `#7A5512` | The accent hue darkened for text use (6.7:1 on white). |
| `--lib-page-bg` | `#F6F3EC` | Warm paper. Softer than pure white for long sessions at a circulation desk. |
| `--lib-surface` | `#FFFFFF` | Cards, forms, and tables sit on clean white. |
| `--lib-sidebar` | `#15323C` | The darkest teal anchors navigation and frames the content. |
| `--lib-text` / `--lib-text-muted` | `#1F2A2E` / `#55636A` | Near-black with a teal cast; muted text still passes AA. |
| `--lib-border` / `--lib-border-strong` | `#D6CFC1` / `#8C8473` | Decorative dividers / form control outlines (3:1 for non-text contrast). |
| success, warning, danger, info | `#2D6A3E`, `#8A5A00`, `#A3312B`, `#1C5D8A` | Muted, earthy status colors that stay legible as text and as button fills. Each has a `-subtle` background. |
| disabled | `#E7E3DA` bg, `#7B858A` text | Visibly inactive. WCAG exempts disabled controls from contrast requirements. |

Typography uses system fonts only (no third-party font requests): a serif stack (Iowan Old Style, Palatino, Georgia) for headings and the brand, and the system sans-serif for body text and controls.

## Contrast checks (WCAG 2.2 AA)

Ratios computed with the WCAG relative luminance formula. Text needs 4.5:1; UI components and focus indicators need 3:1.

| Foreground | Background | Ratio | Required |
| --- | --- | --- | --- |
| text | page background | 13.26 | 4.5 |
| text | surface | 14.70 | 4.5 |
| muted text | page background | 5.61 | 4.5 |
| muted text | surface | 6.21 | 4.5 |
| white | primary | 9.08 | 4.5 |
| white | primary hover | 11.31 | 4.5 |
| white | primary active | 13.72 | 4.5 |
| white | secondary | 7.55 | 4.5 |
| primary (links) | page background | 8.19 | 4.5 |
| accent text | surface | 6.70 | 4.5 |
| sidebar text | sidebar | 11.45 | 4.5 |
| sidebar muted | sidebar | 7.17 | 4.5 |
| sidebar text | sidebar active | 7.45 | 4.5 |
| white | success / danger / info / warning | 6.48 / 6.93 / 7.04 / 5.93 | 4.5 |
| success / warning / danger / info | their subtle backgrounds | 5.56 / 5.24 / 5.67 / 5.92 | 4.5 |
| primary | primary subtle (role badge) | 7.68 | 4.5 |
| strong border (inputs) | surface | 3.71 | 3 |
| primary (focus outline on light areas) | page background / surface | 8.19 / 9.08 | 3 |
| accent (focus outline and active marker on the sidebar) | sidebar | 4.17 | 3 |

## Components

Tokens live in `static/css/tokens.css` and are mapped onto Bootstrap's `--bs-*` variables, so standard Bootstrap markup picks them up. `static/css/app.css` adds the app shell (fixed sidebar on large screens, off-canvas drawer below 992 px), buttons, forms, cards, badges, alerts, tables, toasts, empty states, and the sign-in and error pages.

Accessibility built in: a skip link, solid 3 px focus outlines (which also survive forced-colors mode), `aria-current` on the active nav item, labelled form fields with `aria-describedby` linking help and error text, toasts announced through live regions, and reduced motion respected.
