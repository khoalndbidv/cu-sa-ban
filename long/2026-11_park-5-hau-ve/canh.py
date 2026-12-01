"""Định nghĩa hình ảnh từng cảnh của video dài (sa bàn + lớp phủ). Chạy: python canh.py → canh.json

Toạ độ sân: x 0..105 (Việt Nam phòng ngự khung thành TRÁI, x=0), y 0..68.
t trong keyframe = 0..1 theo độ dài cảnh (độ dài lấy từ file giọng).
"""
import json
from pathlib import Path

GK = (3, 34)
HV4 = [(18, 12), (18, 27), (18, 41), (18, 56)]
TV4 = [(36, 12), (36, 27), (36, 41), (36, 56)]
TD2 = [(52, 28), (52, 40)]
# 3-4-3 khi có bóng
CB3 = [(20, 22), (18, 34), (20, 46)]
WB_LEN = [(48, 6), (48, 62)]
CM2 = [(36, 28), (36, 40)]
FW3 = [(64, 18), (68, 34), (64, 50)]
# 5-4-1 khi phòng ngự
HV5 = [(16, 8), (15, 21), (14, 34), (15, 47), (16, 60)]
TV4_THAP = [(30, 14), (29, 28), (29, 40), (30, 54)]
FW1 = [(45, 34)]


def q(doi, *kf, ten=None, to=False, noi=False, hien=None):
    """kf: (t, x, y) hoặc (x, y) nếu đứng yên."""
    o = [list(k) if len(k) == 3 else [0, k[0], k[1]] for k in kf]
    d = {"doi": doi, "o": o}
    if ten: d["ten"] = ten
    if to: d["to"] = True
    if noi: d["noi"] = True
    if hien is not None: d["hien"] = hien
    return d


def doi_hinh(vt, doi="vn", **kw):
    return [q(doi, p, **kw) for p in vt]


def chuyen(tu, den, t0, t1, doi="vn", ten=None, noi=False):
    """Danh sách quân di chuyển từ đội hình tu → den (cùng số người)."""
    return [q(doi, (t0, a[0], a[1]), (t1, b[0], b[1]), ten=(ten[i] if ten else None), noi=noi) for i, (a, b) in enumerate(zip(tu, den))]


DOI_THU_TAN_CONG = [(30, 20), (30, 48), (22, 30), (24, 40), (40, 34)]
CU = lambda bc="binh_thuong", goc="phai": {"loai": "cu", "bieu_cam": bc, "goc": goc}
CHU = lambda chu, y, co, mau="#FFE600", t0=0.0, t1=1.0, nen=False, x=0.5: {"loai": "chu", "chu": chu, "x": x, "y": y, "co": co, "mau": mau, "t0": t0, "t1": t1, "nen": nen}

canh = {}

# ---------------- CHƯƠNG 0 ----------------
canh[1] = {"sa_ban": {"quan": [q("gk", GK)] + [q("vn", (0, x, y), (0.45, x, y), (0.75, *HV5[i if i < 2 else i + 1])) for i, (x, y) in enumerate(HV4)]
                      + [q("vn", (0.55, 30, 34), (0.8, *HV5[2]), hien=0.55)] + doi_hinh(TV4) + doi_hinh(TD2),
                      "may": {"zoom": 1.15, "cx": 30}},
           "phu": [CHU("AFF CUP 2018 · VÒNG BẢNG: 0 BÀN THUA", 0.11, 64, t0=0.05), CHU("4 → 5", 0.25, 120, t0=0.62)]}
canh[2] = {"sa_ban": {"quan": [q("gk", GK)] + doi_hinh(HV5) + doi_hinh(TV4_THAP) + doi_hinh(FW1), "may": {"zoom": 1.1, "cx": 30, "mo": 0.85}},
           "phu": [{"loai": "anh", "src": "dai/players/park_hlv/binh_thuong.png", "x": 0.2, "y": 0.97, "cao": 0.75, "t0": 0.15}, CU("binh_thuong")]}
canh[3] = {"sa_ban": {"quan": [q("gk", GK)] + doi_hinh(HV5) + doi_hinh(TV4_THAP) + doi_hinh(FW1), "may": {"zoom": 1.0}},
           "phu": [{"loai": "tieu_de", "chu": "PARK HANG-SEO\n& HÀNG THỦ 5 NGƯỜI", "phu": "Sa bàn kể chuyện · Cú Sa Bàn"}]}

