# TODO

## Giai đoạn 0 — Kiểm chứng (3/11–20/11)
### Cài đặt (một lần) — docs/HUONG_DAN_BAT_DAU.md
- [x] Bước 1–3b: Python, mở dự án, đổi tên _vscode, cài extension
- [x] Bước 4–6: terminal, môi trường .venv, chạy validate.py thành công
- [x] Bước 7: hỏi Claude Code tóm tắt dự án

### Pháp lý trước khi đăng — docs/PHAP_LY_KIEM_TIEN.md
- [x] 1.1 Kiểm tra quy định nội bộ nơi làm việc về thu nhập ngoài giờ
- [x] 1.8 Chọn công cụ giọng đọc có giấy phép thương mại — Vbee xác nhận qua email 03/11/2026
- [x] Mua Vbee gói Tiêu chuẩn (năm), lưu email PDF + hóa đơn vào `docs/giay_phep/` (03/11/2026); giọng HN - Minh Quân

### Tuần 3/11–8/11 → video đầu tiên — docs/TUAN_1_VIDEO_DAU_TIEN.md
- [x] Chốt tên kênh, sửa `docs/persona.md` nếu đổi persona — chốt "Cú Sa Bàn" (03/11/2026)
- [x] Tạo Project "Kênh bóng đá" trên claude.ai, dán `prompts/project_instructions.md`
- [x] Tạo tài khoản YouTube, TikTok cho kênh — YouTube `@cusaban` 03/11; TikTok `@cusaban.official` 04/11/2026
- [x] Tạo avatar: Cú Sa Bàn (4 biểu cảm), Alisson, Rice, Havertz, Wirtz, Mac Allister — xong 03/11/2026 (`.jpg` nền trắng, chưa tách nền)
- [x] Nền sân `assets/stadium/san_doc_1080x1920.png` + tách nền avatar (`pipeline/tach_nen.py`), ghép thử CapCut OK (03/11/2026)
- [x] Xác minh kênh tại youtube.com/verify (03/11/2026)
- [x] Dựng CapCut buổi 1–2: cảnh 1–5 xong (03/11/2026), font Oswald cho mọi chữ
- [x] Dựng CapCut buổi 3A: cảnh 6–7 + phụ đề `phu_de.srt` (`pipeline/tao_phu_de.py`) (03/11/2026)
- [x] Dựng CapCut buổi 3B: nhạc nền "Ruff Money" (YouTube Audio Library), xuất `output.mp4` 1080x1920, 44.9s (03/11/2026)
- [ ] Xuất thêm `output_khong_nhac.mp4` cho TikTok/Facebook (nhạc YouTube Audio Library chỉ dùng trên YouTube)
- [ ] Xem lại `output.mp4` trên điện thoại trước khi đăng
- [x] Đăng YouTube Shorts tối 03/11/2026 (sớm hơn kế hoạch 08/11): https://youtube.com/shorts/ENqcvHuzWbE
- [ ] Tối 05/11: điền số liệu 48h video 1 vào `analytics/video_log.csv`
- [ ] Tối 06/11: điền số liệu 48h video 2

