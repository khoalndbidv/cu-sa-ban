"""Vẽ bộ ĐẦU 5 biểu cảm của 1 cầu thủ bằng Gemini (1 lần gọi) → dùng cho cầu thủ có khớp (đầu + thân) trong Remotion.

Dùng:  python pipeline/tao_dau.py minhtam_00
       python pipeline/tao_dau.py minhtam_00 --ve-lai

- Gửi kèm avatar toàn thân đã có (assets/players/<id>/*.png) để giữ đúng khuôn mặt; nếu chưa có thì dùng mô tả trong mo_ta.json.
- Kết quả: assets/players/<id>/dau_<bieu_cam>.png (nền trong suốt) + dau_tong.jpg (ảnh gốc 5 đầu).
- Chi phí: 1 lần gọi ≈ $0,067 (~1.700đ)/cầu thủ (rẻ hơn 5 lần so với vẽ từng biểu cảm toàn thân).
Cần trong .env: GEMINI_API_KEY
"""
import io
import json
import os
import sys
from pathlib import Path

from dotenv import load_dotenv
from PIL import Image

sys.path.insert(0, str(Path(__file__).parent))
from tach_nen import tach_nen  # noqa: E402

ROOT = Path(__file__).resolve().parent.parent
PLAYERS = ROOT / "assets" / "players"
MODEL = "gemini-3.1-flash-image"
BIEU_CAM = ["binh_thuong", "an_mung", "that_vong", "kinh_ngac", "tuc_gian"]


def prompt(mo_ta: str) -> str:
    return (
        "Vẽ lại ĐÚNG nhân vật hoạt hình trong ảnh đính kèm (giữ nguyên khuôn mặt, kiểu tóc, màu da, nét viền đen dày, flat vector).\n"
        f"Nhân vật: {mo_ta}.\n"
        "CHỈ VẼ PHẦN ĐẦU: từ đỉnh tóc đến hết cằm, có một đoạn cổ rất ngắn; KHÔNG vai, KHÔNG áo, KHÔNG tay.\n"
        "Vẽ 5 cái đầu xếp thành 1 HÀNG NGANG, cách nhau rộng, cùng kích thước, cùng góc nhìn chính diện, theo thứ tự từ trái sang phải:\n"
        "1) bình thường, tự tin, miệng khép; 2) ăn mừng, cười lớn há miệng; 3) thất vọng, mếu, lông mày chùng xuống; "
        "4) kinh ngạc, mắt tròn, miệng há chữ O; 5) quyết tâm/tức giận, cau mày, nghiến răng.\n"
        "Nền trắng trơn, không bóng đổ, không chữ, không số. Phóng đại kiểu biếm họa, không vẽ giống ảnh thật."
    )


def tach_5(png: Path) -> list[Image.Image]:
    """Chia ảnh 5 đầu (nền trong suốt) theo các cột trống."""
    im = Image.open(png).convert("RGBA")
    a = im.split()[-1]
    w, h = im.size
    co = [any(a.getpixel((x, y)) > 40 for y in range(0, h, 3)) for x in range(w)]
    doan, bd = [], None
    for x, c in enumerate(co + [False]):
        if c and bd is None:
            bd = x
        elif not c and bd is not None:
            if x - bd > w * 0.04:  # bỏ vụn nhỏ
                doan.append((bd, x))
            bd = None
    if len(doan) != 5:
        raise RuntimeError(f"Tìm thấy {len(doan)} đầu thay vì 5 — xem dau_tong.jpg rồi chạy lại với --ve-lai")
    out = []
    for x0, x1 in doan:
        c = im.crop((x0, 0, x1, h))
        out.append(c.crop(c.getbbox()))
    return out


def main() -> int:
    sys.stdout.reconfigure(encoding="utf-8")
    args = [a for a in sys.argv[1:] if not a.startswith("--")]
    if len(args) != 1:
        print(__doc__)
        return 1
    id_ = args[0]
    thu_muc = PLAYERS / id_
    if (thu_muc / "dau_binh_thuong.png").exists() and "--ve-lai" not in sys.argv:
        print(f"  –  {id_}: đã có bộ đầu, bỏ qua (thêm --ve-lai để vẽ lại)")
        return 0
    md = json.loads((PLAYERS / "mo_ta.json").read_text(encoding="utf-8"))
    if id_ not in md:
        sys.exit(f"✗  {id_} chưa có trong assets/players/mo_ta.json")
    mau_ds = sorted(p for p in thu_muc.glob("*.png") if not p.name.startswith("dau_")) if thu_muc.exists() else []
    if not mau_ds:
        sys.exit(f"✗  {id_} chưa có avatar toàn thân để lấy khuôn mặt — chạy tao_avatar.py trước")

    load_dotenv(ROOT / ".env")
    if not os.getenv("GEMINI_API_KEY"):
        sys.exit("✗  Thiếu GEMINI_API_KEY trong .env")
    from google import genai
    from google.genai import types
    client = genai.Client(api_key=os.environ["GEMINI_API_KEY"])

    mau = Image.new("RGB", Image.open(mau_ds[0]).size, "white")
    goc = Image.open(mau_ds[0]).convert("RGBA")
    mau.paste(goc, mask=goc.split()[-1])
    mau.thumbnail((768, 768))
    print(f"  Vẽ bộ đầu {id_} (1 ảnh, ~1.700đ)…")
    kq = client.models.generate_content(
        model=MODEL, contents=[prompt(md[id_]["mo_ta"]), mau],
        config=types.GenerateContentConfig(response_modalities=["IMAGE"],
                                           image_config=types.ImageConfig(aspect_ratio="21:9")))
    img = None
    for part in (kq.candidates[0].content.parts if kq.candidates else []):
        if part.inline_data and part.inline_data.data:
            img = Image.open(io.BytesIO(part.inline_data.data)).convert("RGB")
    if img is None:
        sys.exit("✗  Gemini không trả về ảnh")
    tong = thu_muc / "dau_tong.jpg"
    img.save(tong, quality=95)
    dau = tach_5(tach_nen(tong))
    for bc, d in zip(BIEU_CAM, dau):
        p = thu_muc / f"dau_{bc}.png"
        d.save(p)
        print(f"  ✓  {p.relative_to(ROOT)}  {d.size}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
