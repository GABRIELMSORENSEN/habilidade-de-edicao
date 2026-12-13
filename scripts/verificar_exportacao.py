"""Read media metadata and verify that FFmpeg can decode the export."""

import argparse
import json
from pathlib import Path
import subprocess
import sys


def executar(*comando):
    resultado = subprocess.run(comando, capture_output=True, text=True, encoding="utf-8", errors="replace")
    if resultado.returncode:
        raise RuntimeError(resultado.stderr.strip() or f"{comando[0]}: exit {resultado.returncode}")
    return resultado.stdout


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("arquivo", type=Path)
    parser.add_argument("--exigir-audio", action="store_true")
    args = parser.parse_args()

    try:
        arquivo = args.arquivo.resolve(strict=True)
        if not arquivo.is_file():
            raise RuntimeError("O caminho precisa apontar para um arquivo.")
        dados = json.loads(executar(
            "ffprobe", "-v", "error", "-show_format", "-show_streams", "-of", "json", str(arquivo),
        ))
        videos = [
            faixa for faixa in dados["streams"]
            if faixa.get("codec_type") == "video" and not faixa.get("disposition", {}).get("attached_pic")
        ]
        audios = [faixa for faixa in dados["streams"] if faixa.get("codec_type") == "audio"]
        if not videos or (args.exigir_audio and not audios):
            raise RuntimeError("O arquivo nao tem as faixas de video/audio exigidas.")

        executar(
            "ffmpeg", "-nostdin", "-v", "error", "-xerror", "-i", str(arquivo),
            "-map", "0:V", "-map", "0:a?", "-f", "null", "-",
        )
        relatorio = {
            "arquivo": args.arquivo.name,
            "decodificacao": "ok",
            "duracao_segundos": dados.get("format", {}).get("duration"),
            "video": [
                {chave: faixa.get(chave) for chave in ("codec_name", "width", "height", "avg_frame_rate")}
                for faixa in videos
            ],
            "faixas_de_audio": len(audios),
        }
        print(json.dumps(relatorio, ensure_ascii=True, indent=2))
        return 0
    except (KeyError, OSError, ValueError, RuntimeError) as erro:
        print(f"Falha na verificacao: {erro}", file=sys.stderr)
        return 1


if __name__ == "__main__":
    raise SystemExit(main())
