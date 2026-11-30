"""Gera legenda ASS com destaque palavra a palavra (karaokê) ou SRT simples."""
import sys
import json
import argparse
from pathlib import Path


def segundos_para_ass(s: float) -> str:
    h = int(s // 3600)
    m = int((s % 3600) // 60)
    sec = s % 60
    return f"{h}:{m:02d}:{sec:05.2f}"


def gerar_ass(palavras: list, cenas: list, saida: str) -> None:
    linhas = [
        "[Script Info]",
        "ScriptType: v4.00+",
        "PlayResX: 1920",
        "PlayResY: 1080",
        "",
        "[V4+ Styles]",
        "Format: Name,Fontname,Fontsize,PrimaryColour,SecondaryColour,OutlineColour,BackColour,"
        "Bold,Italic,Underline,StrikeOut,ScaleX,ScaleY,Spacing,Angle,BorderStyle,Outline,"
        "Shadow,Alignment,MarginL,MarginR,MarginV,Encoding",
        "Style: Default,Montserrat,60,&H00FFFFFF,&H00FFFF00,&H00000000,&H80000000,"
        "-1,0,0,0,100,100,0,0,1,3,1,2,30,30,80,1",
        "",
        "[Events]",
        "Format: Layer,Start,End,Style,Name,MarginL,MarginR,MarginV,Effect,Text",
    ]

    # Mapeia palavra → timestamp
    idx_p = 0
    for cena in cenas:
        inicio_cena = cena["inicio"]
        fim_cena = cena["fim"]
        palavras_cena = []

        while idx_p < len(palavras) and palavras[idx_p]["start"] <= fim_cena:
            if palavras[idx_p]["end"] >= inicio_cena:
                palavras_cena.append(palavras[idx_p])
            idx_p += 1

        if not palavras_cena:
            linhas.append(
                f"Dialogue: 0,{segundos_para_ass(inicio_cena)},{segundos_para_ass(fim_cena)},"
                f"Default,,0,0,0,,{cena['frase']}"
            )
            continue

        # Texto com karaokê por palavra
        texto = ""
        for pw in palavras_cena:
            dur_ms = int((pw["end"] - pw["start"]) * 100)
            texto += f"{{\\kf{dur_ms}}}{pw['word']} "

        linhas.append(
            f"Dialogue: 0,{segundos_para_ass(inicio_cena)},{segundos_para_ass(fim_cena)},"
            f"Default,,0,0,0,,{texto.strip()}"
        )

    Path(saida).write_text("\n".join(linhas), encoding="utf-8")
    print(f"Salvo: {saida}")


def gerar_srt(cenas: list, saida: str) -> None:
    def ts(s: float) -> str:
        h, m = int(s // 3600), int((s % 3600) // 60)
        sec, ms = int(s % 60), int((s % 1) * 1000)
        return f"{h:02d}:{m:02d}:{sec:02d},{ms:03d}"

    linhas = []
    for i, c in enumerate(cenas, 1):
        linhas += [str(i), f"{ts(c['inicio'])} --> {ts(c['fim'])}", c["frase"], ""]

    Path(saida).write_text("\n".join(linhas), encoding="utf-8")
    print(f"Salvo: {saida}")


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("palavras_json")
    ap.add_argument("cenas_json")
    ap.add_argument("--formato", choices=["ass", "srt"], default="ass")
    args = ap.parse_args()

    palavras = json.loads(Path(args.palavras_json).read_text(encoding="utf-8"))
    cenas = json.loads(Path(args.cenas_json).read_text(encoding="utf-8"))

    base = Path(args.cenas_json).with_name(
        Path(args.cenas_json).stem.replace("_cenas", "")
    )
    saida_dir = base.parent.parent / "saida"
    saida_dir.mkdir(exist_ok=True)
    saida = str(saida_dir / (base.name + "." + args.formato))

    if args.formato == "ass":
        gerar_ass(palavras, cenas, saida)
    else:
        gerar_srt(cenas, saida)
