# CLAUDE.md — Kênh "Cú Sa Bàn" (bóng đá hoạt hình)

File này được Claude Code đọc tự động mỗi phiên. Giữ ngắn, cập nhật khi có quyết định mới.

## Dự án
Kênh mạng xã hội recap trận bóng đá bằng hoạt hình 2D (sa bàn top-down + avatar chibi).
Người dẫn cố định: **Cú Sa Bàn** (xem `docs/persona.md`).
Kênh YouTube: **Cú Sa Bàn** — handle `@cusaban` (tạo 03/11/2026, Gmail riêng của kênh).
Chủ dự án: Lê Khoa — chỉ duyệt nội dung; mọi bước còn lại hướng tới tự động.

## Phạm vi bản đầu (MVP)
- 1 giải: Premier League. 2 CLB đầu tiên, 20 cầu thủ.
- 5 mẫu hành động: chuyền ngắn, tạt cánh, sút chân, đánh đầu, ăn mừng.
- Định dạng: Shorts dọc 9:16, 45 giây = RECAP diễn biến trận (giữ nguyên, quyết định 11/11/2026); luận điểm/phân tích "vì sao" CHỈ dành cho video dài 16:9 (thử 1 video trong 2 tuần từ 11/11/2026). **Tập trung YouTube Shorts (quyết định 11/11/2026)**: TikTok tạm dừng (bị chặn "spam/lừa đảo" vì tên hiển thị thiếu chữ "Fan"). Vẫn giữ chữ trong vùng an toàn TikTok để sau này đăng lại không phải render lại.
- TikTok `@cusaban.official`: TẠM DỪNG từ 11/11/2026; khi quay lại: đổi tên "Cú Sa Bàn • Fan bóng đá", đăng từ app, bật nhãn AI. YouTube: `@cusaban` (kênh chính).

## Mốc (rút ngắn ngày 03/11/2026 theo yêu cầu chủ dự án)
- ✅ 03/11/2026: video dựng tay đầu tiên (CapCut) — đã đăng.
- 09/11/2026: video 2 bán tự động — Claude Code tra dữ kiện + viết kịch bản; giọng (`tts_vbee.py`), sa bàn, phụ đề chạy bằng lệnh; dựng CapCut.
- 15/11/2026: bỏ CapCut — Remotion render ra `output.mp4` bằng 1 lệnh. ✅ Đạt 03/11/2026 (`pipeline/render.py`) — không dùng CapCut nữa.

## Quy trình 1 video (hiện tại)
1. Claude Code tra dữ kiện (≥ 2 nguồn) → `play_by_play.json`, `sources.md`, `script.md`, `loi_doc_tts.md`, `sa_ban.json`, `scene_graph.json`
2. Chủ dự án duyệt kịch bản; tạo avatar cầu thủ mới (Gemini) nếu thiếu → `pipeline/tach_nen.py`
3. `tts_vbee.py` → `ve_sa_ban.py` → `tao_phu_de.py <dir> <voice_speed>` → `render.py` (thêm `--khong-nhac` cho TikTok/Facebook)
- Bàn thắng chuyển động (Shorts + video dài): lớp `{"loai": "ban_thang", "kieu": "danh_dau|sut|got", "id": "<cầu thủ>", "t_cham": 0.68, "chu": "17'  1 – 0", "chu2": "..."}` — `t_cham` = tỉ lệ trong cảnh lúc lời bình nói "đánh đầu/dứt điểm". Cần ảnh tư thế: `tao_avatar.py <id>:chay_a <id>:chay_b <id>:bat_nhay <id>:danh_dau` (hoặc `:sut`, `:danh_got` cho kiểu `got` đánh gót) + `an_mung` (KHÔNG có bóng trong ảnh).
- Tiếng động bàn thắng (chạm bóng, lưới, khán giả) tự gắn theo `t_cham` (`BanThang.tsx`); file tổng hợp bằng code, không bản quyền: `pipeline/tao_sfx.py` → `assets/sfx/` (chạy 1 lần; render tự chép).
- Nhạc nền: trong `scene_graph.json` ghi `"music": {"khong_khi": "<binh_thuong|nguoc_dong|cang_thang|thang_dam|cam_xuc>", "volume_db": -20}` → `render.py` tự chọn bài ít dùng gần đây (`assets/music/nhac.json`, `pipeline/nhac.py`) và in tên bài để ghi vào `dang_bai.md`. Video dài: `dung_video_dai.py` tự dùng không khí `video_dai`.
- 30/11/2026: tự động hoàn toàn trừ bước duyệt (API-Football + Claude API + Telegram); đăng YouTube tay hoặc API nếu đã qua audit.
- Kế hoạch cũ: 30/11 bán tự động, 15/01/2027 tự động hoàn toàn.

