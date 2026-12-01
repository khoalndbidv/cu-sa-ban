# Tuần 1: video đầu tiên (3/11 → 8/11)

Mục tiêu duy nhất: **đăng được 1 video 45 giây** trận Liverpool 0–1 Arsenal vào Chủ nhật 8/11. Video chưa cần đẹp — cần có để đo phản ứng người xem.

Chia thành 6 buổi, mỗi buổi 30–60 phút. Làm xong buổi nào, tick ô tương ứng trong `TODO.md`.

---

## Buổi 1 (Thứ 3, 30 phút): Chốt tên kênh

1. Mở `docs/persona.md` trong VS Code.
2. Đọc phần persona Cú Sa Bàn. Muốn đổi tên hay tính cách thì sửa trực tiếp, `Ctrl` + `S` để lưu.
3. Kiểm tra tên kênh chưa bị trùng:
   - Vào YouTube, gõ tên kênh dự kiến vào ô tìm kiếm, bấm **Bộ lọc → Kênh**.
   - Làm tương tự trên TikTok.
   - Trùng hoàn toàn với kênh khác → thêm chữ, ví dụ "Cú Sa Bàn Bóng Đá".
4. Ghi tên đã chốt vào dòng đầu `docs/persona.md`.

---

## Buổi 2 (Thứ 4, 45 phút): Tạo Project trên claude.ai

1. Vào <https://claude.ai>, bấm **Projects** ở thanh bên trái → **Create project**.
2. Tên: `Kênh Cú Sa Bàn`.
3. Trong VS Code, mở `prompts/project_instructions.md`, bấm `Ctrl` + `A` (chọn hết) rồi `Ctrl` + `C` (copy).
4. Trên claude.ai, trong Project vừa tạo, tìm mục **Instructions** (hoặc *Set project instructions*), dán vào bằng `Ctrl` + `V`, bấm **Save**.
5. Thêm file vào kiến thức của Project: bấm **Add content / Upload**, chọn `docs/persona.md` và `docs/PHAP_LY_KIEM_TIEN.md`.
6. Kiểm tra: mở cuộc trò chuyện mới trong Project, gõ: `Bạn là ai và kênh này có những quy tắc gì?`

**Kết quả đúng:** Claude trả lời đúng vai biên kịch cho Cú Sa Bàn và nhắc các giới hạn (không xúc phạm, không cá cược, không bịa lời nói).

---

## Buổi 3 (Thứ 5, 45 phút): Tạo tài khoản kênh

Dùng **một Gmail riêng cho kênh**, không dùng email công việc.

**YouTube**
1. Đăng nhập YouTube bằng Gmail của kênh.
2. Bấm ảnh đại diện góc trên phải → **Tạo kênh** (Create a channel).
3. Nhập tên kênh đã chốt. Ảnh đại diện để trống, sẽ thêm sau khi có hình Cú.
4. Vào <https://www.youtube.com/verify> để xác minh bằng số điện thoại (cần để đăng video dài trên 15 phút và đặt thumbnail riêng).

**TikTok**
1. Cài app TikTok trên điện thoại, đăng ký bằng số điện thoại hoặc Gmail của kênh.
2. Đặt tên hiển thị = tên kênh.

**Xác thực:** theo Nghị định 147/2024, tài khoản mạng xã hội tại Việt Nam cần xác thực số điện thoại di động thì mới đăng bài được. Làm theo hướng dẫn trong app nếu được yêu cầu.

---

## Buổi 4 (Thứ 6, 60 phút): Tạo hình nhân vật

Dùng Gemini (gói anh đang có) để tạo ảnh. Tạo **Cú Sa Bàn trước**, cầu thủ sau.

**Cú Sa Bàn: 4 ảnh**
1. Vào <https://gemini.google.com>, mở cuộc trò chuyện mới.
2. Dán prompt sau:

```text
Vẽ nhân vật hoạt hình 2D phong cách flat vector, nét viền đen dày, màu sắc tươi:
một chú cú tròn trịa đeo kính tròn, tay (cánh) cầm thước kẻ gỗ, mặc áo vest nhỏ màu xanh lá.
Toàn thân, nhìn thẳng, nền trắng trơn, không chữ, không logo.
Biểu cảm: bình thường, mỉm cười tự tin.
```

