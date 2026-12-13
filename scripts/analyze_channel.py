#!/usr/bin/env python3
"""Analisa o estilo de edição de vídeos de um canal (ou de arquivos locais).

Gera por vídeo: report.json, cuts.csv, contact_sheets/ e (opcional) transcript.json.

Uso:
  python scripts/analyze_channel.py --channel https://www.youtube.com/@DinoMalofc --max-videos 8
  python scripts/analyze_channel.py --local video1.mp4 video2.mp4
"""
import argparse
import csv
import json
import re
import subprocess
import sys
from pathlib import Path


def run(cmd, capture=True):
    return subprocess.run(cmd, capture_output=capture, text=True, check=False)


def download_videos(channel, max_videos, workdir):
    """Baixa os N vídeos mais recentes em baixa resolução (só para análise)."""
    workdir.mkdir(parents=True, exist_ok=True)
    cmd = [
        sys.executable, "-m", "yt_dlp",
        "--playlist-end", str(max_videos),
        "-f", "bv*[height<=480]+ba/b[height<=480]",
        "--merge-output-format", "mp4",
        "-o", str(workdir / "%(id)s.%(ext)s"),
        "--write-info-json",
        channel + "/videos" if "/videos" not in channel else channel,
    ]
    r = run(cmd, capture=False)
    if r.returncode != 0:
        print("Aviso: yt-dlp terminou com erro; usando o que foi baixado.")
    return sorted(workdir.glob("*.mp4"))


def probe(path):
    r = run(["ffprobe", "-v", "error", "-select_streams", "v:0",
             "-show_entries", "stream=width,height,r_frame_rate:format=duration",
             "-of", "json", str(path)])
    data = json.loads(r.stdout)
    st = data["streams"][0]
    num, den = st["r_frame_rate"].split("/")
    return {
        "width": st["width"], "height": st["height"],
        "fps": round(float(num) / float(den), 2),
        "duration": float(data["format"]["duration"]),
    }


def detect_cuts(path, threshold=27.0):
    from scenedetect import detect, ContentDetector
    scenes = detect(str(path), ContentDetector(threshold=threshold))
    return [(s[0].get_seconds(), s[1].get_seconds()) for s in scenes]


def loudness(path):
    r = run(["ffmpeg", "-nostats", "-i", str(path), "-af", "ebur128=peak=true",
             "-f", "null", "-"])
    out = r.stderr
    m = re.search(r"I:\s+(-?\d+\.?\d*) LUFS", out[out.rfind("Summary"):] if "Summary" in out else out)
    lra = re.search(r"LRA:\s+(-?\d+\.?\d*) LU", out)
    return {
        "lufs_integrated": float(m.group(1)) if m else None,
        "lra": float(lra.group(1)) if lra else None,
    }


def audio_onsets(path):
    """Picos de energia (candidatos a SFX/impactos)."""
    try:
        import librosa
        y, sr = librosa.load(str(path), sr=22050, mono=True)
        onset_frames = librosa.onset.onset_detect(y=y, sr=sr, backtrack=False)
        times = librosa.frames_to_time(onset_frames, sr=sr)
        return [round(float(t), 2) for t in times]
    except Exception as e:
        print(f"  onsets indisponível: {e}")
        return []


def contact_sheets(path, cuts, outdir, max_sheets=40):
    """Extrai 3 frames em volta de cada corte (antes, no corte, depois)."""
    outdir.mkdir(parents=True, exist_ok=True)
    step = max(1, len(cuts) // max_sheets)
    for i, (start, _end) in enumerate(cuts[::step]):
        if start < 0.3:
            continue
        for tag, off in (("a", -0.2), ("b", 0.0), ("c", 0.2)):
            t = max(0.0, start + off)
            run(["ffmpeg", "-y", "-ss", f"{t:.3f}", "-i", str(path),
                 "-frames:v", "1", "-vf", "scale=480:-1",
                 str(outdir / f"cut{i:03d}_{tag}.jpg")])


def transcribe(path, outfile):
    try:
        from faster_whisper import WhisperModel
        model = WhisperModel("small", compute_type="int8")
        segs, _ = model.transcribe(str(path), word_timestamps=True, language="pt")
        data = []
        for s in segs:
            data.append({"start": s.start, "end": s.end, "text": s.text,
                         "words": [{"w": w.word, "s": w.start, "e": w.end} for w in (s.words or [])]})
        outfile.write_text(json.dumps(data, ensure_ascii=False, indent=2), encoding="utf-8")
        return data
    except Exception as e:
        print(f"  transcrição indisponível: {e}")
        return None


def analyze(path, outroot, do_transcribe):
    vid = path.stem
    out = outroot / vid
    out.mkdir(parents=True, exist_ok=True)
    print(f"Analisando {vid} ...")

    meta = probe(path)
    cuts = detect_cuts(path)
    dur = meta["duration"]
    shot_lens = [e - s for s, e in cuts] or [dur]

    with open(out / "cuts.csv", "w", newline="", encoding="utf-8") as f:
        w = csv.writer(f)
        w.writerow(["start_s", "end_s", "len_s"])
        for s, e in cuts:
            w.writerow([round(s, 3), round(e, 3), round(e - s, 3)])

    loud = loudness(path)
    onsets = audio_onsets(path)
    contact_sheets(path, cuts, out / "contact_sheets")

    words_per_min = None
    if do_transcribe:
        segs = transcribe(path, out / "transcript.json")
        if segs:
            n = sum(len(s["words"]) for s in segs)
            words_per_min = round(n / (dur / 60), 1)

    report = {
        "video_id": vid,
        **meta,
        "cuts": len(cuts),
        "cuts_per_min": round(len(cuts) / (dur / 60), 2),
        "avg_shot_len": round(sum(shot_lens) / len(shot_lens), 2),
        "median_shot_len": round(sorted(shot_lens)[len(shot_lens) // 2], 2),
        **loud,
        "audio_onsets_per_min": round(len(onsets) / (dur / 60), 2) if onsets else None,
        "words_per_min": words_per_min,
    }
    (out / "report.json").write_text(json.dumps(report, indent=2, ensure_ascii=False), encoding="utf-8")
    return report


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--channel", help="URL do canal")
    ap.add_argument("--max-videos", type=int, default=8)
    ap.add_argument("--local", nargs="*", help="arquivos de vídeo locais")
    ap.add_argument("--no-download", action="store_true")
    ap.add_argument("--transcribe", action="store_true")
    ap.add_argument("--out", default="analysis")
    a = ap.parse_args()

    outroot = Path(a.out)
    outroot.mkdir(parents=True, exist_ok=True)

    files = [Path(p) for p in (a.local or [])]
    if a.channel and not a.no_download:
        files += download_videos(a.channel, a.max_videos, outroot / "_downloads")
    if not files:
        sys.exit("Nenhum vídeo para analisar. Use --channel ou --local.")

    reports = [analyze(p, outroot, a.transcribe) for p in files]

    keys = ["cuts_per_min", "avg_shot_len", "median_shot_len", "lufs_integrated",
            "audio_onsets_per_min", "words_per_min"]
    summary = {"videos": len(reports)}
    for k in keys:
        vals = [r[k] for r in reports if r.get(k) is not None]
        summary[k] = round(sum(vals) / len(vals), 2) if vals else None
    (outroot / "summary.json").write_text(json.dumps(summary, indent=2), encoding="utf-8")
    print("\nResumo:", json.dumps(summary, indent=2))
    print("Próximo passo: preencher references/style-profile.md com estes valores [MEDIDO].")


if __name__ == "__main__":
    main()
