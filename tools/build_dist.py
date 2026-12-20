#!/usr/bin/env python3
"""Bangun ulang dist/<skill>.zip dari tiap folder di skills/.

Pemakaian: python3 tools/build_dist.py

Tiap ZIP berisi satu folder skill dengan SKILL.md di dalamnya, bentuk yang
diterima halaman unggah skill di Claude. Isi ZIP diurutkan dan diberi cap waktu
tetap, jadi membangun ulang tanpa perubahan menghasilkan file yang sama.
"""
import sys
import zipfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SKIP_DIRS = {"__pycache__", "node_modules", "evals"}
SKIP_FILES = {".DS_Store"}
STAMP = (2026, 1, 1, 0, 0, 0)


def main():
    skills = sorted(p for p in (ROOT / "skills").iterdir() if (p / "SKILL.md").is_file())
    if not skills:
        sys.exit("Tidak ada folder skill di skills/.")
    out_dir = ROOT / "dist"
    out_dir.mkdir(exist_ok=True)
    for skill in skills:
        text = (skill / "SKILL.md").read_text(encoding="utf-8")
        if not text.startswith("---\n") or f"name: {skill.name}\n" not in text.split("---", 2)[1]:
            sys.exit(f"{skill.name}/SKILL.md: frontmatter harus memuat 'name: {skill.name}'.")
        files = sorted(
            f for f in skill.rglob("*")
            if f.is_file() and f.name not in SKIP_FILES
            and not SKIP_DIRS.intersection(f.relative_to(skill).parts[:-1])
        )
        target = out_dir / f"{skill.name}.zip"
        with zipfile.ZipFile(target, "w", zipfile.ZIP_DEFLATED) as z:
            for f in files:
                info = zipfile.ZipInfo(f"{skill.name}/{f.relative_to(skill).as_posix()}", STAMP)
                info.compress_type = zipfile.ZIP_DEFLATED
                info.external_attr = 0o644 << 16
                z.writestr(info, f.read_bytes())
        print(f"{target.relative_to(ROOT)}: {len(files)} file")


if __name__ == "__main__":
    main()
