# Chi phí vận hành tự động (ước tính 03/11/2026, 1 USD ≈ 26.000đ)

## Đơn giá đã tra
| Dịch vụ | Dùng cho | Đơn giá | Nguồn |
|---|---|---|---|
| Claude API — Opus 5.5 | Tra dữ kiện + viết kịch bản + JSON | $4 / $20 mỗi 1M token vào/ra; web search ~$10/1.000 lượt | Anthropic |
| Gemini API — Nano Banana 2 (`gemini-3.1-flash-image`) | Vẽ avatar | $0,067/ảnh (bản Lite $0,034) — KHÔNG có gói miễn phí | aistudio.google.com/docs/pricing |
| Gemini API — `gemini-flash-lite-latest` | Chuẩn hóa dữ liệu | Có gói miễn phí | đã chạy thử |
| Vbee API | Giọng đọc | Gói Tiêu chuẩn 359.000đ/năm (63.000 điểm API); mua thêm 15.000đ/50.000 điểm | Vbee |
| Remotion | Dựng video | Miễn phí (cá nhân) | remotion.dev |
| YouTube Data API, Telegram Bot | Đăng bài, duyệt | Miễn phí | |
| API-Football | Dữ liệu trận | Gói miễn phí giới hạn mùa giải [CẦN KIỂM TRA giá gói trả phí] | |

## Mỗi video (45 giây)
| Hạng mục | Ước tính |
|---|---|
| Claude: ~30k token vào, ~5k ra, ~10 lượt tìm kiếm | ~$0,32 ≈ 8.500đ |
| Avatar mới: ~3 ảnh (giảm dần khi thư viện đầy) | ~$0,20 ≈ 5.000đ |
| Giọng Vbee: ~900 điểm | ~300đ |
| **Tổng** | **~14.000đ/video** (về sau ~9.000đ khi ít cầu thủ mới) |

## Mỗi tháng
| Nhịp đăng | Biến đổi | Cố định | Tổng |
|---|---|---|---|
| 3 video/tuần (~13) | ~180.000đ | Vbee ~30.000đ | **~210.000đ** |
| 1 video/ngày (30) | ~420.000đ | Vbee ~30.000đ + mua thêm điểm ~15.000đ | **~465.000đ** |
| Tùy chọn: máy chủ chạy 24/7 (VPS) | | ~150.000đ | |
| Tùy chọn: API-Football trả phí | | [CẦN KIỂM TRA] | |

## Mở rộng 20 đội Ngoại hạng Anh
Vẽ khi cần, không vẽ trước. Nếu vẽ hết ~300 cầu thủ × 3 biểu cảm = 900 ảnh ≈ $60 ≈ 1.600.000đ (một lần, rải theo thời gian).

## Kiếm tiền YouTube (để đối chiếu)
- Điều kiện YPP (Shorts): 1.000 người đăng ký + 10 triệu lượt xem Shorts trong 90 ngày.
- Doanh thu quảng cáo Shorts thấp; cần hàng trăm nghìn lượt xem/tháng mới bù chi phí ~465.000đ. [CẦN KIỂM TRA RPM thực tế của kênh sau khi bật kiếm tiền]

## Ngân sách tháng — ĐÃ DUYỆT 11/11/2026
Giả định: 15 Shorts/tháng (3–4/tuần, định dạng recap giữ nguyên) + 2 video dài/tháng (8–12 phút, phân tích). 1 USD ≈ 26.000đ.

| Hạng mục | Cách tính | Tháng |
|---|---|---|
| Shorts — vẽ cầu thủ (2 avatar mới + 3–4 tư thế động người ghi bàn) | ~9.400đ × 15 | 141.000đ |
| Video dài — hình minh họa Gemini (chân dung, sân, bản đồ) | ~20 ảnh × 1.700đ × 2 | 68.000đ |
| Vbee — điểm mua thêm (Shorts 13.500 + video dài 18.000 điểm/tháng; gói năm chỉ ~5.250 điểm/tháng) | 1 gói 50.000 điểm | 15.000đ |
| Vbee gói năm (đã trả 359.000đ, chia 12) | cố định | 30.000đ |
| Dữ liệu: API-Football gói miễn phí (100 lượt/ngày) + theAnalyst đọc tay, ghi nguồn | | 0đ |
| Dự phòng vẽ lại (~20%) | | 45.000đ |
| **Tổng khi Claude Code còn làm tra cứu/kịch bản (hiện tại)** | | **~300.000đ** |
| Claude API — khi chạy tự động hoàn toàn (mốc 30/11): Shorts ~8.500đ × 15 + video dài ~34.000đ × 2 | | +196.000đ |
| **Tổng khi tự động hoàn toàn** | | **~500.000đ** |

Giới hạn cứng (không thể vượt): Gemini trả trước, Auto-reload TẮT; Claude API đặt giới hạn chi tiêu tháng $10 trong Console; Vbee chỉ mua gói khi hết điểm.
Chưa đưa vào: API-Football Pro ($19/tháng ≈ 500.000đ, 7.500 lượt/ngày — giá theo RapidAPI, chưa xác nhận trên trang chính thức). Chỉ đề xuất khi gói miễn phí không đủ.

Quy tắc (chủ dự án, 11/11/2026): mọi khoản chi mới / cài hạn mức phải có hướng dẫn từng bước trước khi làm; KHÔNG bật tự động thanh toán, tự gia hạn, tự nạp. Claude nhắc khi hết hạn mức và đầu mỗi tháng.

## Theo dõi chi (cập nhật mỗi lần chi)
| Ngày | Dịch vụ | Việc | Số tiền | Ghi chú |
|---|---|---|---|---|
| 09/11/2026 | Gemini | Nạp trả trước | 150.000đ | Auto-reload TẮT, hết hạn 1 năm |
| 09/11/2026 | Gemini | 8 avatar MU–Villa | ~17.000đ | |
| 11/11/2026 | Gemini | 3 avatar U23 + bộ đầu Minh Tâm + 4 tư thế | ~13.600đ | |
| 11/11/2026 | Gemini | Video dài Park: 11 biếm họa (2 vẽ lại) + 7 tư thế | ~30.600đ | |
| 11/11/2026 | Vbee | Video dài Park: 43 cảnh | 5.037 điểm (trong gói năm) | |
| 11/11/2026 | Gemini | Vẽ lại ông Park (sai đặc điểm) | ~3.400đ | |
| 13/11/2026 | Gemini | Trận Singapore: Williams thất vọng + Bảo Long 5 ảnh | ~10.200đ | |
| 13/11/2026 | Vbee | Trận Singapore: 7 cảnh | ~740 ký tự (trong gói năm) | |
| | | **Ước tính số dư Gemini** | **~74.800đ** | chủ dự án kiểm tra số thật trong AI Studio → Billing |

Chu kỳ tiếp theo: **01/12/2026** — tổng kết chi tháng 11, nhắc chủ dự án.
Lịch nhắc: Google Calendar của Gmail kênh ("Cú Sa Bàn: tổng kết chi tiêu tháng"), 9:00 ngày 1 hằng tháng, đến 01/12/2027 → tháng 11/2027 nhắc chủ dự án tạo lại.
