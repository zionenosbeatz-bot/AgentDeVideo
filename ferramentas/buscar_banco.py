"""Busca imagens/vídeos nos bancos Pixabay e Pexels."""
import os
import sys
import requests
from pathlib import Path
from dotenv import load_dotenv

load_dotenv(Path(__file__).parent.parent / ".env")

PIXABAY_KEY = os.getenv("PIXABAY_KEY", "")
PEXELS_KEY = os.getenv("PEXELS_KEY", "")


def _baixar(url: str, destino: Path) -> bool:
    r = requests.get(url, timeout=30, stream=True)
    if r.status_code == 200:
        destino.write_bytes(r.content)
        return True
    return False


def pixabay(termo: str, pasta: str, tipo: str = "photo") -> str | None:
    if not PIXABAY_KEY:
        return None
    url = "https://pixabay.com/api/"
    if tipo == "video":
        url = "https://pixabay.com/api/videos/"
    r = requests.get(url, params={
        "key": PIXABAY_KEY, "q": termo, "per_page": 5,
        "image_type": tipo, "safesearch": "true", "lang": "pt",
    }, timeout=15)
    hits = r.json().get("hits", [])
    for hit in hits:
        link = hit.get("largeImageURL") or hit.get("videos", {}).get("medium", {}).get("url")
        if not link:
            continue
        ext = "jpg" if tipo == "photo" else "mp4"
        dest = Path(pasta) / f"pixabay_{hit['id']}.{ext}"
        if _baixar(link, dest):
            return str(dest)
    return None


def pexels(termo: str, pasta: str, tipo: str = "photo") -> str | None:
    if not PEXELS_KEY:
        return None
    endpoint = "https://api.pexels.com/v1/search" if tipo == "photo" else "https://api.pexels.com/videos/search"
    r = requests.get(endpoint, headers={"Authorization": PEXELS_KEY},
                     params={"query": termo, "per_page": 5, "locale": "pt-BR"}, timeout=15)
    items = r.json().get("photos" if tipo == "photo" else "videos", [])
    for item in items:
        if tipo == "photo":
            link = item["src"]["large2x"]
            ext = "jpg"
        else:
            files = item.get("video_files", [])
            hd = next((f for f in files if f.get("quality") == "hd"), files[0] if files else None)
            if not hd:
                continue
            link = hd["link"]
            ext = "mp4"
        dest = Path(pasta) / f"pexels_{item['id']}.{ext}"
        if _baixar(link, dest):
            return str(dest)
    return None


if __name__ == "__main__":
    if len(sys.argv) < 3:
        print("Uso: python buscar_banco.py <termo> <pasta> [photo|video]")
        sys.exit(1)
    tipo = sys.argv[3] if len(sys.argv) > 3 else "photo"
    resultado = pixabay(sys.argv[1], sys.argv[2], tipo) or pexels(sys.argv[1], sys.argv[2], tipo)
    print(resultado or "Nenhum resultado encontrado.")
