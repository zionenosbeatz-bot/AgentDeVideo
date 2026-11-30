"""Baixa um trecho de vídeo do YouTube usando yt-dlp."""
import sys
import subprocess
from pathlib import Path


def baixar(url: str, pasta: str, inicio: str = "00:00:00", duracao: str = "30",
           max_height: int = 1080) -> str | None:
    Path(pasta).mkdir(parents=True, exist_ok=True)
    saida = str(Path(pasta) / "%(id)s_%(title).40s.%(ext)s")

    cmd = [
        "yt-dlp",
        "--format", f"bestvideo[height<={max_height}]+bestaudio/best[height<={max_height}]",
        "--merge-output-format", "mp4",
        "--download-sections", f"*{inicio}-{float(inicio.replace(':','')[:2])*3600 + float(inicio[3:5])*60 + float(inicio[6:]) + float(duracao):.0f}" if ":" in inicio else f"*{inicio}-{float(inicio)+float(duracao):.0f}",
        "--no-playlist",
        "-o", saida,
        url,
    ]
    result = subprocess.run(cmd, capture_output=True, text=True)
    if result.returncode != 0:
        print(result.stderr[-500:])
        return None

    arquivos = list(Path(pasta).glob("*.mp4"))
    if arquivos:
        return str(max(arquivos, key=lambda f: f.stat().st_mtime))
    return None


if __name__ == "__main__":
    if len(sys.argv) < 3:
        print("Uso: python buscar_youtube.py <url> <pasta> [inicio_seg] [duracao_seg] [max_height]")
        sys.exit(1)
    inicio = sys.argv[3] if len(sys.argv) > 3 else "0"
    duracao = sys.argv[4] if len(sys.argv) > 4 else "30"
    altura = int(sys.argv[5]) if len(sys.argv) > 5 else 1080
    r = baixar(sys.argv[1], sys.argv[2], inicio, duracao, altura)
    print(r or "Falhou.")