### Tự động hóa (mốc rút ngắn — xem CLAUDE.md)
- [x] Vbee API: `pipeline/tts_vbee.py` xuất giọng tự động, chạy thử OK (03/11/2026)
- [x] Cài Node.js → Remotion trong `render/` + `pipeline/render.py` đọc `scene_graph.json` → `output_remotion.mp4` (03/11/2026, sớm hơn mục tiêu 15/11)
- [x] Chủ dự án duyệt `output_remotion.mp4`: ĐẠT (03/11/2026) → từ video 2 bỏ CapCut
- [x] Gemini API key trong `.env` (03/11/2026) — vẽ ảnh KHÔNG có gói miễn phí; chủ dự án chọn tự động bằng API (bỏ vẽ tay); chi phí xem `docs/CHI_PHI.md`
- [x] 09/11/2026: bật thanh toán Gemini API — Tier 1, **trả trước 150.000đ**, Auto-reload TẮT (hết tiền thì API dừng = giới hạn cứng). Credit hết hạn 1 năm, không hoàn. Dự án GCP + khóa API lưu trong `.env` (không public)
- [x] 09/11/2026: `pipeline/tao_avatar.py` chạy được (Gemini `gemini-3.1-flash-image`, mô tả trong `assets/players/mo_ta.json`, tối đa 10 ảnh/lần). Đã vẽ 8 avatar cho MU–Villa (10 lượt gọi ≈ 17.000đ)
- [x] 09/11/2026: Video 3 `2026-11-08_MUN-AVL` (MU 4–4 Villa) đăng YouTube: https://youtube.com/shorts/ctmcowUxa0M — TikTok chờ kháng nghị
- [x] 11/11/2026: Video 4 `2026-11-10_VIE-THA` (U23 VN 3–0 Thái Lan, ngoài phạm vi Ngoại hạng Anh — thử nghiệm kéo người xem VN) đăng YouTube 11/11/2026: https://youtube.com/shorts/uE4ZXX1CmOc — TikTok: đăng output_tiktok.mp4; 3 avatar ≈ 5.100đ
- [x] 15/11/2026: Video `2026-11-14_VIE-QAT` (U23 VN 1–1 Qatar, vô địch; video đầu tiên có tiếng động bàn thắng) đăng YouTube 15/11/2026: https://youtube.com/shorts/9DqfSOTHhHo — 1 ảnh tư thế ≈ 1.700đ
- [ ] Tối 17/11: số liệu 48h video VIE-QAT vào `analytics/video_log.csv` (so với VIE-SIN không có tiếng động: % xem, lượt xem)
- [ ] 26/11/2026: Video `2026-11-22_LIV-MUN` (Liverpool 4–0 MU) — render xong; 4 tư thế Wirtz ≈ 6.800đ → chờ chủ dự án xem + đăng (`dang_bai.md`)
- [ ] Sau 19:30 11/11: đăng + ghim bình luận câu hỏi trên trang xem video dài 1
- [ ] Sau 19:30 13/11: số liệu 48h video dài 1 (https://youtu.be/Oi8dQkxVBM0) — Thời lượng xem TB, % xem, đường giữ chân, CTR ảnh bìa
- [x] 13/11: video 5 Singapore 1–0 (đánh gót) đã đăng https://youtube.com/shorts/uUM96La36ko
- [ ] 15/11 tối: số liệu 48h video 5 (Singapore) — đánh gót chuyển động có giữ chân hơn sa bàn tĩnh không
- [x] 14/11 sau 21h: Shorts chung kết U23 VN – Qatar → đăng 15/11 (xem dòng VIE-QAT)
- [ ] 13/11 tối: số liệu 48h video 4 (U23) — so với video 3 để xem nội dung bóng đá Việt Nam có giữ chân tốt hơn không
- [x] 11/11: số liệu 48h video 3 — 1.225 view, Ở lại xem 55,3% (< 60%), avg 0:22/0:50, +3 đăng ký
- Số liệu video 2 (đến 07/11): Ở lại xem 43,8%, xem TB 0:19/0:45 (44,1%); đường giữ chân sụt mạnh giây 5–9 (cảnh bối cảnh). Video 1: 55,6%.
- Quyết định 09/11/2026 (chủ dự án): CHƯA đổi định dạng. Mốc xét lại: nếu "Ở lại xem" của video 3 và 4 đều < 60% → thử bản ~30s (1 khoảnh khắc + bài học, bỏ cảnh bối cảnh riêng)
- [ ] Claude API key + nạp ~10 USD
- [ ] Bot Telegram để duyệt
- [ ] YouTube Data API (OAuth + gửi audit)
- [ ] Code: `tao_avatar.py`, biên kịch tự động (Claude API + web search), `lam_video.py` chạy cả quy trình, duyệt qua Telegram
- [x] Video 2: MU 3–2 Roma (Cúp C1), đăng 04/11/2026 — https://youtube.com/shorts/xM73Ea6Yh0Y (sớm hơn mốc 09/11)
- [ ] TikTok bị chặn bài ("Spam and Deceptive Account Behaviours", kháng nghị đang chờ, 04/11). Chờ kết quả kháng nghị; mỗi ngày dùng app 15–20 phút như người xem; 11/11 đổi Tên hiển thị thành "Cú Sa Bàn • Fan bóng đá"; thêm bio kênh fan khi hết khóa bảo mật — 11/11/2026: kiểm tra ảnh chụp: Tên vẫn là "Cú Sa Bàn" (chưa có "Fan"), chưa có tiểu sử → đây là lỗi chính theo đúng câu trong thông báo vi phạm
- [ ] Sáng 05/11: thêm SĐT cho TikTok (04/11 bị khóa "lý do bảo mật" do đổi nhiều cài đặt; Nghị định 147 bắt buộc) → đăng bản nháp video 2 (`output_tiktok.mp4`, đã tắt phụ đề tự động). Nếu số đang gắn TikTok cá nhân → mua SIM riêng cho kênh
- [x] TikTok: Name "Cú Sa Bàn" + ảnh đại diện Cú (04/11)
- [ ] Video 3: trận Ngoại hạng Anh cuối tuần 07–08/11 — thiết kế theo TikTok (vùng an toàn, hook 2 giây)
- [ ] **30/11: so sánh TikTok và YouTube** (≈10 video): view 48h trung bình, follower mới, % xem hết → quyết định phân bổ công sức
- [ ] API-Football key → `fetch_match.py` (mục tiêu 30/11)

### Chiến lược (thảo luận 11/11/2026, tham khảo kênh Motion Football)
- [x] Shorts giữ định dạng recap; phân tích "vì sao" chỉ cho video dài
- [x] Thử 1 video dài 16:9 trước 25/11/2026 — chủ đề C "Park Hang-seo và hàng thủ 5 người" (`long/2026-11_park-5-hau-ve/dan_y.md`, ĐÃ ĐĂNG 11/11/2026: https://youtu.be/Oi8dQkxVBM0)
- [ ] Vai trò Cú (toàn màn hình hay góc nhỏ): quyết sau khi làm thử
- [x] 11/11/2026: bàn thắng chuyển động vào render.py (lớp `ban_thang`, `render/src/BanThang.tsx` dùng chung dọc/ngang); bản thử `matches/_thu_shorts/thu_ban_thang.mp4`
- [ ] Chủ dự án duyệt ngân sách tháng (docs/CHI_PHI.md, ~300.000đ hiện tại / ~500.000đ khi tự động)
- Facebook Reels: chưa làm (quyết định 11/11/2026)
- theAnalyst (Opta): KHÔNG cào tự động (chặn bot Cloudflare + dữ liệu Opta có bản quyền); chỉ đọc bài, trích số liệu lẻ, ghi "Opta Analyst" + link

### Tuần 9/11–15/11
- [ ] Video 2 và 3 (chọn trận vòng 10)
- [ ] Ghi lại các cảnh đã dựng vào `docs/scene_catalog.md` (bản thiết kế cho Remotion)

### 16/11–20/11
- [ ] Xét cổng: retention > 60% ở ít nhất 1 video?

## Giai đoạn 1 — Dữ liệu và kịch bản (21/11–27/11 · Ch.1–6)
- [ ] Đăng ký API-Football, điền `.env`
- [ ] Hoàn thiện `pipeline/fetch_match.py`
- [ ] Prompt chuẩn hóa → `play_by_play.json` đúng schema
- [ ] Chạy thử 20 trận, chấm độ chính xác

## Lộ trình nâng cấp (đề xuất của Claude, chủ dự án đã cho phép đề xuất cả phương án trả phí)
Định hướng dài hạn của chủ dự án: thêm góc nhìn cầu thủ và series video dài về cuộc đời cầu thủ.
- [x] Bậc 1 phần A (04/11/2026): `render/src/SaBan.tsx`. Sa bàn vẽ bằng SVG: mũi tên tự vẽ, bóng chạy theo mũi tên có `"bong": true`, tỷ số bật lên + rung, avatar nhảy/thở, chữ bật lên. Video xuất chuẩn yuv420p.
- [ ] Bậc 1 phần B: chuyển cảnh, rung khi ghi bàn cho cả màn hình, hiệu ứng thẻ đỏ, đếm tỷ số.
- [ ] (gốc) Bậc 1 (tháng 11, ~0đ): chuyển động trong Remotion. Chấm cầu thủ và bóng chạy theo mũi tên, mũi tên tự vẽ dần, avatar nhún/lắc, chữ bật lên, chuyển cảnh.
- [ ] Bậc 2 (tháng 12): avatar có cử động. Tách avatar thành các phần (đầu, thân, tay) hoặc dùng Rive/Spine để có chớp mắt, khẩu hình theo giọng, ăn mừng.
- [ ] Bậc 3 (thử nghiệm, trả phí): AI image-to-video (Veo/Kling/Runway) tạo đoạn 3–5 giây từ avatar. Rủi ro: chi phí, khó giữ nhân vật đồng nhất, và phải gắn nhãn AI nếu trông giống thật. Tra giá trước khi làm.
- [ ] Định dạng mới: "Góc nhìn cầu thủ" (cầu thủ kể theo ngôi thứ nhất). Pháp lý: KHÔNG bịa lời người thật, phải ghi rõ "tái hiện/giả định" → xem PHAP_LY mục 2.
- [ ] Định dạng mới: series dài "Cuộc đời cầu thủ" (5–10 phút/tập trên YouTube, bản cắt trên 1 phút cho TikTok). Video dài trên YouTube kiếm tiền tốt hơn Shorts nhiều lần. Pháp lý: chỉ dùng dữ kiện công khai có nguồn, không đời tư nhạy cảm, không bôi nhọ.