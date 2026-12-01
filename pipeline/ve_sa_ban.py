"""Vẽ các khung sa bàn (PNG nền trong suốt 1080x1920) đặt chồng lên nền sân trong CapCut.

Đầu vào:  matches/<id>/sa_ban.json  (mô tả từng khung: cầu thủ, bóng, mũi tên, vùng tô, chữ)
Đầu ra:   matches/<id>/sa_ban/<ten_khung>.png  +  _xem_truoc.jpg (ghép trên nền sân để kiểm tra)

Dùng:  python pipeline/ve_sa_ban.py matches/2026-11-01_LIV-ARS

Tọa độ trong JSON là [u, v] từ 0 đến 1 tính trong khung vạch biên của sân:
u = 0 biên trái → 1 biên phải;  v = 0 đường biên ngang trên → 1 đường biên ngang dưới.
"""
import json
import math
import sys
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

ROOT = Path(__file__).resolve().parent.parent
NEN_SAN = ROOT / "assets" / "stadium" / "san_doc_1080x1920.png"
KHO = (1080, 1920)
SAN = (62, 105, 1016, 1819)  # khung vạch biên trên ảnh nền (đo từ san_doc_1080x1920.png)
X = 2                         # vẽ gấp đôi rồi thu nhỏ cho nét mịn

DEN = (20, 20, 20, 255)
TRANG = (255, 255, 255, 255)
VANG = (255, 214, 0, 255)


def hex_mau(s: str, alpha: int = 255) -> tuple:
    s = s.lstrip("#")
    return (int(s[0:2], 16), int(s[2:4], 16), int(s[4:6], 16), alpha)


def diem(uv) -> tuple:
    x0, y0, x1, y1 = SAN
    return ((x0 + uv[0] * (x1 - x0)) * X, (y0 + uv[1] * (y1 - y0)) * X)


FONT = ROOT / "assets" / "fonts" / "Oswald.ttf"  # Google Fonts, giấy phép SIL OFL (dùng thương mại được)


def font(co: int):
    f = ImageFont.truetype(str(FONT), co * X)
    f.set_variation_by_name("Bold")
    return f


def chu_vien(d, xy, text, co, mau=TRANG):
    d.text(xy, text, font=font(co), fill=mau, anchor="mm", stroke_width=4 * X, stroke_fill=DEN)


def duong_cong(a, b, cong: float, n: int = 60) -> list:
    """Đường cong bậc 2 từ a tới b; cong > 0 lệch sang trái hướng đi, < 0 sang phải."""
    mx, my = (a[0] + b[0]) / 2, (a[1] + b[1]) / 2
    dx, dy = b[0] - a[0], b[1] - a[1]
    c = (mx - dy * cong, my + dx * cong)
    return [
        ((1 - t) ** 2 * a[0] + 2 * (1 - t) * t * c[0] + t ** 2 * b[0],
         (1 - t) ** 2 * a[1] + 2 * (1 - t) * t * c[1] + t ** 2 * b[1])
        for t in (i / n for i in range(n + 1))
    ]


def mui_ten(d, pts, mau, net_dut: bool, day: int = 9):
    w = day * X
    if net_dut:
        doan, bat = 26 * X, True
        acc = 0.0
        for p, q in zip(pts, pts[1:]):
            l = math.dist(p, q)
            if bat:
                d.line([p, q], fill=mau, width=w)
            acc += l
            if acc >= doan:
                acc, bat = 0.0, not bat
    else:
        d.line(pts, fill=mau, width=w, joint="curve")
    # đầu mũi tên
    p, q = pts[-4], pts[-1]
    ang = math.atan2(q[1] - p[1], q[0] - p[0])
    L = 34 * X
    tri = [q,
           (q[0] - L * math.cos(ang - 0.45), q[1] - L * math.sin(ang - 0.45)),
           (q[0] - L * math.cos(ang + 0.45), q[1] - L * math.sin(ang + 0.45))]
    d.polygon(tri, fill=mau)


