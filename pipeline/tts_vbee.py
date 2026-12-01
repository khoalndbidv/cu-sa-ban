"""Xuất giọng đọc tự động bằng Vbee API: mỗi cảnh trong loi_doc_tts.md → audio/canh_N.mp3.

Cần trong .env:  VBEE_APP_ID, VBEE_TOKEN (tạo tại https://studio.vbee.vn/apps → Tích hợp API)
                 VBEE_VOICE_CODE (mã giọng HN - Minh Quân; chạy --tim-giong để lấy)

Dùng:  python pipeline/tts_vbee.py --tim-giong                     # in mã các giọng nam tiếng Việt
       python pipeline/tts_vbee.py matches/2026-11-01_LIV-ARS       # xuất tất cả cảnh
       python pipeline/tts_vbee.py matches/2026-11-01_LIV-ARS 3 5   # chỉ xuất lại cảnh 3 và 5

Vbee chỉ trả kết quả qua webhook hoặc tra cứu theo requestId → script gửi webhook giả rồi hỏi lại
trạng thái mỗi 2 giây cho tới khi COMPLETED, sau đó tải file về (link chỉ sống 3 phút).
"""
import os
import re
import sys
import time
from pathlib import Path

import requests
from dotenv import load_dotenv

ROOT = Path(__file__).resolve().parent.parent
API = "https://api.vbee.vn/v1/tts"
VOICES = "https://vbee.vn/api/public/v1/voices"
WEBHOOK_GIA = "https://example.com/vbee-callback"  # bắt buộc phải có, không dùng tới


def headers() -> dict:
    load_dotenv(ROOT / ".env")
    app_id, token = os.getenv("VBEE_APP_ID"), os.getenv("VBEE_TOKEN")
    if not app_id or not token:
        sys.exit("✗  Thiếu VBEE_APP_ID hoặc VBEE_TOKEN trong file .env")
    return {"Authorization": f"Bearer {token}", "App-Id": app_id, "Content-Type": "application/json"}


def tim_giong() -> int:
    h, cursor = headers(), None
    while True:
        params = {"voice_ownership": "VBEE", "language_code": "vi-VN", "gender": "male", "limit": 100}
        if cursor:
            params["cursor"] = cursor
        r = requests.get(VOICES, headers=h, params=params, timeout=30)
        r.raise_for_status()
        res = r.json()["result"]
        for v in res["voices"]:
            print(f"  {v['name']:<30} {v['code']:<45} x{v.get('credit_factor', '?')} điểm/ký tự")
        cursor = res["pagination"].get("next_cursor")
        if not res["pagination"].get("has_next_page"):
            return 0


def doc_canh(match_dir: Path) -> dict[int, str]:
    """Đọc loi_doc_tts.md: mỗi mục '## canh_N (...)' + đoạn chữ ngay dưới."""
    canh, hien_tai = {}, None
    for line in (match_dir / "loi_doc_tts.md").read_text(encoding="utf-8").splitlines():
        m = re.match(r"##\s*canh_(\d+)", line)
        if m:
            hien_tai = int(m.group(1))
            canh[hien_tai] = ""
        elif hien_tai and line.strip():
            canh[hien_tai] = (canh[hien_tai] + " " + line.strip()).strip()
    return canh


def xuat(text: str, dst: Path, h: dict, voice: str) -> None:
    body = {"text": text, "voiceCode": voice, "mode": "async", "outputFormat": "mp3",
            "bitrate": 128, "speed": 1.0, "webhookUrl": WEBHOOK_GIA}
    r = requests.post(API, headers=h, json=body, timeout=30)
    if r.status_code not in (200, 201):
        sys.exit(f"✗  Vbee từ chối: {r.status_code} {r.text}")
    req_id = r.json()["requestId"]
    for _ in range(90):
        time.sleep(2)
        s = requests.get(f"{API}/requests/{req_id}", headers=h, timeout=30).json()
        if s.get("status") == "COMPLETED":
            audio = requests.get(s["audioLink"], timeout=60)
            audio.raise_for_status()
            dst.write_bytes(audio.content)
            return
        if s.get("status") == "FAILED" or "error" in s:
            sys.exit(f"✗  Vbee lỗi ở {dst.name}: {s}")
    sys.exit(f"✗  Quá 3 phút chưa xong {dst.name} (requestId {req_id})")


def main() -> int:
    if len(sys.argv) >= 2 and sys.argv[1] == "--tim-giong":
        return tim_giong()
    if len(sys.argv) < 2:
        print(__doc__)
        return 1
    match_dir = Path(sys.argv[1])
    h = headers()
    voice = os.getenv("VBEE_VOICE_CODE")
    if not voice:
        sys.exit("✗  Thiếu VBEE_VOICE_CODE trong .env — chạy: python pipeline/tts_vbee.py --tim-giong")

    canh = doc_canh(match_dir)
    chon = [int(x) for x in sys.argv[2:]] or sorted(canh)
    out = match_dir / "audio"
    out.mkdir(exist_ok=True)
    for i in chon:
        dst = out / f"canh_{i}.mp3"
        xuat(canh[i], dst, h, voice)
        print(f"  ✓  {dst}  ({len(canh[i])} ký tự)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
