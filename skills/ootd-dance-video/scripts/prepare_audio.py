#!/usr/bin/env python3
"""Potong lagu untuk referensi audio Seedance dan perkirakan temponya.

Pemakaian:
    python3 prepare_audio.py <sumber> <keluaran.mp3> [--start 0] [--duration 15]

<sumber> boleh file audio atau video; hanya suaranya yang dipakai.
Hasil dicetak sebagai JSON: durasi sumber, potongan, SHA-256 potongan (untuk
mencocokkan file yang terunggah), dan perkiraan tempo.

Butuh ffmpeg, ffprobe, dan numpy. Tempo adalah perkiraan dari analisa ketukan,
bukan hasil mendengar: tempo setengah, dua kali, atau 3:2 dari angka utama bisa
sama benarnya, jadi kandidat lain ikut dicetak. `tempo_bpm` adalah kandidat
terkuat; bila ada kandidat lain yang hampir sama kuat dan berada di rentang
80-160 BPM, kandidat itulah yang dipilih.
"""
import argparse
import hashlib
import json
import subprocess
import sys

import numpy as np

SR = 22050
HOP = 256
NFFT = 1024


def run(cmd, **kw):
    return subprocess.run(cmd, check=True, capture_output=True, **kw)


def probe(path):
    out = run([
        "ffprobe", "-v", "error", "-show_entries",
        "format=duration:stream=codec_type", "-of", "json", path,
    ]).stdout
    info = json.loads(out)
    kinds = [s.get("codec_type") for s in info.get("streams", [])]
    return float(info["format"]["duration"]), "audio" in kinds, "video" in kinds


def decode_mono(path):
    raw = run([
        "ffmpeg", "-v", "error", "-i", path, "-vn", "-ac", "1",
        "-ar", str(SR), "-f", "f32le", "-",
    ]).stdout
    return np.frombuffer(raw, dtype=np.float32)


def onset_envelope(y):
    if len(y) < NFFT * 4:
        raise ValueError("audio terlalu pendek untuk dianalisa")
    frames = 1 + (len(y) - NFFT) // HOP
    idx = np.arange(NFFT)[None, :] + HOP * np.arange(frames)[:, None]
    spec = np.abs(np.fft.rfft(y[idx] * np.hanning(NFFT), axis=1))
    logspec = np.log1p(100.0 * spec)
    flux = np.maximum(logspec[1:] - logspec[:-1], 0.0).sum(axis=1)
    win = max(3, int(0.5 * SR / HOP))
    local = np.convolve(flux, np.ones(win) / win, mode="same")
    env = np.maximum(flux - local, 0.0)
    return env - env.mean()


def tempo_candidates(env):
    n = len(env)
    acf = np.correlate(env, env, mode="full")[n - 1:]
    if acf[0] <= 0:
        return []
    acf = acf / acf[0]
    lags = np.arange(len(acf), dtype=float)
    bpms = np.arange(60.0, 200.5, 0.5)
    fps = SR / HOP
    scores = np.zeros_like(bpms)
    for i, bpm in enumerate(bpms):
        lag = 60.0 / bpm * fps
        ks = [k for k in (1, 2, 3, 4) if k * lag < len(acf) - 1]
        if not ks:
            continue
        scores[i] = np.mean([np.interp(k * lag, lags, acf) for k in ks])
    # Prior lebar di sekitar 110 BPM, hanya untuk memilih di antara kelipatan.
    prior = np.exp(-0.5 * (np.log2(bpms / 110.0) / 0.9) ** 2)
    weighted = scores * prior
    peaks = [
        i for i in range(1, len(bpms) - 1)
        if weighted[i] > weighted[i - 1] and weighted[i] >= weighted[i + 1]
    ]
    peaks.sort(key=lambda i: weighted[i], reverse=True)
    picked = []
    for i in peaks:
        if all(abs(bpms[i] / bpms[j] - 1.0) > 0.04 for j in picked):
            picked.append(i)
        if len(picked) == 3:
            break
    if not picked:
        return []
    top = weighted[picked[0]]
    return [
        {"bpm": float(bpms[i]), "kekuatan": round(float(weighted[i] / top), 2)}
        for i in picked if weighted[i] >= 0.6 * top
    ]


def main():
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("sumber")
    ap.add_argument("keluaran")
    ap.add_argument("--start", type=float, default=0.0, help="detik awal potongan")
    ap.add_argument("--duration", type=float, default=15.0, help="panjang potongan, detik")
    a = ap.parse_args()

    total, has_audio, has_video = probe(a.sumber)
    if not has_audio:
        sys.exit("File sumber tidak punya trek suara.")
    if a.start >= total:
        sys.exit(f"--start {a.start} melewati durasi sumber ({total:.1f} detik).")
    length = min(a.duration, total - a.start)

    run([
        "ffmpeg", "-y", "-v", "error", "-ss", str(a.start), "-t", str(length),
        "-i", a.sumber, "-vn", "-ac", "2", "-ar", "44100", "-b:a", "192k", a.keluaran,
    ])
    with open(a.keluaran, "rb") as f:
        digest = hashlib.sha256(f.read()).hexdigest()
    cut_len, _, _ = probe(a.keluaran)

    try:
        tempo = tempo_candidates(onset_envelope(decode_mono(a.keluaran)))
    except ValueError as e:
        tempo, note = [], str(e)
    else:
        note = (
            "Perkiraan dari analisa ketukan, bukan hasil mendengar. Kandidat lain "
            "bisa sama benarnya (setengah, dua kali, atau 3:2 dari tempo utama)."
        )

    # Dua kandidat yang hampir sama kuat biasanya berkelipatan. Untuk lagu joget,
    # yang berada di rentang 80-160 BPM lebih masuk akal sebagai ketukan badan.
    pick = None
    if tempo:
        near = [t for t in tempo if t["kekuatan"] >= 0.85]
        in_range = [t for t in near if 80.0 <= t["bpm"] <= 160.0]
        pick = (in_range or near)[0]["bpm"]

    print(json.dumps({
        "sumber": a.sumber,
        "durasi_sumber_detik": round(total, 2),
        "sumber_berisi_video": has_video,
        "potongan": a.keluaran,
        "mulai_detik": a.start,
        "durasi_potongan_detik": round(cut_len, 2),
        "lebih_pendek_dari_diminta": length < a.duration,
        "sha256": digest,
        "tempo_bpm": pick,
        "kandidat_tempo": tempo,
        "catatan": note,
    }, indent=2, ensure_ascii=False))


if __name__ == "__main__":
    main()
