# PrivyDNS GitHub profile

This repository holds the public [organization profile](profile/README.md) and the PrivyDNS brand kit.

![PrivyDNS brand overview](assets/brand/brand-overview.png)

## Brand kit

- [Brand guide](assets/brand/README.md)
- [Avatar](assets/brand/avatar.png): 512 × 512
- [Social preview](assets/brand/social-preview.png): 1200 × 630
- [Profile banner](assets/brand/profile-banner.png): 2400 × 1260
- [Transport stamps](assets/brand/transports.png): 2400 × 560
- [Colors and wording](assets/brand/tokens.json)

## Change the artwork

You need `rsvg-convert` from librsvg.

```sh
python3 -m venv .venv
.venv/bin/pip install -r assets/brand/requirements.txt
.venv/bin/python assets/brand/build.py
```

Edit [tokens.json](assets/brand/tokens.json) to change colors or wording, and
[artwork.py](assets/brand/artwork.py) to change the drawings. The build writes
every image and its checksum.

## Check

```sh
python3 scripts/check.py
.venv/bin/python assets/brand/build.py --check
```

The first command checks image checksums, sizes, and local links with only
Python's standard library. The second draws everything again and compares it with
the committed files.

Before pushing, commit and run the first check in isolation. Keep the passing
receipt for that commit:

```sh
bellows verify --repository PrivyDNS/.github --profile native \
  --base origin/main --head HEAD --mode head
```

## Set the images on GitHub

Committing the images updates the profile page only. Upload these two by hand:

- `avatar.png` in the organization's settings, as its profile picture.
- `social-preview.png` in a repository's Settings → General → Social preview.