# ---------------- CHƯƠNG 1 ----------------
canh[4] = {"phu": [{"loai": "lich", "chu": "11.10.2017", "phu": "NGÀY KÝ HỢP ĐỒNG", "x": 0.3, "y": 0.45},
                   {"loai": "anh", "src": "dai/players/park_hlv/binh_thuong.png", "x": 0.72, "y": 0.97, "cao": 0.85, "t0": 0.2}]}
canh[5] = {"sa_ban": {"quan": [q("gk", GK)] + doi_hinh(HV4, ten=None) + doi_hinh(TV4) + doi_hinh(TD2)},
           "phu": [CHU("TRƯỚC ĐÓ: 4 HẬU VỆ", 0.11, 70, "#FFFFFF", t0=0.0), CHU("ÔNG PARK: 3 TRUNG VỆ?", 0.22, 70, t0=0.5)]}
canh[6] = {"phu": [{"loai": "ban_do", "ghim": [{"x": 0.22, "y": 0.72, "chu": "HÀ NỘI", "t0": 0.05}, {"x": 0.6, "y": 0.36, "chu": "THƯỜNG CHÂU (TQ) · 1/2018", "t0": 0.3}], "tuyet": True},
                   CHU("U23 VIỆT NAM: Á QUÂN CHÂU Á", 0.82, 76, t0=0.55, nen=True)]}
canh[7] = {"phu": [{"loai": "the", "dong": ["GIAO LƯU TRỰC TUYẾN", "Độc giả hỏi – HLV Park trả lời", "29/1/2018"], "x": 0.4, "y": 0.45, "rong": 0.42, "nguon": "VnExpress"},
                   CU("binh_thuong")]}
to_dt = [q("dt", (0, 34, 20), (0.6, 21, 19), to=True), q("dt", (0, 34, 47), (0.6, 21, 48), to=True), q("dt", (0, 40, 34), (0.6, 24, 34), to=True)]
canh[8] = {"sa_ban": {"quan": [q("gk", GK)] + doi_hinh(HV4) + to_dt,
                      "khe": {"doi": "vn", "t0": 0.35}, "may": {"zoom": 1.35, "cx": 22}},
           "phu": [CHU("NGUY CƠ THUA ĐẬM", 0.12, 84, "#FF5A5A", t0=0.3), CHU("Theo lời ông Park · giao lưu VnExpress 29/1/2018", 0.86, 34, "#FFFFFF", t0=0.0, nen=True)]}
canh[9] = {"phu": [{"loai": "anh", "src": "dai/players/tantai_00/chay_a.png", "x": 0.3, "y": 0.95, "cao": 0.72, "t0": 0.05},
                   CHU("NHỎ = NHANH + THÔNG MINH", 0.2, 96, t0=0.25)]}
canh[10] = {"phu": [CHU("KHÔNG ĐỔI CON NGƯỜI\nĐỔI HỆ THỐNG CHO HỢP CON NGƯỜI", 0.4, 88, t0=0.1), CU("cuoi_lon")]}

# ---------------- CHƯƠNG 2 ----------------
d343 = [q("gk", GK)] + doi_hinh(CB3) + doi_hinh(WB_LEN) + doi_hinh(CM2) + doi_hinh(FW3)
canh[11] = {"sa_ban": {"quan": d343},
            "phu": [CHU("3", 0.22, 110, x=0.33, t0=0.3), CHU("4", 0.22, 110, x=0.5, t0=0.45), CHU("3", 0.22, 110, x=0.67, t0=0.6), CHU("3 – 4 – 3", 0.1, 80, "#FFFFFF")]}
canh[12] = {"sa_ban": {"quan": [q("gk", GK)] + doi_hinh(CB3) + [q("vn", (0, 30, 6), (0.6, 52, 5), ten="WING-BACK", noi=True), q("vn", (0, 30, 62), (0.6, 52, 63), ten="WING-BACK", noi=True)]
                       + doi_hinh(CM2) + doi_hinh(FW3), "may": {"zoom": 1.05}},
            "phu": [CHU("KHI CÓ BÓNG: DÂNG CAO", 0.1, 70, t0=0.15)]}
