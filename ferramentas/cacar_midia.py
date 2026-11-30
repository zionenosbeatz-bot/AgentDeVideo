"""Orquestrador: escolhe a melhor fonte de mídia para uma frase."""
import sys
import os
from pathlib import Path
from dotenv import load_dotenv

load_dotenv(Path(__file__).parent.parent / ".env")


def cacar(frase: str, pasta: str, tipo: str = "photo") -> str | None:
    from ferramentas.buscar_banco import pixabay, pexels
    from ferramentas.buscar_google import buscar as buscar_google
    from ferramentas.gerar_imagem import gerar

    Path(pasta).mkdir(parents=True, exist_ok=True)

    # 1. Pixabay
    r = pixabay(frase, pasta, tipo)
    if r:
        print(f"[Pixabay] {r}")
        return r

    # 2. Pexels
    r = pexels(frase, pasta, tipo)
    if r:
        print(f"[Pexels] {r}")
        return r

    # 3. Google Imagens (apenas para fotos)
    if tipo == "photo":
        import asyncio
        imgs = asyncio.run(buscar_google(frase, pasta, max_imgs=1))
        if imgs:
            print(f"[Google] {imgs[0]}")
            return imgs[0]

    # 4. Gemini (geração — último recurso)
    r = gerar(f"Fotografia profissional: {frase}, estilo documental, sem texto", pasta)
    if r:
        print(f"[Gemini] {r}")
        return r

    print(f"Nenhuma mídia encontrada para: {frase}")
    return None


if __name__ == "__main__":
    if len(sys.argv) < 3:
        print("Uso: python cacar_midia.py <frase> <pasta> [photo|video]")
        sys.exit(1)
    tipo = sys.argv[3] if len(sys.argv) > 3 else "photo"

    # Adiciona diretório raiz ao path para imports relativos funcionarem
    sys.path.insert(0, str(Path(__file__).parent.parent))
    r = cacar(sys.argv[1], sys.argv[2], tipo)
    print(r or "Sem resultado.")
