# Cú Sa Bàn — kênh bóng đá hoạt hình

Recap trận đấu bằng hoạt hình sa bàn 2D + avatar chibi, người dẫn Cú Sa Bàn.

## Bắt đầu
1. Làm theo `docs/HUONG_DAN_BAT_DAU.md` (cài đặt một lần, khoảng 45 phút).
2. Làm video đầu tiên theo `docs/TUAN_1_VIDEO_DAU_TIEN.md`.
3. Mọi việc liên quan kiếm tiền phải qua `docs/PHAP_LY_KIEM_TIEN.md`.
4. Không biết làm gì tiếp: hỏi Claude Code *"Việc tiếp theo là gì?"*.

## Cấu trúc
| Thư mục | Nội dung |
|---|---|
| `docs/` | Persona, style guide, kế hoạch |
| `prompts/` | Instructions cho Project Claude, prompt từng bước pipeline |
| `schemas/` | JSON Schema — hợp đồng dữ liệu giữa các khối |
| `matches/<id>/` | Mỗi trận một thư mục: dữ liệu, kịch bản, nguồn, video |
| `assets/` | Avatar cầu thủ, persona, màu áo, sân, mẫu hành động |
| `pipeline/` | Script Python: lấy dữ liệu, chuẩn hóa, viết kịch bản |
| `render/` | Project Remotion (Giai đoạn 3) |
| `analytics/` | Log số liệu video theo tuần |

## Quy trình mỗi trận (vòng 1 — làm tay)
1. Tạo thư mục `matches/<id>/` (copy từ trận mẫu).
2. Điền `match.json` + `sources.md` (≥ 2 nguồn).
3. Dán dữ kiện vào Project Claude → nhận kịch bản → lưu `script.md`.
4. Dựng CapCut theo bảng cảnh → xuất `output.mp4` (không commit file video).
5. Đăng, ghi số liệu vào `analytics/video_log.csv` sau 48 giờ và 7 ngày.
