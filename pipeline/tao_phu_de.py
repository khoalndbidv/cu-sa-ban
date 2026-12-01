"""Tạo phụ đề .srt từ lời bình trong script.md + thời lượng file giọng audio/canh_N.mp3.

Chữ lấy từ script.md (tên riêng viết đúng), KHÔNG lấy từ bản phiên âm cho giọng AI.
Mỗi cảnh chia thành các cụm ngắn (≤ 6 chữ), thời gian chia theo số ký tự.

Dùng:  python pipeline/tao_phu_de.py matches/2026-11-01_LIV-ARS 1.1
       (số cuối = tốc độ đã tăng cho giọng trong CapCut, mặc định 1.0)
Kết quả: matches/<id>/phu_de.srt → CapCut: Text → Local captions → Import.
"""
import re
import sys
from pathlib import Path

from mutagen.mp3 import MP3

TOI_DA_CHU = 6


def doc_loi_binh(script: Path) -> list[str]:
    rows = []
    for line in script.read_text(encoding="utf-8").splitlines():
        if re.match(r"\|\s*\d+\.", line):
            rows.append([c for c in line.split("|") if c.strip()][-1].strip())  # cột cuối = lời bình
    return rows


def chia_cum(cau: str) -> list[str]:
    # tách sau dấu câu, giữ dấu câu ở cuối cụm
    phan = [p.strip() for p in re.split(r"(?<=[.,!?:…])\s+", cau) if p.strip()]
    cum = []
    for p in phan:
        chu = p.split()
        while len(chu) > TOI_DA_CHU:
            n = (len(chu) + 1) // 2 if len(chu) <= 2 * TOI_DA_CHU else TOI_DA_CHU
            cum.append(" ".join(chu[:n]))
            chu = chu[n:]
        cum.append(" ".join(chu))
    # cụm 1 chữ hiện quá nhanh → gộp vào cụm trước
    gop = []
    for c in cum:
        if gop and len(c.split()) == 1 and len(gop[-1].split()) < TOI_DA_CHU + 2:
            gop[-1] += " " + c
        else:
            gop.append(c)
    return gop


def gio(t: float) -> str:
    ms = round(t * 1000)
    return f"{ms // 3600000:02}:{ms // 60000 % 60:02}:{ms // 1000 % 60:02},{ms % 1000:03}"


def main() -> int:
    if len(sys.argv) not in (2, 3):
        print(__doc__)
        return 1
    match_dir = Path(sys.argv[1])
    toc_do = float(sys.argv[2]) if len(sys.argv) == 3 else 1.0

    loi = doc_loi_binh(match_dir / "script.md")
    out, stt, t0 = [], 1, 0.0
    for i, cau in enumerate(loi, start=1):
        dai = MP3(match_dir / "audio" / f"canh_{i}.mp3").info.length / toc_do
        cum = chia_cum(cau)
        tong = sum(len(c) for c in cum)
        t = t0
        for c in cum:
            d = dai * len(c) / tong
            out.append(f"{stt}\n{gio(t)} --> {gio(t + d)}\n{c}\n")
            stt, t = stt + 1, t + d
        print(f"  canh_{i}: {gio(t0)} → {gio(t0 + dai)}  ({len(cum)} cụm)")
        t0 += dai

    dst = match_dir / "phu_de.srt"
    dst.write_text("\n".join(out), encoding="utf-8")
    print(f"  ✓  {dst}  — tổng {t0:.1f}s")
    return 0


if __name__ == "__main__":
    sys.exit(main())
