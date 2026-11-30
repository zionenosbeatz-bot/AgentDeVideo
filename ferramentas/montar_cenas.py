"""Monta cenas.json alinhando cada frase do roteiro aos timestamps do Whisper."""
import sys
import json
import re
from pathlib import Path


def normalizar(texto: str) -> str:
    return re.sub(r"[^\w\s]", "", texto.lower()).strip()


def montar(roteiro_txt: str, palavras_json: str) -> str:
    frases = [f.strip() for f in Path(roteiro_txt).read_text(encoding="utf-8").splitlines() if f.strip()]
    palavras = json.loads(Path(palavras_json).read_text(encoding="utf-8"))

    cenas = []
    idx = 0  # posição atual na lista de palavras

    for num, frase in enumerate(frases, 1):
        tokens = normalizar(frase).split()
        melhor_inicio = idx
        melhor_fim = idx

        # deslizamento: procura onde a sequência de tokens aparece
        for i in range(idx, len(palavras)):
            correspondencia = 0
            for j, t in enumerate(tokens):
                if i + j >= len(palavras):
                    break
                if normalizar(palavras[i + j]["word"]) == t:
                    correspondencia += 1
            if correspondencia >= max(1, len(tokens) * 0.6):
                melhor_inicio = i
                melhor_fim = min(i + len(tokens) - 1, len(palavras) - 1)
                idx = melhor_fim + 1
                break

        t_ini = palavras[melhor_inicio]["start"] if melhor_inicio < len(palavras) else 0.0
        t_fim = palavras[melhor_fim]["end"] if melhor_fim < len(palavras) else t_ini + 3.0

        cenas.append({
            "id": num,
            "frase": frase,
            "inicio": round(t_ini, 3),
            "fim": round(t_fim, 3),
            "duracao": round(t_fim - t_ini, 3),
            "midia": None,
        })

    p = Path(palavras_json)
    saida = p.with_name(p.name.replace("_palavras.json", "_cenas.json"))
    saida.write_text(json.dumps(cenas, ensure_ascii=False, indent=2), encoding="utf-8")
    print(f"Salvo: {saida} ({len(cenas)} cenas)")
    return str(saida)


if __name__ == "__main__":
    if len(sys.argv) < 3:
        print("Uso: python montar_cenas.py <roteiro.txt> <palavras.json>")
        sys.exit(1)
    montar(sys.argv[1], sys.argv[2])
