"""Gera folha de contato (grade de miniaturas) para revisão visual das cenas."""
import sys
import json
import subprocess
import tempfile
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont


COLS = 4
THUMB_W = 400
THUMB_H = 225
PADDING = 10
FONT_SIZE = 18
BG_COLOR = (20, 20, 20)
TEXT_COLOR = (220, 220, 220)
PLACEHOLDER_COLOR = (60, 60, 60)


def miniatura(midia: str | None, w: int, h: int) -> Image.Image:
    img = Image.new("RGB", (w, h), PLACEHOLDER_COLOR)
    if not midia:
        return img

    p = Path(midia)
    if not p.exists():
        return img

    ext = p.suffix.lower()

    if ext in (".mp4", ".mkv", ".webm", ".mov"):
        with tempfile.NamedTemporaryFile(suffix=".jpg", delete=False) as tmp:
            tmp_path = tmp.name
        subprocess.run(
            ["ffmpeg", "-y", "-i", str(p), "-ss", "00:00:01", "-vframes", "1",
             "-vf", f"scale={w}:{h}:force_original_aspect_ratio=decrease,pad={w}:{h}:(ow-iw)/2:(oh-ih)/2",
             tmp_path],
            capture_output=True,
        )
        try:
            img = Image.open(tmp_path).convert("RGB")
            img = img.resize((w, h))
        except Exception:
            pass
        Path(tmp_path).unlink(missing_ok=True)
    else:
        try:
            img = Image.open(str(p)).convert("RGB")
            img.thumbnail((w, h))
            fundo = Image.new("RGB", (w, h), PLACEHOLDER_COLOR)
            off_x = (w - img.width) // 2
            off_y = (h - img.height) // 2
            fundo.paste(img, (off_x, off_y))
            img = fundo
        except Exception:
            pass

    return img


def gerar_folha(cenas_json: str) -> str:
    cenas = json.loads(Path(cenas_json).read_text(encoding="utf-8"))
    n = len(cenas)
    rows = (n + COLS - 1) // COLS

    total_w = COLS * (THUMB_W + PADDING) + PADDING
    label_h = FONT_SIZE + 8
    total_h = rows * (THUMB_H + label_h + PADDING) + PADDING

    canvas = Image.new("RGB", (total_w, total_h), BG_COLOR)
    draw = ImageDraw.Draw(canvas)

    try:
        font = ImageFont.truetype("arial.ttf", FONT_SIZE)
    except Exception:
        font = ImageFont.load_default()

    for i, cena in enumerate(cenas):
        col = i % COLS
        row = i // COLS
        x = PADDING + col * (THUMB_W + PADDING)
        y = PADDING + row * (THUMB_H + label_h + PADDING)

        thumb = miniatura(cena.get("midia"), THUMB_W, THUMB_H)
        canvas.paste(thumb, (x, y))

        label = f"#{cena['id']} | {cena['duracao']:.1f}s | {cena['frase'][:35]}"
        draw.text((x, y + THUMB_H + 2), label, fill=TEXT_COLOR, font=font)

    saida_dir = Path(cenas_json).parent.parent / "saida"
    saida_dir.mkdir(exist_ok=True)
    nome_base = Path(cenas_json).stem.replace("_cenas", "")
    saida = str(saida_dir / f"{nome_base}_folha.jpg")
    canvas.save(saida, "JPEG", quality=85)
    print(f"Salvo: {saida}")
    return saida


if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("Uso: python folha_contato.py <cenas.json>")
        sys.exit(1)
    gerar_folha(sys.argv[1])
