# PrivyDNS brand guide

![PrivyDNS brand overview](brand-overview.png)

## Idea

A DNS lookup should travel like a sealed letter. The brand draws that: a dark
envelope, closed with a wax seal that carries the PrivyDNS shield. The three
encrypted transports, DoH, DoT, and mTLS, are the stamps.

- **Promise:** Every lookup, sealed.
- **Description:** Encrypted DNS lookups for Python.

## The mark

The mark is the shield pressed into violet wax, on mint. Use `avatar.png` or
`avatar.svg`.

- Keep the mint background. GitHub shows the avatar on both white and black pages.
- Leave clear space of at least one eighth of the avatar's width around it.
- Don't recolor the wax, straighten its edge, or use the shield without it.

## Colors

| Name | Hex | Used for |
| :--- | :--- | :--- |
| Mint | `#6EF4E5` | Backgrounds |
| Night | `#17152F` | Text on mint and white, and the envelope |
| Violet | `#5B36D6` | The wax, and one stamp |
| Lilac | `#C3B2FF` | The shield on the wax |
| White | `#FFFFFF` | Text on violet and night, and stamp paper |

Mint leads. Keep violet for the seal and one other element at most, so the seal
stays the first thing people see. Don't set white text on mint, because it is too
faint to read. The other shades in `tokens.json` only add depth to the wax and
the envelope.

## Lettering

- **Young Serif** for headlines, the name, and stamp names.
- **Geist** for everything else.

All lettering in the images is drawn as outlines, so nobody needs the fonts
installed. Both fonts use the SIL Open Font License:
[Young Serif](fonts/YoungSerif-OFL.txt), [Geist](fonts/OFL.txt).

## Voice

Use plain, exact words, and say what the library does. PrivyDNS encrypts a lookup
on its way to the DNS server. That server still sees the name, so don't promise
anonymity or complete privacy. Don't claim speed or uptime either.

## Files

| File | Use |
| :--- | :--- |
| `avatar.png`, `avatar.svg` | The organization's picture |
| `social-preview.png`, `social-preview.svg` | Link previews |
| `profile-banner.png` | The top of the organization profile, at twice the size |
| `transports.png`, `transports.svg` | The stamps on the organization profile |
| `brand-overview.png`, `brand-overview.svg` | This guide |
| `tokens.json` | Colors and wording |
| `build.py`, `artwork.py`, `lettering.py` | The scripts that draw the images |

The `source/` and `icons/` folders hold artwork from the previous design. Current
images don't use them. The technology icons keep their
[license notice](icons/LICENSE.md).

To change or check the images, see the [repository README](../../README.md).
