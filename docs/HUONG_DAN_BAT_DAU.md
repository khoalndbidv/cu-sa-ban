# Hướng dẫn bắt đầu (dành cho người mới)

Làm lần lượt từ trên xuống. Mỗi bước có **Kết quả đúng** để anh tự kiểm tra. Bước nào lỗi thì dừng lại, chụp màn hình gửi Claude.

Tổng thời gian: khoảng 45 phút, chỉ làm một lần.

---

## Bước 1. Cài Python (10 phút)

Python là ngôn ngữ chạy các script tự động trong thư mục `pipeline/`.

1. Mở trình duyệt, vào <https://www.python.org/downloads/>.
2. Bấm nút vàng **Download Python 3.x.x** (bản mới nhất).
3. Mở file vừa tải (`python-3.x.x-amd64.exe`).
4. **Quan trọng:** ở màn hình đầu tiên, tick ô **Add python.exe to PATH** ở dưới cùng. Quên bước này thì các lệnh sau sẽ không chạy.
5. Bấm **Install Now**, chờ chạy xong, bấm **Close**.

**Kết quả đúng:** ở Bước 4 anh sẽ kiểm tra lại bằng lệnh `python --version`.

> Đã cài Python từ trước? Vẫn làm Bước 4 để kiểm tra. Nếu hiện `Python 3.10` trở lên là được.

---

## Bước 2. Mở dự án trong VS Code (2 phút)

1. Mở VS Code.
2. Menu **File → Open Folder…**
3. Chọn `D:\AI\cu-sa-ban` → bấm **Select Folder**.
4. Nếu hiện hộp thoại *"Do you trust the authors of the files in this folder?"* → bấm **Yes, I trust the authors**.

**Kết quả đúng:** cột bên trái (Explorer) hiện các thư mục `assets`, `docs`, `matches`, `pipeline`… và file `CLAUDE.md`, `README.md`, `TODO.md`.

> Lưu ý: dự án này mở **riêng một cửa sổ VS Code**, không mở chung với `noc-lap`. Như vậy Claude Code chỉ đọc file của dự án kênh.

---

## Bước 3. Kích hoạt cấu hình VS Code (2 phút)

Thư mục `_vscode` chứa cấu hình cho dự án (danh sách extension cần cài, cách kiểm tra file JSON). VS Code chỉ đọc nó khi tên là `.vscode` (có dấu chấm ở đầu), nên anh cần đổi tên một lần.

1. Ở cột Explorer bên trái VS Code, **chuột phải** vào thư mục `_vscode`.
2. Chọn **Rename** (hoặc bấm phím `F2`).
3. Xóa tên cũ, gõ đúng: `.vscode` (dấu chấm, rồi chữ vscode, không có dấu gạch dưới).
4. Bấm `Enter`.

**Kết quả đúng:** thư mục hiện tên `.vscode`, bên trong có `extensions.json` và `settings.json`.

**Nếu lỗi** *"A file or folder .vscode already exists"*: bấm vào thư mục `.vscode` có sẵn, kéo 2 file trong `_vscode` thả vào đó, chọn **Replace**, rồi xóa thư mục `_vscode` trống.

---

## Bước 3b. Cài extension được gợi ý (3 phút)

Extension là "phần mở rộng" giúp VS Code hiểu Python, JSON, Markdown.

0. Đóng VS Code rồi mở lại (**File → Exit**, mở VS Code, nó sẽ tự mở lại thư mục `cu-sa-ban`). Việc này để VS Code đọc cấu hình vừa kích hoạt.

1. Góc dưới bên phải sẽ hiện thông báo *"Do you want to install the recommended extensions…?"* → bấm **Install**.
2. Nếu không thấy thông báo: bấm biểu tượng 4 ô vuông ở thanh bên trái (Extensions), gõ `@recommended` vào ô tìm kiếm, bấm **Install** cho từng mục trong nhóm *Workspace Recommendations*.

**Kết quả đúng:** trong danh sách extension có *Python*, *Claude Code*, *Markdown All in One*, *Rainbow CSV*.

---

## Bước 4. Mở Terminal và kiểm tra Python (2 phút)

Terminal là cửa sổ để gõ lệnh.

