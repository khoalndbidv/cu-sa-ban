"""Tạo thư mục cho một trận mới với các file khung.

Dùng:  python pipeline/new_match.py 2026-11-08 CRY LIV
"""
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent


def main(date: str, home: str, away: str) -> None:
    match_id = f"{date}_{home.upper()}-{away.upper()}"
    d = ROOT / "matches" / match_id
    if d.exists():
        sys.exit(f"Đã có: {d}")
    d.mkdir(parents=True)
    skeleton = {
        "match_id": match_id,
        "competition": "Premier League",
        "date": date,
        "home": {"code": home.upper(), "name": ""},
        "away": {"code": away.upper(), "name": ""},
        "score": {"home": 0, "away": 0},
        "events": [],
        "stats": {},
        "facts": [],
        "conflicts": [],
        "sources": [],
    }
    (d / "play_by_play.json").write_text(json.dumps(skeleton, ensure_ascii=False, indent=2), encoding="utf-8")
    (d / "script.md").write_text(f"# Kịch bản: {home.upper()} – {away.upper()} ({date})\n", encoding="utf-8")
    (d / "sources.md").write_text(
        f"# Nguồn và đối chiếu — {match_id}\n\n| Dữ kiện | Nguồn 1 | Nguồn 2 | Khớp? |\n|---|---|---|---|\n",
        encoding="utf-8",
    )
    print(f"Đã tạo {d}")


if __name__ == "__main__":
    if len(sys.argv) != 4:
        sys.exit("Dùng: python pipeline/new_match.py YYYY-MM-DD HOME AWAY")
    main(*sys.argv[1:])
