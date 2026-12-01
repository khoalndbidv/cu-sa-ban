"""[Giai đoạn 1] Lấy dữ liệu trận từ API-Football → matches/<id>/match_events.json

Trạng thái: KHUNG — hoàn thiện ở Giai đoạn 1 (21/11) cùng Claude Code.
Việc cần làm:
  1. Tìm fixture_id theo ngày + đội (endpoint /fixtures).
  2. Lấy /fixtures/events, /fixtures/statistics, /fixtures/lineups.
  3. Lưu nguyên bản JSON vào match_events.json (dữ liệu thô, chưa chuẩn hóa).
Dùng:  python pipeline/fetch_match.py 2026-11-01 LIV ARS
"""
import os
import sys

from dotenv import load_dotenv

load_dotenv()
API_BASE = "https://v3.football.api-sports.io"


def main() -> None:
    key = os.getenv("API_FOOTBALL_KEY")
    if not key:
        sys.exit("Thiếu API_FOOTBALL_KEY trong .env (đăng ký ở Giai đoạn 1)")
    raise NotImplementedError("Hoàn thiện ở Giai đoạn 1")


if __name__ == "__main__":
    main()