1. Menu **Terminal → New Terminal** (hoặc phím tắt `Ctrl` + `` ` ``, phím ` nằm dưới phím Esc).
2. Một khung hiện ở dưới màn hình, dòng cuối có dạng `PS D:\AI\cu-sa-ban>`.
3. Gõ lệnh sau rồi Enter:

```powershell
python --version
```

**Kết quả đúng:** hiện `Python 3.1x.x`.

**Nếu lỗi:**
- Hiện *"Python was not found"* hoặc mở ra Microsoft Store → Python chưa vào PATH. Cài lại Bước 1, nhớ tick **Add python.exe to PATH**, rồi **tắt hẳn VS Code và mở lại**.

---

## Bước 5. Tạo môi trường Python riêng cho dự án (5 phút)

Môi trường riêng (`.venv`) giữ các thư viện của dự án tách khỏi máy, không ảnh hưởng chương trình khác.

1. Bấm `Ctrl` + `Shift` + `P` → ô lệnh hiện ở trên cùng.
2. Gõ `Python: Create Environment` → chọn dòng đó.
3. Chọn **Venv**.
4. Chọn bản Python vừa cài (dòng có chữ *Global*).
5. Hiện danh sách file → tick **requirements.txt** → bấm **OK**.
6. Chờ khoảng 1 phút. Góc dưới bên phải báo hoàn tất.

**Kết quả đúng:** cột Explorer có thêm thư mục `.venv`.

7. Đóng terminal cũ (biểu tượng thùng rác ở khung terminal), mở terminal mới (**Terminal → New Terminal**).

**Kết quả đúng:** dòng lệnh có `(.venv)` ở đầu: `(.venv) PS D:\AI\cu-sa-ban>`.

**Nếu lỗi** *"running scripts is disabled on this system"* (chữ đỏ khi mở terminal):
- Không sao, không cần sửa cài đặt máy. Ở các bước sau, thay chữ `python` bằng `.venv\Scripts\python.exe`. Ví dụ: `.venv\Scripts\python.exe pipeline/validate.py matches/2026-11-01_LIV-ARS`.

---

## Bước 6. Chạy thử script kiểm tra dữ liệu (2 phút)

Script này đọc dữ liệu trận Liverpool–Arsenal và kiểm tra có đúng định dạng, đủ nguồn không.

```powershell
python pipeline/validate.py matches/2026-11-01_LIV-ARS
```

**Kết quả đúng:**

```text
Kiểm tra 2026-11-01_LIV-ARS
  ✓  play_by_play.json
  ⚠  mâu thuẫn: Sút trúng đích Liverpool: Sportradar 2, Opta/ESPN 0 — dùng 0
  ⚠  mâu thuẫn: Số áo cầu thủ trong player_id là tạm, cần kiểm tra lại
  -  scene_graph.json: chưa có
```

Dấu ✓ là đạt, ⚠ là cảnh báo cần người kiểm tra, ✗ là lỗi phải sửa.

**Nếu lỗi** *"No module named jsonschema"* → môi trường chưa có thư viện. Chạy:

```powershell
python -m pip install -r requirements.txt
```

rồi chạy lại lệnh kiểm tra.

---

## Bước 7. Làm quen Claude Code trong dự án (5 phút)

1. Bấm biểu tượng Claude ở thanh bên trái (hoặc góc trên bên phải của khung soạn thảo).
2. Gõ câu sau và Enter:

```text
Đọc CLAUDE.md và TODO.md. Tóm tắt dự án trong 3 câu và cho tôi biết việc đầu tiên cần làm hôm nay.
```

**Kết quả đúng:** Claude trả lời đúng tên kênh Cú Sa Bàn, nhắc mốc 08/11 và việc đầu tiên trong `TODO.md`.

Từ giờ, mỗi lần mở dự án, anh chỉ cần hỏi Claude Code *"Việc tiếp theo là gì?"*. File `CLAUDE.md` đã dặn Claude hướng dẫn anh từng bước.

---

## Xong phần cài đặt

Tiếp theo: làm video đầu tiên theo `docs/TUAN_1_VIDEO_DAU_TIEN.md`.

Tick ô đầu tiên trong `TODO.md` bằng cách đổi `- [ ]` thành `- [x]` rồi `Ctrl` + `S` để lưu.