cuop = [q("dt", (0, 60, 30), (0.5, 46, 32)), q("dt", (0, 62, 44), (0.5, 50, 46)), q("dt", (0, 70, 20), (0.5, 56, 20))]
canh[13] = {"sa_ban": {"quan": [q("gk", GK)] + chuyen(CB3, [HV5[1], HV5[2], HV5[3]], 0.2, 0.75)
                       + [q("vn", (0.15, 52, 5), (0.75, *HV5[0]), noi=True), q("vn", (0.15, 52, 63), (0.75, *HV5[4]), noi=True)]
                       + doi_hinh(CM2) + doi_hinh(FW3) + cuop,
                       "mui_ten": [{"tu": [52, 5], "den": [17, 8], "t0": 0.15, "t1": 0.7, "mau": "#00E5FF"}, {"tu": [52, 63], "den": [17, 60], "t0": 0.15, "t1": 0.7, "mau": "#00E5FF"}]},
            "phu": [CHU("MẤT BÓNG → LÙI VỀ", 0.1, 70, t0=0.05), CHU("3 → 5", 0.24, 130, t0=0.72)]}
canh[14] = {"sa_ban": {"quan": [q("gk", GK)] + doi_hinh(HV5) + chuyen(CM2 + [FW3[0], FW3[2]], TV4_THAP, 0.05, 0.55) + chuyen([FW3[1]], FW1, 0.05, 0.55),
                       "vung": [{"x": 0, "y": 0, "w": 35, "h": 68, "mau": "#00E5FF", "t0": 0.5}], "may": {"zoom": 1.1, "cx": 35}},
            "phu": [CHU("5 – 4 – 1", 0.12, 110, t0=0.55)]}
canh[15] = {"sa_ban": {"quan": [q("gk", GK)] + [q("vn", (0, x, y), (0.5, x, y), (0.75, *HV5[i if i < 2 else i + 1])) for i, (x, y) in enumerate(HV4)]
                       + [q("vn", (0.5, 30, 34), (0.75, *HV5[2]), hien=0.5)],
                       "khe": {"doi": "vn", "t0": 0.0}, "may": {"zoom": 1.45, "cx": 17}},
            "phu": [CHU("4 NGƯỜI: KHE RỘNG", 0.12, 76, "#FF5A5A", t0=0.0, t1=0.5), CHU("5 NGƯỜI: KHE HẸP", 0.12, 76, "#4DFF88", t0=0.72)]}
canh[16] = {"sa_ban": {"quan": [q("gk", GK), q("vn", HV5[0]), q("vn", (0, *HV5[1]), (0.5, 15, 24)), q("vn", (0, *HV5[2]), (0.5, 26, 33), noi=True, ten="BƯỚC LÊN"),
                                q("vn", (0, *HV5[3]), (0.5, 15, 44)), q("vn", HV5[4]), q("dt", (0, 34, 33), (0.5, 29, 33), to=True)],
                       "may": {"zoom": 1.35, "cx": 22}},
            "phu": [CHU("TRUNG VỆ DÁM ÁP SÁT", 0.12, 76, t0=0.3), CHU("VÌ PHÍA SAU CÒN NGƯỜI", 0.24, 58, "#FFFFFF", t0=0.6)]}
canh[17] = {"sa_ban": {"quan": [q("gk", GK)] + doi_hinh(HV5) + doi_hinh(TV4_THAP) + [q("vn", (0, *FW1[0]), (0.6, 78, 30), ten="TIỀN ĐẠO")] + [q("dt", (0, 28, 34), (0.3, 30, 36))],
                       "mui_ten": [{"tu": [14, 34], "den": [78, 30], "t0": 0.25, "t1": 0.6, "mau": "#FFE600", "cong": 0.12, "bong": True}]},
            "phu": [CHU("CƯỚP BÓNG → PHẢN CÔNG", 0.1, 80, t0=0.2)]}
canh[18] = {"phu": [{"loai": "bang_so", "tieu_de": "AFF CUP 2018 · VÒNG BẢNG", "dong": [["THẮNG – HÒA", "3 – 1"], ["BÀN THẮNG", "8"], ["BÀN THUA", "0"]], "x": 0.42, "y": 0.45},
                    CU("cuoi_lon")]}
canh[19] = {"sa_ban": {"quan": [q("gk", GK, ten="?")] + [q("vn", p, ten="?") for p in HV5] + doi_hinh(TV4_THAP) + doi_hinh(FW1), "may": {"zoom": 1.3, "cx": 20}},
            "phu": [CHU("AI ĐỨNG ĐÚNG CHỖ?", 0.12, 90, t0=0.3)]}

import sys; sys.path.insert(0, str(Path(__file__).parent))
from canh_ch3_6 import them_canh
them_canh(canh, q, CHU, CU, doi_hinh, GK, HV4, HV5, TV4_THAP, FW1)

Path(__file__).with_name("canh.json").write_text(json.dumps({str(k): v for k, v in canh.items()}, ensure_ascii=False, indent=1), encoding="utf-8")
print(f"canh.json: {len(canh)} cảnh")
