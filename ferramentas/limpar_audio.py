"""Limpa áudio: converte para WAV mono 48kHz, reduz ruído e normaliza para -14 LUFS."""
import sys
import subprocess
from pathlib import Path


def limpar(entrada: str) -> str:
    p = Path(entrada)
    saida = p.with_name(p.stem + "_limpo.wav")

    cmd = [
        "ffmpeg", "-y", "-i", str(p),
        "-af", (
            "highpass=f=80,"
            "lowpass=f=12000,"
            "afftdn=nf=-25,"
            "acompressor=threshold=-20dB:ratio=4:attack=5:release=50,"
            "loudnorm=I=-14:TP=-1.5:LRA=11"
        ),
        "-ar", "48000",
        "-ac", "1",
        str(saida),
    ]
    subprocess.run(cmd, check=True)
    print(f"Salvo: {saida}")
    return str(saida)


if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("Uso: python limpar_audio.py <arquivo>")
        sys.exit(1)
    limpar(sys.argv[1])
