# Nguồn tham khảo đã đánh giá

Mỗi khi chủ dự án gửi link (kênh, công cụ, thư viện), Claude đánh giá theo 4 câu: **Áp dụng được gì? Có ngược quy tắc (CLAUDE.md, PHAP_LY_KIEM_TIEN.md) không? Chi phí? Kết luận.** Ghi 1 dòng vào bảng dưới để không đánh giá lại.

| Ngày | Nguồn | Loại | Áp dụng được | Vướng / rủi ro | Kết luận |
|---|---|---|---|---|---|
| 11/11/2026 | Motion Football (YouTube `@MotionFootballHQ`, Facebook Reels) | Kênh phân tích chiến thuật hoạt hình | Sa bàn nghiêng 3D, máy quay lia/zoom, chữ động, ô số liệu, video dài kể chuyện "không lỗi thời" (video 30k view trên kênh 719 sub) | Họ có vị trí cầu thủ chính xác (ta không có dữ liệu tracking); họ dùng ảnh giống thật (ta cấm) | ✅ Đã áp dụng: video dài 1 (Park Hang-seo), sa bàn 3D trong `render/src/VideoDai.tsx` |
| 11/11/2026 | theAnalyst.com (Opta Analyst) | Bài phân tích + số liệu Opta | Số liệu lẻ cho video dài | Chặn bot (Cloudflare); dữ liệu Opta có bản quyền | ⚠️ Chỉ đọc tay, trích số lẻ, ghi "Opta Analyst" + link. Không cào |
| 11/11/2026 | Ultralytics YOLO (github.com/ultralytics/ultralytics) | Thư viện nhận diện/tracking/pose | Lấy vị trí cầu thủ từ video trận; tìm điểm chạm trên ảnh tư thế | Xử lý video trận = trái quy tắc "không xử lý video có bản quyền"; AGPL-3.0 → dùng kinh doanh (kể cả nội bộ) cần Enterprise License | ❌ Bỏ qua (chủ dự án đồng ý 11/11/2026). Nếu cần pose trên ảnh tự vẽ: cân nhắc MediaPipe (Apache-2.0) |
| 11/11/2026 | YouTube Audio Library | Nhạc nền | 9 bài không lời/ít lời, tự chọn theo không khí | Chỉ dùng cho bản YouTube | ✅ Đã áp dụng: `assets/music/` |
