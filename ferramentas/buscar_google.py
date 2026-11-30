"""Busca imagens no Google Imagens via Playwright (headless)."""
import sys
import asyncio
from pathlib import Path
import httpx


async def buscar(termo: str, pasta: str, max_imgs: int = 3) -> list[str]:
    from playwright.async_api import async_playwright

    Path(pasta).mkdir(parents=True, exist_ok=True)
    resultados = []

    async with async_playwright() as p:
        browser = await p.chromium.launch(headless=True)
        page = await browser.new_page()
        await page.goto(f"https://www.google.com/search?tbm=isch&q={termo}&hl=pt-BR")
        await page.wait_for_timeout(2000)

        imgs = await page.query_selector_all("img[data-src], img[src^='http']")
        baixados = 0
        for img in imgs:
            if baixados >= max_imgs:
                break
            src = await img.get_attribute("data-src") or await img.get_attribute("src") or ""
            if not src.startswith("http") or "google" in src:
                continue
            try:
                async with httpx.AsyncClient(timeout=15) as client:
                    r = await client.get(src)
                if r.status_code == 200 and "image" in r.headers.get("content-type", ""):
                    ext = "jpg"
                    dest = Path(pasta) / f"google_{baixados}.{ext}"
                    dest.write_bytes(r.content)
                    resultados.append(str(dest))
                    baixados += 1
            except Exception:
                continue

        await browser.close()
    return resultados


if __name__ == "__main__":
    if len(sys.argv) < 3:
        print("Uso: python buscar_google.py <termo> <pasta>")
        sys.exit(1)
    achados = asyncio.run(buscar(sys.argv[1], sys.argv[2]))
    for f in achados:
        print(f)
