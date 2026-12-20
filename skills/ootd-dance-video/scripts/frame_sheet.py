#!/usr/bin/env python3
"""Buat lembar frame berlabel waktu dari sebuah video, untuk diperiksa dengan mata.

Pemakaian:
    python3 frame_sheet.py <video> <keluaran.jpg> [--count 18] [--cols 6]
                           [--width 270] [--top 1.0] [--times 0.2,1.5,...]

--top 0.5   hanya memakai separuh atas tiap frame (untuk memeriksa wajah dari dekat)
--times     daftar detik tertentu, menggantikan --count

Ukuran, durasi, fps, dan ada tidaknya trek suara dicetak sebagai JSON.
Butuh ffmpeg, ffprobe, dan Pillow.
"""
import argparse
import io
import json
import subprocess
import sys

from PIL import Image, ImageDraw


def probe(path):
    out = subprocess.run([
        "ffprobe", "-v", "error", "-show_entries",
        "format=duration:stream=codec_type,width,height,r_frame_rate",
        "-of", "json", path,
    ], check=True, capture_output=True).stdout
    info = json.loads(out)
    video = next((s for s in info["streams"] if s.get("codec_type") == "video"), None)
    if video is None:
        sys.exit("File ini tidak punya trek video.")
    num, _, den = video.get("r_frame_rate", "0/1").partition("/")
    fps = float(num) / float(den or 1) if float(den or 1) else 0.0
    return {
        "lebar": int(video["width"]),
        "tinggi": int(video["height"]),
        "durasi_detik": round(float(info["format"]["duration"]), 2),
        "fps": round(fps, 2),
        "ada_suara": any(s.get("codec_type") == "audio" for s in info["streams"]),
    }


def grab(path, t, width):
    png = subprocess.run([
        "ffmpeg", "-v", "error", "-ss", f"{t:.3f}", "-i", path, "-frames:v", "1",
        "-vf", f"scale={width}:-2", "-f", "image2pipe", "-vcodec", "png", "-",
    ], check=True, capture_output=True).stdout
    if not png:
        return None
    return Image.open(io.BytesIO(png)).convert("RGB")


def main():
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("video")
    ap.add_argument("keluaran")
    ap.add_argument("--count", type=int, default=18)
    ap.add_argument("--cols", type=int, default=6)
    ap.add_argument("--width", type=int, default=270, help="lebar tiap frame, piksel")
    ap.add_argument("--top", type=float, default=1.0, help="bagian atas frame yang dipakai, 0-1")
    ap.add_argument("--times", default="", help="detik dipisah koma")
    a = ap.parse_args()

    info = probe(a.video)
    dur = info["durasi_detik"]
    if a.times:
        times = [float(x) for x in a.times.split(",") if x.strip()]
    else:
        times = [(i + 0.5) * dur / a.count for i in range(a.count)]
    times = [min(max(t, 0.0), max(dur - 0.05, 0.0)) for t in times]

    cells = []
    for t in times:
        img = grab(a.video, t, a.width)
        if img is None:
            continue
        if 0 < a.top < 1:
            img = img.crop((0, 0, img.width, int(img.height * a.top)))
        draw = ImageDraw.Draw(img)
        label = f"{t:.1f}s"
        draw.rectangle((0, 0, 8 + 7 * len(label), 16), fill=(0, 0, 0))
        draw.text((4, 2), label, fill=(255, 255, 255))
        cells.append(img)
    if not cells:
        sys.exit("Tidak ada frame yang bisa diambil.")

    cols = max(1, min(a.cols, len(cells)))
    rows = -(-len(cells) // cols)
    w, h = cells[0].size
    gap = 4
    sheet = Image.new("RGB", (cols * w + (cols + 1) * gap, rows * h + (rows + 1) * gap), (20, 20, 20))
    for i, img in enumerate(cells):
        sheet.paste(img, (gap + (i % cols) * (w + gap), gap + (i // cols) * (h + gap)))
    sheet.save(a.keluaran, quality=88)

    info.update({"lembar": a.keluaran, "jumlah_frame": len(cells), "waktu_detik": [round(t, 2) for t in times]})
    print(json.dumps(info, indent=2, ensure_ascii=False))


if __name__ == "__main__":
    main()
