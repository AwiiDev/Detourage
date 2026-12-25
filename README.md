---
title: Détourage photo — AwiiDev
emoji: 🖼️
colorFrom: purple
colorTo: gray
sdk: gradio
sdk_version: 6.34.0
app_file: app.py
pinned: false
license: other
short_description: Retirez le fond de vos photos en un clic. Gratuit.
---

# Détourage photo — AwiiDev

Retirez le fond de vos photos (produits, portraits, logos) en un clic : une photo ou un lot de 30.

![Détourage d'un portrait, fond transparent](screenshots/01-detourage.webp)

| Fond noir | Version mobile (arabe, mode sombre) |
|---|---|
| ![Fond noir](screenshots/02-fond-noir.webp) | ![Mobile](screenshots/04-mobile.webp) |

- Deux qualités : **Rapide** et **Précise**.
- Fond transparent, blanc, noir ou couleur au choix.
- Option « bords fins » pour les cheveux et la fourrure.
- Interface en français et en arabe (selon la langue du navigateur).

## Outil 100 % gratuit — non revendable

Vous pouvez l'utiliser librement, pour vos photos personnelles ou professionnelles.
Il est interdit de le revendre, ou de le proposer payant sous un autre nom.

## Lancer sur votre PC

```bash
python -m venv .venv
.venv\Scripts\activate        # Windows  (Linux/Mac : source .venv/bin/activate)
pip install -r requirements.txt
python app.py
```

Ouvrez ensuite http://127.0.0.1:7860. Au premier détourage, le modèle se télécharge
une seule fois : environ 5 Mo pour « Rapide », 170 Mo pour « Précise ».

## Licences

Construit sur [rembg](https://github.com/danielgatis/rembg) (MIT) et les modèles U²-Net et IS-Net (Apache 2.0).
Le détail est dans le dossier [LICENSES](LICENSES/README.md). La couche AwiiDev (interface, thème, textes) suit [LICENSE.md](LICENSE.md) : usage gratuit, revente interdite.

Photo de démonstration : portrait officiel de Grace Hopper, US Navy, domaine public.

## Contact

[awiidev.site](https://awiidev.site) · [Facebook](https://facebook.com/awiidev) · [GitHub](https://github.com/AwiiDev) · WhatsApp +213 660 90 51 35
