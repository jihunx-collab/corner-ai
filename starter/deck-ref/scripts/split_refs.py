"""refs/inbox 의 PDF·PPTX → refs/pages/<이름>_p001.png + refs/INDEX.md 빈 태그 행. 원본은 refs/originals 로 옮김.

사용: python scripts/split_refs.py   (필요: pip install pymupdf, PPTX 는 LibreOffice)
"""
import shutil, subprocess, sys
from pathlib import Path

import pymupdf as fitz

REFS = Path(__file__).resolve().parent.parent / "refs"
INBOX, PAGES, ORIG, INDEX = REFS / "inbox", REFS / "pages", REFS / "originals", REFS / "INDEX.md"
SOFFICE = [shutil.which("soffice"), r"C:\Program Files\LibreOffice\program\soffice.exe",
           "/Applications/LibreOffice.app/Contents/MacOS/soffice"]


def to_pdf(f):
    if f.suffix.lower() == ".pdf":
        return f
    exe = next((p for p in SOFFICE if p and Path(p).exists()), None)
    if not exe:
        sys.exit("LibreOffice 를 찾을 수 없음 — PPTX 를 PDF 로 저장해서 넣거나 LibreOffice 를 설치하세요")
    subprocess.run([exe, "--headless", "--convert-to", "pdf", "--outdir", str(INBOX), str(f)],
                   check=True, capture_output=True)
    return f.with_suffix(".pdf")


def main():
    for d in (INBOX, PAGES, ORIG):
        d.mkdir(parents=True, exist_ok=True)
    rows = []
    for f in sorted(INBOX.iterdir()):
        if f.suffix.lower() not in (".pdf", ".pptx", ".ppt"):
            continue
        if (ORIG / f.name).exists():
            print(f"건너뜀 (이미 추가됨): {f.name}")
            continue
        pdf = to_pdf(f)
        with fitz.open(pdf) as doc:
            for i, page in enumerate(doc, 1):
                name = f"{f.stem}_p{i:03d}.png"
                page.get_pixmap(dpi=110).save(PAGES / name)
                rows.append(f"| {name} | {f.name} | {i} |  |  |  |  |  |  |")
        shutil.move(str(f), ORIG / f.name)
        if pdf != f:
            pdf.unlink()
    if rows:
        with INDEX.open("a", encoding="utf-8") as fh:
            fh.write("\n".join(rows) + "\n")
    print(f"{len(rows)}페이지 추가 → {PAGES}")


if __name__ == "__main__":
    main()
