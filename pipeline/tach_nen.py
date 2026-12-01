"""Tách nền trắng của avatar (ảnh Gemini: nền trắng trơn, viền đen dày) → PNG nền trong suốt.

Cách làm: tô loang từ mép ảnh, chỉ xóa vùng trắng/xám nhạt nối liền với mép (gồm cả bóng đổ).
Vùng trắng nằm trong viền đen (mắt, quần trắng...) được giữ nguyên.

Dùng:  python pipeline/tach_nen.py assets/persona
       python pipeline/tach_nen.py assets/players/rice_41/binh_thuong.jpg
Kết quả: file .png cùng tên, cùng thư mục với ảnh gốc.
"""
import sys
from pathlib import Path

from PIL import Image, ImageChops, ImageDraw

NGUONG_SANG = 175   # kênh màu tối nhất >= ngưỡng này: đủ sáng để là nền/bóng đổ
NGUONG_MAU = 25     # chênh lệch giữa các kênh <= ngưỡng này: gần như xám/trắng (không màu)
LE = 20             # chừa lề (px) khi cắt sát nhân vật
DA_TO = 128         # giá trị đánh dấu vùng nền đã tô loang


def tach_nen(src: Path) -> Path:
    img = Image.open(src).convert("RGB")
    w, h = img.size

    # Mặt nạ: 255 = điểm nền (sáng + gần như không màu: nền trắng và bóng đổ xám), 0 = còn lại
    r, g, b = img.split()
    toi = ImageChops.darker(ImageChops.darker(r, g), b)
    sang = ImageChops.lighter(ImageChops.lighter(r, g), b)
    du_sang = toi.point(lambda v: 255 if v >= NGUONG_SANG else 0)
    it_mau = ImageChops.subtract(sang, toi).point(lambda v: 255 if v <= NGUONG_MAU else 0)
    mask = ImageChops.darker(du_sang, it_mau)
    px_mask = mask.load()

    # Tô loang từ mọi điểm trắng trên 4 mép ảnh
    mep = [(x, 0) for x in range(w)] + [(x, h - 1) for x in range(w)]
    mep += [(0, y) for y in range(h)] + [(w - 1, y) for y in range(h)]
    for x, y in mep:
        if px_mask[x, y] == 255:
            ImageDraw.floodfill(mask, (x, y), DA_TO)

    # Vùng đã tô → trong suốt
    alpha = mask.point(lambda v: 0 if v == DA_TO else 255)
    out = img.convert("RGBA")
    out.putalpha(alpha)

    # Cắt sát nhân vật
    bbox = alpha.getbbox()
    if bbox:
        x0, y0, x1, y1 = bbox
        out = out.crop((max(0, x0 - LE), max(0, y0 - LE), min(w, x1 + LE), min(h, y1 + LE)))

    dst = src.with_suffix(".png")
    out.save(dst)
    for x, y, n in tim_lo(dst):
        print(f"  ⚠  {dst.name}: vùng trắng kẹt bên trong ({n} px) tại {x},{y} — nếu là KHE NỀN (giữa tay và đầu/thân) thì xóa:\n"
              f"       python pipeline/tach_nen.py {dst.as_posix()} --lo {x},{y}   (lòng trắng mắt, răng, múi bóng, giày: giữ nguyên)")
    return dst


def tim_lo(png: Path, ti_le: float = 0.0025) -> list[tuple[int, int, int]]:
    """Tìm vùng trắng không nối với mép ảnh, rộng ≥ ti_le diện tích ảnh (ứng viên khe nền kẹt giữa tay và người)."""
    img = Image.open(png).convert("RGBA")
    w, h = img.size
    m = ImageChops.darker(mat_na_nen(img), img.getchannel("A").point(lambda v: 255 if v > 200 else 0)).load()
    seen, kq = set(), []
    for y in range(0, h, 3):
        for x in range(0, w, 3):
            if m[x, y] != 255 or (x, y) in seen:
                continue
            st, n = [(x, y)], 0
            seen.add((x, y))
            while st:
                cx, cy = st.pop()
                n += 1
                for nx, ny in ((cx + 1, cy), (cx - 1, cy), (cx, cy + 1), (cx, cy - 1)):
                    if 0 <= nx < w and 0 <= ny < h and (nx, ny) not in seen and m[nx, ny] == 255:
                        seen.add((nx, ny))
                        st.append((nx, ny))
            if n >= ti_le * w * h:
                kq.append((x, y, n))
    return kq


def mat_na_nen(img: Image.Image) -> Image.Image:
    """255 = điểm sáng + gần như không màu (giống nền), 0 = còn lại."""
    r, g, b = img.convert("RGB").split()
    toi = ImageChops.darker(ImageChops.darker(r, g), b)
    sang = ImageChops.lighter(ImageChops.lighter(r, g), b)
    du_sang = toi.point(lambda v: 255 if v >= NGUONG_SANG else 0)
    it_mau = ImageChops.subtract(sang, toi).point(lambda v: 255 if v <= NGUONG_MAU else 0)
    return ImageChops.darker(du_sang, it_mau)


def xoa_lo(png: Path, diem: list[tuple[int, int]]) -> Path:
    """Xóa vùng nền trắng bị viền đen bao kín (vd. khe giữa tay và đầu) tại các điểm (x, y) của file PNG."""
    img = Image.open(png).convert("RGBA")
    mask = mat_na_nen(img)
    for x, y in diem:
        if mask.getpixel((x, y)) != 255:
            sys.exit(f"✗  Điểm ({x},{y}) không nằm trong vùng trắng — chọn điểm khác")
        ImageDraw.floodfill(mask, (x, y), DA_TO)
    alpha = ImageChops.darker(img.getchannel("A"), mask.point(lambda v: 0 if v == DA_TO else 255))
    img.putalpha(alpha)
    img.save(png)
    return png


def main() -> int:
    # Xóa lỗ:  python pipeline/tach_nen.py assets/players/suzuki_00/that_vong.png --lo 410,260 --lo 140,280
    if "--lo" in sys.argv:
        png = Path(sys.argv[1])
        diem = [tuple(int(v) for v in sys.argv[i + 1].split(",")) for i, a in enumerate(sys.argv) if a == "--lo"]
        print(f"  ✓  {xoa_lo(png, diem)} (đã xóa {len(diem)} lỗ)")
        return 0
    # Chỉ kiểm tra:  python pipeline/tach_nen.py assets/players/baolong_00 --kiem-tra
    if "--kiem-tra" in sys.argv:
        t = Path(sys.argv[1])
        for f in (sorted(t.glob("*.png")) if t.is_dir() else [t]):
            lo = tim_lo(f)
            print(f"  {'⚠' if lo else '✓'}  {f.name}: " + (", ".join(f"{x},{y} ({n} px)" for x, y, n in lo) or "không có vùng trắng kẹt lớn"))
        return 0
    if len(sys.argv) != 2:
        print(__doc__)
        return 1
    target = Path(sys.argv[1])
    files = sorted(target.rglob("*.jpg")) if target.is_dir() else [target]
    if not files:
        print(f"Không thấy file .jpg trong {target}")
        return 1
    for f in files:
        print(f"  ✓  {tach_nen(f)}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
