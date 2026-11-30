"""Transcreve áudio com faster-whisper e gera palavras.json com timestamps por palavra."""
import sys
import json
from pathlib import Path


def transcrever(audio: str, modelo: str = "base", idioma: str = "pt") -> str:
    from faster_whisper import WhisperModel

    p = Path(audio)
    saida = p.with_name(p.stem + "_palavras.json")

    model = WhisperModel(modelo, device="cpu", compute_type="int8")
    segments, _ = model.transcribe(str(p), language=idioma, word_timestamps=True)

    palavras = []
    for seg in segments:
        if seg.words:
            for w in seg.words:
                palavras.append({
                    "word": w.word.strip(),
                    "start": round(w.start, 3),
                    "end": round(w.end, 3),
                })

    saida.write_text(json.dumps(palavras, ensure_ascii=False, indent=2), encoding="utf-8")
    print(f"Salvo: {saida} ({len(palavras)} palavras)")
    return str(saida)


if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("Uso: python transcrever.py <audio.wav> [modelo] [idioma]")
        sys.exit(1)
    modelo = sys.argv[2] if len(sys.argv) > 2 else "base"
    idioma = sys.argv[3] if len(sys.argv) > 3 else "pt"
    transcrever(sys.argv[1], modelo, idioma)
