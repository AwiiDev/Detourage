"""AwiiDev · Détourage photo — retire le fond d'une image en un clic.

Basé sur rembg (MIT, Daniel Gatis). Outil gratuit, non revendable.
"""
from __future__ import annotations

import sys
import tempfile
import zipfile
from functools import lru_cache
from pathlib import Path

HERE = Path(__file__).resolve().parent
for p in (HERE, HERE.parent / "kit"):
    if (p / "awiidev_kit.py").exists():
        sys.path.insert(0, str(p))
        break

import gradio as gr  # noqa: E402
from PIL import Image, ImageOps  # noqa: E402
from rembg import new_session, remove  # noqa: E402

import awiidev_kit as kit  # noqa: E402

SOURCE_URL = "https://github.com/AwiiDev/awiidev-detourage"
MAX_SIDE = 3000
MODELS = {"Rapide": "u2netp", "Précise": "isnet-general-use"}
BACKGROUNDS = ["Transparent", "Blanc", "Noir", "Couleur au choix"]

i18n = gr.I18n(
    fr={
        "tab_one": "Une photo", "tab_many": "Plusieurs photos",
        "in": "Votre photo", "out": "Résultat (PNG)",
        "quality": "Qualité", "bg": "Fond", "color": "Couleur du fond",
        "fine": "Bords fins (cheveux, fourrure) — plus lent",
        "run": "Retirer le fond", "files": "Vos photos (JPG, PNG, WEBP)",
        "run_many": "Tout détourer", "zip": "Archive ZIP des résultats",
    },
    ar={
        "tab_one": "صورة واحدة", "tab_many": "عدة صور",
        "in": "صورتك", "out": "النتيجة (PNG)",
        "quality": "الجودة", "bg": "الخلفية", "color": "لون الخلفية",
        "fine": "حواف دقيقة (شعر، فرو) — أبطأ",
        "run": "إزالة الخلفية", "files": "صورك (JPG، PNG، WEBP)",
        "run_many": "معالجة الكل", "zip": "ملف ZIP للنتائج",
    },
)


@lru_cache(maxsize=2)
def session(name: str):
    return new_session(name)


def _hex_to_rgba(value: str) -> tuple[int, int, int, int]:
    v = (value or "#FFFFFF").strip()
    if v.startswith("rgb"):
        nums = [int(float(x)) for x in v[v.index("(") + 1 : v.index(")")].split(",")[:3]]
        return nums[0], nums[1], nums[2], 255
    v = v.lstrip("#")
    if len(v) == 3:
        v = "".join(c * 2 for c in v)
    return int(v[0:2], 16), int(v[2:4], 16), int(v[4:6], 16), 255


def _bg(choice: str, color: str):
    return {
        "Transparent": None,
        "Blanc": (255, 255, 255, 255),
        "Noir": (0, 0, 0, 255),
    }.get(choice, _hex_to_rgba(color) if choice == "Couleur au choix" else None)


def cut(img: Image.Image, quality: str, bg: str, color: str, fine: bool) -> Image.Image:
    img = ImageOps.exif_transpose(img).convert("RGB")
    img.thumbnail((MAX_SIDE, MAX_SIDE))
    return remove(
        img,
        session=session(MODELS.get(quality, "u2netp")),
        bgcolor=_bg(bg, color),
        alpha_matting=fine,
        alpha_matting_foreground_threshold=240,
        alpha_matting_background_threshold=10,
        alpha_matting_erode_size=10,
    )


def run_one(img, quality, bg, color, fine):
    if img is None:
        raise gr.Error("Ajoutez d'abord une photo.")
    return cut(img, quality, bg, color, fine)


def run_many(files, quality, bg, color, fine, progress=gr.Progress()):
    if not files:
        raise gr.Error("Ajoutez au moins une photo.")
    if len(files) > 30:
        raise gr.Error("30 photos maximum à la fois.")
    out = Path(tempfile.mkdtemp(prefix="awii-")) / "detourage-awiidev.zip"
    with zipfile.ZipFile(out, "w", zipfile.ZIP_DEFLATED) as z:
        for f in progress.tqdm(files, desc="Détourage"):
            path = Path(f if isinstance(f, str) else f.name)
            try:
                res = cut(Image.open(path), quality, bg, color, fine)
            except Exception:  # image illisible : on passe à la suivante
                continue
            tmp = out.parent / f"{path.stem}-detoure.png"
            res.save(tmp)
            z.write(tmp, tmp.name)
    return str(out)


def toggle_color(bg):
    return gr.update(visible=bg == "Couleur au choix")


with gr.Blocks(title="Détourage photo — AwiiDev") as demo:
    gr.HTML(kit.header(), elem_classes="aw-html")
    gr.HTML(
        elem_classes="aw-html",
        value=kit.hero(
            "Outil gratuit",
            "Détourage photo, en un clic.",
            "Retirez le fond de vos photos produits, portraits ou logos. "
            "Le traitement se fait sur le serveur de l'outil : vos images ne sont ni gardées ni partagées.",
            "أزل خلفية صورك بنقرة واحدة: صور المنتجات، الصور الشخصية أو الشعارات.",
            pill="free",
        )
    )

    with gr.Row(equal_height=False):
        with gr.Column(scale=1, min_width=260):
            quality = gr.Radio(list(MODELS), value="Précise", label=i18n("quality"))
            bg = gr.Radio(BACKGROUNDS, value="Transparent", label=i18n("bg"))
            color = gr.ColorPicker(value="#F3EEE4", label=i18n("color"), visible=False)
            fine = gr.Checkbox(value=False, label=i18n("fine"))
        with gr.Column(scale=3):
            with gr.Tabs():
                with gr.Tab(i18n("tab_one")):
                    with gr.Row():
                        src = gr.Image(type="pil", label=i18n("in"), sources=["upload", "clipboard"], height=440)
                        dst = gr.Image(type="pil", format="png", label=i18n("out"), height=440, interactive=False)
                    go = gr.Button(i18n("run"), variant="primary", size="lg")
                with gr.Tab(i18n("tab_many")):
                    files = gr.File(file_count="multiple", file_types=["image"], label=i18n("files"))
                    go_many = gr.Button(i18n("run_many"), variant="primary", size="lg")
                    zip_out = gr.File(label=i18n("zip"), interactive=False)

    gr.HTML(kit.free_notice(SOURCE_URL), elem_classes="aw-html")
    gr.HTML(
        elem_classes="aw-html",
        value=kit.footer(
            [
                ("rembg", "MIT", "https://github.com/danielgatis/rembg"),
                ("U²-Net", "Apache 2.0", "https://github.com/xuebinqin/U-2-Net"),
                ("IS-Net (DIS)", "Apache 2.0", "https://github.com/xuebinqin/DIS"),
                ("Gradio", "Apache 2.0", "https://github.com/gradio-app/gradio"),
            ]
        )
    )

    bg.change(toggle_color, bg, color)
    opts = [quality, bg, color, fine]
    go.click(run_one, [src, *opts], dst, concurrency_limit=2)
    go_many.click(run_many, [files, *opts], zip_out, concurrency_limit=1)


if __name__ == "__main__":
    kit.launch(demo, i18n=i18n)
