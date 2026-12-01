"""Chọn nhạc nền theo không khí video, tránh lặp bài vừa dùng.

Dùng trong code:   from nhac import chon_nhac;  path, ghi_nguon = chon_nhac("nguoc_dong", "2026-11-10_VIE-THA")
Dùng từ lệnh:      python pipeline/nhac.py                  # in bảng không khí → bài, và lịch sử dùng
Không khí hợp lệ: xem assets/music/nhac.json (binh_thuong, nguoc_dong, cang_thang, thang_dam, cam_xuc, video_dai).
Lịch sử dùng lưu ở assets/music/lich_su.json (mỗi video 1 dòng) → bài ít dùng gần đây nhất được chọn.
"""
import json
import sys
from datetime import date
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
THU_MUC = ROOT / "assets" / "music"


def _doc(p: Path, mac_dinh):
    return json.loads(p.read_text(encoding="utf-8")) if p.exists() else mac_dinh


def chon_nhac(khong_khi: str, video_id: str) -> tuple[Path, str]:
    cfg = _doc(THU_MUC / "nhac.json", {})
    ds = cfg.get("khong_khi", {}).get(khong_khi)
    if not ds:
        sys.exit(f"✗  Không khí '{khong_khi}' chưa có trong assets/music/nhac.json ({list(cfg.get('khong_khi', {}))})")
    ls = _doc(THU_MUC / "lich_su.json", [])
    # nếu video này đã có nhạc thì dùng lại đúng bài đó (render lại không đổi nhạc)
    cu = [x for x in ls if x["video"] == video_id and x["file"] in ds]
    if cu:
        f = cu[-1]["file"]
    else:
        lan_cuoi = {x["file"]: i for i, x in enumerate(ls)}
        f = min(ds, key=lambda x: lan_cuoi.get(x, -1))
        ls.append({"video": video_id, "file": f, "khong_khi": khong_khi, "ngay": date.today().isoformat()})
        (THU_MUC / "lich_su.json").write_text(json.dumps(ls, ensure_ascii=False, indent=1), encoding="utf-8")
    b = cfg["bai"][f]
    return THU_MUC / f, f"{b['ten']} — {b['nghe_si']} (YouTube Audio Library)"


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    cfg = _doc(THU_MUC / "nhac.json", {})
    for k, ds in cfg["khong_khi"].items():
        print(f"  {k:<12} → " + ", ".join(cfg["bai"][f]["ten"] for f in ds))
    for x in _doc(THU_MUC / "lich_su.json", [])[-10:]:
        print(f"  {x['ngay']}  {x['video']:<28} {x['khong_khi']:<12} {x['file']}")
