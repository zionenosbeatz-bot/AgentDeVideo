"""Gera imagem via Gemini (Google AI Studio) usando a API de geração de imagens."""
import os
import sys
from pathlib import Path
from dotenv import load_dotenv

load_dotenv(Path(__file__).parent.parent / ".env")

GEMINI_KEY = os.getenv("GEMINI_KEY", "")


def gerar(prompt: str, pasta: str, nome: str = "gemini_img") -> str | None:
    if not GEMINI_KEY:
        print("GEMINI_KEY não configurada no .env")
        return None

    import google.generativeai as genai
    from PIL import Image
    import io

    genai.configure(api_key=GEMINI_KEY)
    model = genai.ImageGenerationModel("imagen-3.0-generate-002")

    result = model.generate_images(
        prompt=prompt,
        number_of_images=1,
        aspect_ratio="16:9",
    )

    if not result.images:
        print("Nenhuma imagem gerada.")
        return None

    Path(pasta).mkdir(parents=True, exist_ok=True)
    dest = Path(pasta) / f"{nome}.jpg"
    img = Image.open(io.BytesIO(result.images[0]._pil_image.tobytes()))
    img.save(str(dest), "JPEG", quality=95)
    print(f"Salvo: {dest}")
    return str(dest)


if __name__ == "__main__":
    if len(sys.argv) < 3:
        print("Uso: python gerar_imagem.py <prompt> <pasta> [nome]")
        sys.exit(1)
    nome = sys.argv[3] if len(sys.argv) > 3 else "gemini_img"
    gerar(sys.argv[1], sys.argv[2], nome)
