---
title: Background Remover — AwiiDev
emoji: 🖼️
colorFrom: purple
colorTo: gray
sdk: gradio
sdk_version: 6.34.0
app_file: app.py
pinned: false
license: other
short_description: Remove the background from your photos in one click. Free.
---

# Background Remover — AwiiDev

Remove the background from your photos (products, portraits, logos) in one click, one photo or a batch of 30.

![A portrait with its background removed](screenshots/01-detourage.webp)

| Black background | Mobile (Arabic, dark mode) |
|---|---|
| ![Black background](screenshots/02-fond-noir.webp) | ![Mobile](screenshots/04-mobile.webp) |

- Two quality levels: **Fast** and **Precise**.
- Transparent, white, black or any custom background colour.
- A "fine edges" option for hair and fur.
- Interface in French and Arabic, following your browser language.

## 100% free, not for resale

You can use it freely for personal or professional photos.
You may not resell it, or offer it as a paid product under another name.

## Run it on your computer

```bash
python -m venv .venv
.venv\Scripts\activate        # Windows  (Linux/macOS: source .venv/bin/activate)
pip install -r requirements.txt
python app.py
```

Then open http://127.0.0.1:7860. The model downloads once, the first time you remove a background:
about 5 MB for Fast and 170 MB for Precise.

## Licences

Built on [rembg](https://github.com/danielgatis/rembg) (MIT) and the U²-Net and IS-Net models (Apache 2.0).
Details are in the [LICENSES](LICENSES/README.md) folder. The AwiiDev layer (interface, theme, texts) follows [LICENSE.md](LICENSE.md): free to use, resale forbidden.

Demo photo: official portrait of Grace Hopper, US Navy, public domain.

## Contact

[awiidev.site](https://awiidev.site) · [Facebook](https://facebook.com/awiidev) · [GitHub](https://github.com/AwiiDev) · WhatsApp +213 660 90 51 35
