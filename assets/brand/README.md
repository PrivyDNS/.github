# PrivyDNS brand kit

![PrivyDNS nine-panel brand system](brand-overview.png)

## Idea and repository evidence

The encrypted query path. The Python resolver supports DoH, DoT, and configured mutual TLS. The social card presents these choices as a conceptual transport diagram; it does not imply that a query uses all transports at once.

Reviewed on 2026-11-29: [PrivyDNS public profile](https://github.com/PrivyDNS). The implementation remains private; this kit makes no public-release or security-certification claim.

## Identity

Keep the existing organization avatar unchanged, including its proportions and colors. The avatar is the identity mark and stays the only mark on the organization profile and social previews; a repository README may also show the simplified shield logo, drawn from the avatar's shield, beside its name. The illustration is a supporting visual, not a replacement logo. Leave at least one quarter of the avatar width as clear space. The profile uses a 40 px avatar; use 48 px or larger for standalone applications when possible. Do not redraw the logo from the generated illustration.

**Promise:** Resolve with confidence.

**Core idea:** A clear signal. A protected path.

**Audience:** For developers who depend on resolution.

## Color

| Role | Hex |
| :--- | :--- |
| background | `#17152F` |
| foreground | `#FFFFFF` |
| muted | `#6EF4E5` |
| rule | `#7755E8` |
| primary | `#6EF4E5` |
| surface | `#211E3D` |

Use foreground for main copy, muted for supporting copy, and primary for small highlights. Rules and surfaces separate areas; they are not text colors. The unchanged avatar and illustration may contain additional legacy or material colors. The palette is a layout system, not a requirement to recolor the logo.

## Typography and layout

Geist is the primary face. Use weight 550–600 for headings, 400–500 for supporting copy, and short uppercase labels for navigation or detail. Font source and its SIL Open Font License are retained in [fonts/](fonts/). Exports outline all lettering, so viewers need no installed fonts.

The preview is 1200 × 630, with a minimum 32 px copy safety margin. The overview is 1600 × 1120 with a 3 × 3 grid. Keep the organization name readable at thumbnail sizes and repeat the core palette across all applications. Use the SVG for resizing and the PNG for GitHub and sharing.

## Voice

Use calm technical language. Describe behavior precisely; avoid absolute privacy guarantees, speed claims, and unsupported availability promises.

## Visual direction

The encrypted query path. The Python resolver supports DoH, DoT, and configured mutual TLS. The social card presents these choices as a conceptual transport diagram; it does not imply that a query uses all transports at once. Keep the original logo and a clear typography hierarchy. The generated artwork retained in the overview is supplementary; the social preview is an authored SVG composition, not a product screenshot.

## Assets and provenance

- [Social preview](social-preview.png) and [outlined SVG](social-preview.svg).
- [Brand overview](brand-overview.png) and [outlined SVG](brand-overview.svg).
- [Existing avatar](avatar.png), preserved byte-for-byte from the previous kit.
- [Original generated artwork](source/hero.png), produced with the built-in image generation tool on 2026-11-29; [exact prompt](source/prompt.txt) retained for future art direction.
- [Tokens](tokens.json) hold the exact palette, copy, principles, and layout direction. [Build source](build.py) defines compositions.
- [Font license](fonts/OFL.txt) and [third-party technology icon notice](icons/LICENSE.md) are retained. Technology SVGs are supporting assets rather than the main preview composition.
- [Checksums](checksums.json) cover distributed images, artwork, prompt, tokens, fonts, and supporting icons.

Existing organization marks remain the property of their owners. Font and third-party icon licenses are retained; this kit does not grant rights to third-party marks.

## Rebuild and verify

From the repository root:

```sh
python3 -m venv .venv
.venv/bin/pip install -r assets/brand/requirements.txt
.venv/bin/python assets/brand/build.py
.venv/bin/python assets/brand/build.py --check
python3 scripts/check.py
```

Install `rsvg-convert` from librsvg for exports. Rendering uses the retained font and local sources; generation is not needed to rebuild. Keep the pinned fontTools version and compare exports with `--check` before publishing. The standard-library validator checks integrity and links; it does not replace the render check.

The organization profile references the PNG through an absolute raw GitHub URL so it resolves from the organization landing page. Committing a PNG does not set GitHub's repository-level social-preview metadata: upload `social-preview.png` in the repository's Settings → General → Social preview when that separate sharing image is needed. GitHub may cache previously rendered images.

The social preview includes a compact technology-logo strip drawn from the
repository stack in `tokens.json`. Keep the original icon sources and licenses;
the marks identify tooling and do not imply an endorsement.

The social card uses a precise, outlined SVG layout: a query and encrypted-transport diagram. The overview embeds this same card.