## Kiến trúc (file JSON là "hợp đồng" giữa các khối)
1. `pipeline/fetch_match.py`  → `matches/<id>/match_events.json`
2. Chuẩn hóa (Gemini API)      → `matches/<id>/play_by_play.json`  (schema: `schemas/play_by_play.schema.json`)
3. Biên kịch (Claude API)      → `matches/<id>/script.md` + `scene_graph.json` (schema: `schemas/scene_graph.schema.json`)
4. Render (Remotion, `render/`) → `matches/<id>/output.mp4`
5. Điều phối + duyệt (n8n + Telegram) — Giai đoạn 4

## Quy tắc bắt buộc
- KHÔNG tải, lưu, xử lý video highlight có bản quyền. Nguồn = dữ liệu sự kiện + bài tường thuật.
- KHÔNG logo giải/CLB/nhà tài trợ. Áo đấu chỉ dùng màu.
- KHÔNG bịa lời nói của người thật. KHÔNG nội dung cá cược.
- KHÔNG nhắc nơi làm việc, nghề nghiệp của chủ dự án trên kênh (quy định nội bộ hạn chế dùng danh nghĩa cơ quan).
- Dữ kiện phải đối chiếu ≥ 2 nguồn; mâu thuẫn ghi vào `sources.md` của trận, ghi [CẦN KIỂM TRA] trong kịch bản.
- KHÔNG commit `.env`, API key. Dùng `.env.example` làm mẫu.

## Cách làm việc với chủ dự án (BẮT BUỘC)
- Chủ dự án là NGƯỜI MỚI với Python, JavaScript, dựng video, YouTube. Không giả định kiến thức có sẵn.
- Mọi hướng dẫn phải đánh số từng bước, nói rõ: mở cái gì, bấm vào đâu, gõ lệnh nào (đặt trong khối code để copy), kết quả đúng trông như thế nào, và nếu lỗi thì làm gì.
- Mỗi lần chỉ giao 1 việc nhỏ làm xong được trong 15–30 phút. Hỏi xác nhận kết quả trước khi sang bước tiếp.
- Khi viết code: giải thích ngắn file đó làm gì, cách chạy, và chạy thử trước khi báo xong.
- Mục tiêu cuối: kênh KIẾM TIỀN được và HỢP PHÁP. Mọi đề xuất phải qua `docs/PHAP_LY_KIEM_TIEN.md`; nếu một bước có rủi ro pháp lý hoặc vi phạm chính sách nền tảng, nói rõ trước khi làm.

## Quy ước
- ID trận: `YYYY-MM-DD_HOME-AWAY` (mã 3 chữ), ví dụ `2026-11-01_LIV-ARS`.
- ID cầu thủ: `ho_soao` không dấu, ví dụ `havertz_29`. File avatar: `assets/players/<id>/<bieu_cam>.png`.
- Biểu cảm chuẩn: `binh_thuong`, `an_mung`, `that_vong`, `kinh_ngac`, `tuc_gian`.
- Code: Python 3.11+ cho pipeline, TypeScript cho Remotion. Comment tiếng Việt được.
- Trả lời tôi bằng tiếng Việt, ngắn gọn, đi thẳng vấn đề.
