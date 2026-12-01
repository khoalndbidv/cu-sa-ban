"""Kiểm tra file JSON của một trận theo schema.

Dùng:  python pipeline/validate.py matches/2026-11-01_LIV-ARS
"""
import json
import sys
from pathlib import Path

from jsonschema import Draft202012Validator

ROOT = Path(__file__).resolve().parent.parent
CHECKS = {
    "play_by_play.json": "play_by_play.schema.json",
    "scene_graph.json": "scene_graph.schema.json",
}


def validate_match(match_dir: Path) -> int:
    errors = 0
    for data_name, schema_name in CHECKS.items():
        data_path = match_dir / data_name
        if not data_path.exists():
            print(f"  -  {data_name}: chưa có")
            continue
        schema = json.loads((ROOT / "schemas" / schema_name).read_text(encoding="utf-8"))
        data = json.loads(data_path.read_text(encoding="utf-8"))
        problems = sorted(Draft202012Validator(schema).iter_errors(data), key=lambda e: list(e.path))
        if problems:
            errors += len(problems)
            print(f"  ✗  {data_name}: {len(problems)} lỗi")
            for p in problems:
                where = "/".join(str(x) for x in p.path) or "(gốc)"
                print(f"       - {where}: {p.message}")
        else:
            print(f"  ✓  {data_name}")
        if data_name == "play_by_play.json":
            for e in data.get("events", []):
                if not e.get("verified"):
                    print(f"  ⚠  sự kiện phút {e.get('minute')} chưa đối chiếu 2 nguồn")
            for c in data.get("conflicts", []):
                print(f"  ⚠  mâu thuẫn: {c}")
    return errors


if __name__ == "__main__":
    if len(sys.argv) != 2:
        sys.exit("Dùng: python pipeline/validate.py matches/<match_id>")
    target = Path(sys.argv[1])
    print(f"Kiểm tra {target.name}")
    sys.exit(1 if validate_match(target) else 0)
