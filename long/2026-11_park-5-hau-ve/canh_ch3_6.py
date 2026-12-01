"""Hình ảnh cảnh 20–43 (chương 3–6). Được canh.py nạp vào (dùng chung hàm q, CHU, CU, đội hình)."""


def them_canh(canh, q, CHU, CU, doi_hinh, GK, HV4, HV5, TV4_THAP, FW1):
    XI = {"VĂN LÂM": (3, 34), "DUY MẠNH": (20, 22), "ĐÌNH TRỌNG": (18, 34), "NGỌC HẢI": (20, 46), "VĂN HẬU": (40, 7), "TRỌNG HOÀNG": (40, 61),
          "HUY HÙNG": (34, 28), "HÙNG DŨNG": (34, 40), "QUANG HẢI": (58, 18), "ANH ĐỨC": (62, 34), "VĂN ĐỨC": (58, 50)}

    def xi(ten_hien=(), noi=(), lan_luot=False, bo=()):
        out = []
        for i, (ten, p) in enumerate(XI.items()):
            if ten in bo:
                continue
            out.append(q("gk" if ten == "VĂN LÂM" else "vn", p, ten=ten if ten in ten_hien else None, noi=ten in noi,
                         hien=(0.05 + i * 0.06) if lan_luot else None))
        return out

    ghi_chu = CHU("Vị trí trên sa bàn là minh họa", 0.93, 26, "#FFFFFF", nen=True)
    anh = lambda src, x, cao, t0=0.0, t1=1.0: {"loai": "anh", "src": f"dai/players/{src}.png", "x": x, "y": 0.97, "cao": cao, "t0": t0, "t1": t1}

    # ----- Chương 3 -----
    canh[20] = {"sa_ban": {"quan": xi(lan_luot=True)}, "phu": [CHU("CHUNG KẾT LƯỢT VỀ · 15.12.2018 · MỸ ĐÌNH", 0.1, 60), ghi_chu]}
    canh[21] = {"sa_ban": {"quan": xi(("VĂN LÂM",), ("VĂN LÂM",)), "may": {"zoom": 1.5, "cx": 12}}, "phu": [anh("vanlam_23/binh_thuong", 0.78, 0.8, 0.1)]}
    ba = ("DUY MẠNH", "ĐÌNH TRỌNG", "NGỌC HẢI")
    canh[22] = {"sa_ban": {"quan": xi(ba, ba), "may": {"zoom": 1.4, "cx": 20}}, "phu": [CHU("3 TRUNG VỆ", 0.11, 84), anh("ngochai_3/binh_thuong", 0.83, 0.72, 0.6)]}
    canh[23] = {"sa_ban": {"quan": xi(("DUY MẠNH", "ANH ĐỨC"), ("DUY MẠNH",)),
                           "mui_ten": [{"tu": [20, 22], "den": [62, 32], "t0": 0.4, "t1": 0.75, "mau": "#FFE600", "cong": -0.15, "bong": True}]},
                "phu": [CHU("CHUYỀN DÀI MỞ BÓNG", 0.1, 76, t0=0.35), CHU("Theo VnExpress", 0.93, 30, "#FFFFFF", nen=True)]}
    canh[24] = {"sa_ban": {"quan": xi(bo=("VĂN HẬU", "TRỌNG HOÀNG"))
                           + [q("vn", (0, 40, 7), (0.3, 60, 6), (0.6, 16, 8), (0.9, 40, 7), ten="VĂN HẬU", noi=True),
                              q("vn", (0, 40, 61), (0.3, 60, 62), (0.6, 16, 60), (0.9, 40, 61), ten="TRỌNG HOÀNG", noi=True)]},
                "phu": [CHU("CHẠY CẢ BIÊN: LÊN – XUỐNG – LÊN", 0.1, 70, t0=0.1), anh("vanhau_5/binh_thuong", 0.88, 0.8, 0.65)]}
    canh[25] = {"sa_ban": {"quan": xi(("HUY HÙNG", "HÙNG DŨNG"), ("HUY HÙNG", "HÙNG DŨNG")),
                           "vung": [{"x": 24, "y": 18, "w": 18, "h": 32, "mau": "#FFE600", "t0": 0.3}], "may": {"zoom": 1.25, "cx": 32}},
                "phu": [CHU("LÁ CHẮN ĐẦU TIÊN", 0.1, 80, t0=0.3)]}
    ba = ("QUANG HẢI", "ANH ĐỨC", "VĂN ĐỨC")
    canh[26] = {"sa_ban": {"quan": xi(ba, ba), "may": {"zoom": 1.25, "cx": 60}}, "phu": [CHU("HÀNG CÔNG", 0.1, 80)]}
    canh[27] = {"phu": [{"loai": "ban_thang", "kieu": "sut", "thu_muc": "dai/players/anhduc_11", "t_cham": 2.7,
                         "chu": "6'   1 – 0", "chu2": "VÔ ĐỊCH · TỔNG TỶ SỐ 3 – 2"}]}
    canh[28] = {"sa_ban": {"quan": xi(), "vung": [{"x": 0, "y": 0, "w": 24, "h": 68, "mau": "#00E5FF", "t0": 0.1},
                                                 {"x": 52, "y": 10, "w": 18, "h": 48, "mau": "#FFE600", "t0": 0.5}]},
                "phu": [CHU("5 NGƯỜI GIỮ – 3 NGƯỜI CHỜ CƠ HỘI", 0.1, 66, t0=0.1), CU("cuoi_lon")]}

    # ----- Chương 4 -----
    canh[29] = {"phu": [{"loai": "ban_do", "ghim": [{"x": 0.2, "y": 0.75, "chu": "HÀ NỘI", "t0": 0.05},
                                                     {"x": 0.45, "y": 0.4, "chu": "UAE · ASIAN CUP 1/2019", "t0": 0.3},
                                                     {"x": 0.66, "y": 0.62, "chu": "VÒNG LOẠI WORLD CUP 2022", "t0": 0.6}]}]}
    canh[30] = {"phu": [CHU("VÒNG LOẠI THỨ BA\nLẦN ĐẦU TIÊN", 0.28, 110),
                        {"loai": "the", "dong": ["BẢNG B", "Nhật Bản · Australia · Saudi Arabia", "Trung Quốc · Oman · VIỆT NAM"], "x": 0.5, "y": 0.68, "rong": 0.5}]}
    canh[31] = {"phu": [CHU("ĐỐI THỦ MẠNH HƠN HẲN", 0.16, 100, "#FF5A5A", t0=0.05), CU("om_dau", "giua")]}
    canh[32] = {"phu": [{"loai": "lich", "chu": "01.02.2022", "phu": "MÙNG 1 TẾT NHÂM DẦN", "x": 0.28, "y": 0.45},
                        {"loai": "bang_so", "tieu_de": "VÒNG LOẠI 3 · MỸ ĐÌNH", "dong": [["VIỆT NAM", "3"], ["TRUNG QUỐC", "1"]], "x": 0.7, "y": 0.42},
                        CHU("CHIẾN THẮNG ĐẦU TIÊN Ở VÒNG LOẠI THỨ BA", 0.8, 50, t0=0.55, nen=True)]}
    canh[33] = {"phu": [{"loai": "ban_thang", "kieu": "danh_dau", "thu_muc": "dai/players/tantai_00", "t_cham": 4.9,
                         "chu": "WING-BACK GHI BÀN", "chu2": "HỒ TẤN TÀI · VIỆT NAM 1 – 0 TRUNG QUỐC"}]}
    canh[34] = {"sa_ban": {"quan": [q("gk", GK)] + [q("vn", p) for p in HV5[:4]]
                           + [q("vn", (0, *HV5[4]), (0.35, 50, 64), (0.7, 90, 42), ten="TẤN TÀI", noi=True)] + doi_hinh(TV4_THAP) + doi_hinh(FW1),
                           "mui_ten": [{"tu": [16, 60], "den": [90, 42], "t0": 0.05, "t1": 0.7, "mau": "#00E5FF", "cong": 0.12}]},
                "phu": [CHU("LÙI VỀ PHÒNG NGỰ → LÊN GHI BÀN", 0.1, 70, t0=0.1)]}

    # ----- Chương 5 (VN tấn công sang phải, đối thủ lùi sâu khung thành phải) -----
    khoi = [(92, 14), (93, 27), (94, 34), (93, 41), (92, 54), (82, 16), (81, 28), (81, 40), (82, 52), (72, 34)]
    canh[35] = {"sa_ban": {"quan": [q("dt", p) for p in khoi]
                           + [q("vn", (0, 62, 14), (0.5, 64, 24)), q("vn", (0, 60, 34), (0.5, 62, 34)), q("vn", (0, 62, 54), (0.5, 64, 44)),
                              q("vn", (60, 6)), q("vn", (60, 62)), q("vn", (44, 28)), q("vn", (44, 40))],
                           "mui_ten": [{"tu": [62, 14], "den": [62, 34], "t0": 0.2, "t1": 0.45, "bong": True},
                                       {"tu": [62, 34], "den": [62, 54], "t0": 0.5, "t1": 0.75, "bong": True}],
                           "vung": [{"x": 76, "y": 8, "w": 22, "h": 52, "mau": "#1E50C8", "t0": 0.2}], "may": {"zoom": 1.2, "cx": 75}},
                "phu": [CHU("ĐỐI THỦ LÙI SÂU", 0.1, 84, t0=0.2)]}
    canh[36] = {"phu": [{"loai": "the", "dong": ["AFF CUP 2020", "Việt Nam 0 – 0 Indonesia"], "x": 0.3, "y": 0.4, "rong": 0.34},
                        {"loai": "the", "dong": ["AFF CUP 2022", "Singapore 0 – 0 Việt Nam"], "x": 0.7, "y": 0.4, "rong": 0.34},
                        CHU("BẾ TẮC", 0.75, 120, "#FF5A5A", t0=0.55)]}
    canh[37] = {"sa_ban": {"quan": [q("gk", GK)] + [q("vn", p) for p in [(26, 10), (30, 18), (22, 20), (34, 12), (28, 26), (15, 34), (16, 47), (22, 60)]]
                           + [q("dt", p) for p in [(32, 14), (28, 16), (36, 22)]] + [q("dt", (0, 40, 58), (0.6, 24, 62), to=True)],
                           "mui_ten": [{"tu": [34, 18], "den": [36, 58], "t0": 0.25, "t1": 0.55, "mau": "#FF5A5A", "bong": True}],
                           "vung": [{"x": 12, "y": 50, "w": 24, "h": 18, "mau": "#FF4D4D", "t0": 0.5}], "may": {"zoom": 1.25, "cx": 28}},
                "phu": [CHU("DỒN MỘT CÁNH → CÁNH KIA TRỐNG", 0.1, 70, t0=0.1), CHU("Theo VnExpress, Báo Nghệ An", 0.93, 28, "#FFFFFF", nen=True)]}
    canh[38] = {"phu": [{"loai": "lich", "chu": "16.01.2023", "phu": "TRẬN CUỐI CỦA ÔNG PARK", "x": 0.27, "y": 0.45},
                        {"loai": "the", "dong": ["CHUNG KẾT AFF CUP 2022", "Lượt đi (Mỹ Đình): 2 – 2", "Lượt về (Thái Lan): 0 – 1", "Chung cuộc: Việt Nam 2 – 3 Thái Lan"],
                         "x": 0.7, "y": 0.45, "rong": 0.42}]}
    canh[39] = {"phu": [{"loai": "the", "dong": ["Ý KIẾN 1", "“Thái Lan không khó bắt bài”"], "x": 0.3, "y": 0.42, "rong": 0.36, "nguon": "PLO, 16/1/2023"},
                        {"loai": "the", "dong": ["Ý KIẾN 2", "Khoảng cách trình độ hai nền bóng đá"], "x": 0.7, "y": 0.42, "rong": 0.36, "nguon": "BLV Quang Huy, VietnamNet"}]}
    canh[40] = {"phu": [CHU("PHÒNG NGỰ PHẢN CÔNG", 0.22, 70, x=0.25, t0=0.1), CHU("VS", 0.22, 90, "#FFFFFF", t0=0.1),
                        CHU("TẤN CÔNG NHIỀU HƠN", 0.22, 70, x=0.75, t0=0.45),
                        CHU("Theo các bài phân tích trên VnExpress", 0.93, 28, "#FFFFFF", nen=True), CU("binh_thuong", "giua")]}

    # ----- Chương 6 -----
    canh[41] = {"sa_ban": {"quan": [q("gk", GK)] + [q("vn", (0, x, y), (0.35, x, y), (0.6, *HV5[i if i < 2 else i + 1])) for i, (x, y) in enumerate(HV4)]
                           + [q("vn", (0.4, 30, 34), (0.6, *HV5[2]), hien=0.4)]},
                "phu": [CHU("2017 → 2023", 0.1, 90), CHU("KHÔNG CÓ SƠ ĐỒ TỐT NHẤT\nCHỈ CÓ SƠ ĐỒ HỢP NHẤT", 0.3, 64, "#FFFFFF", t0=0.6)]}
    canh[42] = {"phu": [anh("park_hlv/an_mung", 0.25, 0.7, 0.0, 0.5), anh("kimsangsik_hlv/binh_thuong", 0.72, 0.85, 0.45),
                        CHU("NGƯỜI KẾ NHIỆM: VẪN NHIỀU LẦN 3 TRUNG VỆ", 0.1, 60, t0=0.45)]}
    canh[43] = {"phu": [CHU("HÀNG THỦ 5 NGƯỜI\nCÒN HỢP VỚI TUYỂN VIỆT NAM?", 0.2, 84), CU("cuoi_lon", "giua"),
                        CHU("BÌNH LUẬN CHO CÚ BIẾT!", 0.62, 56, "#FFFFFF", t0=0.5, x=0.2)]}