def ve_khung(khung: dict, doi: dict) -> Image.Image:
    img = Image.new("RGBA", (KHO[0] * X, KHO[1] * X), (0, 0, 0, 0))
    d = ImageDraw.Draw(img)

    for vung in khung.get("vung", []):
        a, b = diem(vung["tu"]), diem(vung["den"])
        lop = Image.new("RGBA", img.size, (0, 0, 0, 0))
        ImageDraw.Draw(lop).rectangle([a, b], fill=hex_mau(vung.get("mau", "#FFD600"), 90),
                                      outline=hex_mau(vung.get("mau", "#FFD600")), width=6 * X)
        img.alpha_composite(lop)

    for mt in khung.get("mui_ten", []):
        pts = duong_cong(diem(mt["tu"]), diem(mt["den"]), mt.get("cong", 0))
        mau = VANG if mt.get("kieu") == "chuyen" else TRANG
        if mt.get("mau"):
            mau = hex_mau(mt["mau"])
        mui_ten(d, pts, DEN, mt.get("kieu") == "chuyen", day=15)  # viền đen
        mui_ten(d, pts, mau, mt.get("kieu") == "chuyen")

    for ct in khung.get("cau_thu", []):
        x, y = diem(ct["o"])
        r = 34 * X
        t = doi[ct["doi"]]
        nen = hex_mau(ct.get("mau") or t["mau"])
        vien = hex_mau(t.get("vien", "#141414"))
        d.ellipse([x - r - 7 * X, y - r - 7 * X, x + r + 7 * X, y + r + 7 * X], fill=DEN)
        d.ellipse([x - r - 3 * X, y - r - 3 * X, x + r + 3 * X, y + r + 3 * X], fill=vien)
        d.ellipse([x - r + 5 * X, y - r + 5 * X, x + r - 5 * X, y + r - 5 * X], fill=nen)
        if ct.get("ten"):
            chu_vien(d, (x, y + r + 30 * X), ct["ten"], 36)

    if khung.get("bong"):
        x, y = diem(khung["bong"])
        r = 15 * X
        d.ellipse([x - r - 4 * X, y - r - 4 * X, x + r + 4 * X, y + r + 4 * X], fill=DEN)
        d.ellipse([x - r, y - r, x + r, y + r], fill=TRANG)

    for nh in khung.get("nhan", []):
        chu_vien(d, diem(nh["o"]), nh["chu"], nh.get("co", 56), hex_mau(nh.get("mau", "#FFFFFF")))

    if khung.get("bang"):
        ve_bang(d, khung["bang"])

    return img.resize(KHO, Image.LANCZOS)


def ve_bang(d, bang: dict):
    """Bảng xếp hạng mini: tiêu đề + các dòng [hạng, tên, điểm]; dòng có 'noi_bat' tô vàng."""
    cx, cy = diem(bang["o"])
    rong, cao_dong = 760 * X, 92 * X
    dong = bang["dong"]
    top = cy - (len(dong) + 1) * cao_dong / 2
    d.rounded_rectangle([cx - rong / 2, top, cx + rong / 2, top + (len(dong) + 1) * cao_dong],
                        radius=28 * X, fill=(15, 30, 35, 225), outline=DEN, width=6 * X)
    chu_vien(d, (cx, top + cao_dong / 2), bang["tieu_de"], 44, VANG)
    for i, (hang, ten, diem_so, *co) in enumerate(dong):
        y = top + (i + 1.5) * cao_dong
        mau = VANG if co and co[0] == "noi_bat" else TRANG
        d.text((cx - rong / 2 + 50 * X, y), hang, font=font(48), fill=mau, anchor="lm")
        d.text((cx - rong / 2 + 140 * X, y), ten, font=font(48), fill=mau, anchor="lm")
        d.text((cx + rong / 2 - 50 * X, y), diem_so, font=font(48), fill=mau, anchor="rm")


def main() -> int:
    if len(sys.argv) != 2:
        print(__doc__)
        return 1
    match_dir = Path(sys.argv[1])
    spec = json.loads((match_dir / "sa_ban.json").read_text(encoding="utf-8"))
    out_dir = match_dir / "sa_ban"
    out_dir.mkdir(exist_ok=True)

    nen = Image.open(NEN_SAN).convert("RGBA")
    xem = []
    for khung in spec["khung"]:
        img = ve_khung(khung, spec["doi"])
        dst = out_dir / f"{khung['ten']}.png"
        img.save(dst)
        ghep = nen.copy()
        ghep.alpha_composite(img)
        xem.append(ghep.convert("RGB").resize((360, 640)))
        print(f"  ✓  {dst}")

    # Ảnh xem trước: tất cả khung xếp cạnh nhau
    tong = Image.new("RGB", (360 * len(xem), 640))
    for i, im in enumerate(xem):
        tong.paste(im, (i * 360, 0))
    tong.save(out_dir / "_xem_truoc.jpg")
    return 0


if __name__ == "__main__":
    sys.exit(main())
