# Thư viện cầu thủ (MVP: Liverpool + Arsenal, 20 người)

Chọn theo đội hình ra sân 01/11/2026 (WhoScored, Sky Sports, This Is Anfield) + Saka, Gyökeres (trụ cột Arsenal).
Số áo Arsenal theo arsenal.com (2026/27). Số áo Liverpool là tạm theo mùa 2025/26 [CẦN KIỂM TRA].
Saliba (Arsenal) đang chấn thương dài hạn → làm sau.

Mỗi người 3 biểu cảm: `binh_thuong`, `an_mung`, `that_vong`. Lưu vào `assets/players/<id>/<bieu_cam>.jpg`, sau đó chạy:
`python pipeline/tach_nen.py assets/players`

## Đã có (5)
| ID | Cầu thủ | CLB | Biểu cảm đã có |
|---|---|---|---|
| alisson_1 | Alisson | LIV | that_vong |
| wirtz_7 | Wirtz | LIV | kinh_ngac |
| macallister_10 | Mac Allister | LIV | that_vong |
| rice_41 | Rice | ARS | binh_thuong |
| havertz_29 | Havertz | ARS | an_mung |

## Cần làm (15)
| Buổi | ID | Cầu thủ | CLB | Mô tả dùng trong prompt (KHÔNG ghi tên thật) |
|---|---|---|---|---|
| 1 | saka_7 | Saka | ARS | cầu thủ chạy cánh trẻ, da màu nâu sẫm, tóc đen cắt ngắn sát, nụ cười tươi |
| 1 | odegaard_8 | Ødegaard | ARS | tiền vệ dáng gầy, da trắng, tóc nâu nhạt chải gọn, mặt điềm tĩnh |
| 1 | gyokeres_14 | Gyökeres | ARS | tiền đạo vạm vỡ, da trắng, tóc nâu đậm vuốt ngược, râu quai nón rậm |
| 1 | vandijk_4 | Van Dijk | LIV | trung vệ rất cao to, da nâu sẫm, tóc đen ngắn, râu quai nón tỉa gọn |
| 1 | isak_9 | Isak | LIV | tiền đạo rất cao, dáng gầy, da nâu, tóc đen ngắn |
| 2 | raya_1 | Raya | ARS | thủ môn, da sáng, tóc đen ngắn, râu quai nón đen; áo thủ môn màu XANH DƯƠNG trơn, đeo găng |
| 2 | gabriel_6 | Gabriel | ARS | trung vệ rất cao, vạm vỡ, da nâu sáng, tóc đen ngắn, râu quai nón |
| 2 | szoboszlai_8 | Szoboszlai | LIV | tiền vệ cao, da trắng, tóc vàng vuốt ngược bóng, mặt nhẵn |
| 2 | gakpo_18 | Gakpo | LIV | tiền đạo cao gầy, da nâu sẫm, tóc đen ngắn, râu lún phún |
| 2 | kerkez_6 | Kerkez | LIV | hậu vệ trái, da trắng, tóc nâu đậm, cánh tay có hình xăm |
| 3 | madueke_20 | Madueke | ARS | cầu thủ chạy cánh trẻ, da nâu sẫm, tóc đen cắt ngắn, dáng nhanh nhẹn |
| 3 | timber_12 | Timber | ARS | hậu vệ, da nâu sẫm, tóc đen ngắn, dáng chắc |
| 3 | calafiori_33 | Calafiori | ARS | hậu vệ, da trắng, tóc đen dài buộc sau gáy, râu quai nón |
| 3 | guimaraes_39 | Bruno Guimarães | ARS | tiền vệ, da nâu sáng, tóc đen xoăn, râu quai nón |
| 3 | barcola_00 | Barcola | LIV | cầu thủ chạy cánh trẻ, dáng gầy, da nâu sẫm, tóc đen cắt ngắn (số áo [CẦN KIỂM TRA]) |

## Màu áo (chỉ màu, KHÔNG logo, KHÔNG số, KHÔNG chữ)
- Arsenal: áo đỏ, tay áo trắng, quần trắng.
- Liverpool: áo đỏ toàn bộ (cả tay áo), quần đỏ.
- Thủ môn Liverpool: vàng chanh. Thủ môn Arsenal: xanh dương.

## Prompt mẫu
Mở 1 cuộc trò chuyện Gemini MỚI cho mỗi cầu thủ, đính kèm ảnh `assets/players/rice_41/binh_thuong.jpg` làm mẫu phong cách, rồi dán:

```text
Vẽ biếm họa hoạt hình 2D CÙNG PHONG CÁCH với ảnh mẫu đính kèm: đầu to, thân nhỏ, nét viền đen dày, flat vector.
Nhân vật: [MÔ TẢ]. Mặc [MÀU ÁO], KHÔNG logo, KHÔNG số, KHÔNG chữ.
Biểu cảm bình thường, tự tin, đứng thẳng. Toàn thân, nền trắng trơn, không bóng đổ.
Phóng đại kiểu biếm họa, không vẽ giống ảnh thật.
```
Rồi lần lượt:
```text
Giữ nguyên nhân vật, đổi thành: ăn mừng, cười lớn, hai tay giơ cao
```
```text
Giữ nguyên nhân vật, đổi thành: thất vọng, hai tay ôm đầu
```