3. Ưng ý thì gõ tiếp: `Giữ nguyên nhân vật, đổi biểu cảm thành: kinh ngạc, mắt tròn xoe`. Lặp lại cho **cười lớn** và **ôm đầu thất vọng**.
4. Tải từng ảnh về (bấm vào ảnh → biểu tượng tải xuống).
5. Tách nền (miễn phí, chạy trên máy; "Auto removal" của CapCut là tính năng trả phí): `python pipeline/tach_nen.py assets/persona` → tạo file `.png` nền trong suốt cạnh file `.jpg`. Trong CapCut dùng file `.png`.
6. Lưu vào `D:\AI\cu-sa-ban\assets\persona\` với tên: `binh_thuong.png`, `kinh_ngac.png`, `cuoi_lon.png`, `om_dau.png`.

**Cầu thủ: biếm họa đầu to, KHÔNG giống ảnh thật**

Prompt mẫu (thay mô tả cho từng người):

```text
Vẽ biếm họa hoạt hình 2D cùng phong cách với chú cú ở trên: đầu to, thân nhỏ,
cầu thủ bóng đá nam cao, tóc vàng ngắn, mặc áo đấu đỏ tay áo trắng KHÔNG logo, KHÔNG số, KHÔNG chữ.
Biểu cảm ăn mừng, hai tay giơ lên. Nền trắng trơn.
```

- Cần cho video này: Havertz (ăn mừng), Rice (bình thường), Alisson (thất vọng). Wirtz và Mac Allister có thể bỏ, dùng chấm tròn màu đỏ trên sa bàn thay thế.
- Lưu vào `assets/players/havertz_29/an_mung.png`, `assets/players/rice_41/binh_thuong.png`, `assets/players/alisson_1/that_vong.png`.

> Vì sao biếm họa phóng đại? Xem mục 2 trong `docs/PHAP_LY_KIEM_TIEN.md`.

---

## Buổi 5 (Thứ 7, 2–3 giờ): Dựng video bằng CapCut

Chi tiết từng thao tác CapCut sẽ có trong `docs/CAPCUT_DUNG_VIDEO.md` (Claude soạn khi anh tới bước này — hỏi Claude Code: *"Hướng dẫn tôi dựng video trong CapCut theo script.md"*).

Tóm tắt các khối cần dựng, theo `matches/2026-11-01_LIV-ARS/script.md`:
1. Tạo dự án mới tỷ lệ **9:16**.
2. Nền: hình sân bóng nhìn từ trên xuống (tạo bằng Gemini: *"sân bóng đá nhìn từ trên xuống, flat vector, màu xanh lá, không chữ"*).
3. Ghép ảnh Cú và cầu thủ, dùng hiệu ứng chuyển động đơn giản (trượt vào, phóng to).
4. Giọng đọc: dùng công cụ đã chốt ở mục 1.8 `docs/PHAP_LY_KIEM_TIEN.md` (Vbee hoặc ElevenLabs gói trả phí), xuất file âm thanh rồi kéo vào CapCut. KHÔNG dùng giọng đọc CapCut (điều khoản thương mại chưa rõ).
5. Phụ đề: dùng tự động tạo phụ đề, kiểm tra lại chính tả tên cầu thủ.
6. Nhạc nền: chỉ dùng nhạc trong thư viện CapCut có ghi cho phép thương mại, hoặc tải từ YouTube Audio Library.
7. Xuất 1080×1920, lưu ra `matches/2026-11-01_LIV-ARS/output.mp4`.

Ghi các cảnh đã dựng vào `docs/scene_catalog.md`.

---

## Buổi 6 (Chủ nhật 8/11, 30 phút): Đăng và ghi số liệu

1. YouTube Studio → **Tạo → Tải video lên** → chọn `output.mp4`.
2. Tiêu đề: chọn 1 trong 3 phương án ở `script.md`. Thêm `#Shorts` vào cuối mô tả.
3. Mô tả: copy phần "Mô tả video" ở `script.md`.
4. Mục **Đối tượng người xem**: chọn *Không, nội dung này không dành cho trẻ em*.
5. Đăng cùng file lên TikTok.
6. Mở `analytics/video_log.csv`, thêm dòng ngày, mã trận, nền tảng, link. Sau 48 giờ và 7 ngày điền tiếp số lượt xem và % thời lượng xem trung bình (YouTube Studio → Số liệu phân tích).

**Xong tuần 1.** Báo lại cho Claude số liệu sau 48 giờ để rút kinh nghiệm cho video 2.
