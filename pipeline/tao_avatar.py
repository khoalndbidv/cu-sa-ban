"""Vẽ avatar cầu thủ bằng Gemini API (Nano Banana 2) → .jpg nền trắng → tách nền → .png.

Dùng:  python pipeline/tao_avatar.py alysson_00:an_mung jackson_00:an_mung suzuki_00:that_vong
       python pipeline/tao_avatar.py dorgu_00:an_mung --ve-lai      # vẽ lại dù đã có ảnh

- Mô tả ngoại hình + màu áo lấy từ assets/players/mo_ta.json (prompt KHÔNG chứa tên thật).
- Phong cách: gửi kèm ảnh mẫu assets/players/rice_41/binh_thuong.jpg.
- Bỏ qua ảnh đã có (trừ khi --ve-lai). Tối đa 10 ảnh/lần chạy để giới hạn chi phí.
Nếu ảnh còn lỗ trắng kín (khe giữa tay và đầu/thân): python pipeline/tach_nen.py <file.png> --lo x,y
Chi phí: khoảng $0,067 (~1.700đ)/ảnh, trừ vào số dư trả trước của Gemini.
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
MAU = PLAYERS / "rice_41" / "binh_thuong.jpg"
MODEL = "gemini-3.1-flash-image"
TOI_DA = 10
GIA_ANH = 0.067  # USD

DANG = {
    "binh_thuong": "Biểu cảm bình thường, tự tin, đứng thẳng",
    "an_mung": "Ăn mừng bàn thắng, cười lớn, hai tay giơ cao",
    "that_vong": "Thất vọng, hai bàn tay ôm đầu, cánh tay ÉP SÁT hai bên đầu (không để lộ khoảng nền trống giữa tay và đầu)",
    "kinh_ngac": "Kinh ngạc, mắt mở to, miệng há",
    "tuc_gian": "Tức giận, cau mày, nắm chặt tay",
    # Tư thế hành động (dùng cho bàn thắng chuyển động). Nhìn nghiêng 3/4 hướng sang PHẢI, KHÔNG vẽ bóng (Remotion tự vẽ bóng).
    "chay_a": "Đang chạy nước rút sang PHẢI, nhìn nghiêng 3/4 hướng sang phải, chân phải đưa ra trước, chân trái đạp ra sau, tay trái vung ra trước, tay phải vung ra sau, người đổ về trước, mặt tập trung. KHÔNG có quả bóng",
    "chay_b": "Đang chạy nước rút sang PHẢI, nhìn nghiêng 3/4 hướng sang phải, chân trái đưa ra trước, chân phải đạp ra sau, tay phải vung ra trước, tay trái vung ra sau, người đổ về trước, mặt tập trung. KHÔNG có quả bóng",
    "bat_nhay": "Đang bật nhảy lên cao, nhìn nghiêng 3/4 hướng sang phải, hai đầu gối co lên, hai tay vung lên ngang vai giữ thăng bằng, mắt nhìn lên phía trên bên phải, mặt quyết tâm nghiến răng. KHÔNG có quả bóng",
    "danh_dau": "Đang lơ lửng trên không, gật đầu thật mạnh để đánh đầu (trán hướng lên phía trên bên phải), nhìn nghiêng 3/4 hướng sang phải, người cong về trước, hai tay dang ra sau, hai chân co, mặt quyết tâm nhắm nghiền mắt. KHÔNG có quả bóng",
    "sut": "Đang vung chân phải sút bóng thật mạnh, nhìn nghiêng 3/4 hướng sang phải, chân phải duỗi thẳng ra trước, tay dang rộng giữ thăng bằng, mặt quyết tâm. KHÔNG có quả bóng",
    # Đánh gót: NGƯỢC hướng — quay mặt sang TRÁI (lưng về khung thành bên phải), gót hất về bên PHẢI
    "danh_got": "Đang đánh gót: nhìn nghiêng 3/4 hướng sang TRÁI (lưng quay về bên phải), đứng trụ trên chân trái, chân phải co gối và hất gót giày mạnh ra phía sau sang bên PHẢI của khung hình (gót giày ở mép phải), người hơi cúi về trước, hai tay dang ra giữ thăng bằng, mặt quyết tâm liếc nhìn qua vai. KHÔNG có quả bóng",
}


def prompt(mo_ta: str, ao: str, bieu_cam: str, co_rieng: bool = False) -> str:
    rieng = ("Ảnh đính kèm thứ 2 là CHÍNH nhân vật này: giữ ĐÚNG khuôn mặt, kiểu tóc, màu da, màu áo; chỉ đổi tư thế.\n"
             if co_rieng else "")
    return rieng + (
        "Vẽ biếm họa hoạt hình 2D CÙNG PHONG CÁCH với ảnh mẫu đính kèm (chỉ lấy phong cách, KHÔNG lấy khuôn mặt): "
        "đầu to, thân nhỏ, nét viền đen dày, flat vector.\n"
        f"Nhân vật: {mo_ta}. Tô màu da tự nhiên như người thật (da trắng = màu da hồng/be nhạt, KHÔNG tô trắng như giấy).\n"
        f"Mặc {ao}, KHÔNG logo, KHÔNG số, KHÔNG chữ.\n"
        f"{DANG[bieu_cam]}. Toàn thân, nền trắng trơn, không bóng đổ.\n"
        "Phóng đại kiểu biếm họa, không vẽ giống ảnh thật."
    )


def ve(client, types, mau: Image.Image, p: str, rieng: Image.Image | None = None) -> Image.Image:
    kq = client.models.generate_content(
        model=MODEL, contents=[p, mau] + ([rieng] if rieng is not None else []),
        config=types.GenerateContentConfig(response_modalities=["IMAGE"],
                                           image_config=types.ImageConfig(aspect_ratio="3:4")))
    for part in (kq.candidates[0].content.parts if kq.candidates else []):
        if part.inline_data and part.inline_data.data:
            return Image.open(io.BytesIO(part.inline_data.data)).convert("RGB")
    raise RuntimeError("Gemini không trả về ảnh (có thể bị chặn bởi bộ lọc an toàn)")


def anh_rieng(id_: str) -> Image.Image | None:
    for ten in ("binh_thuong", "an_mung", "kinh_ngac", "tuc_gian", "that_vong"):
        p = PLAYERS / id_ / f"{ten}.png"
        if p.exists():
            goc = Image.open(p).convert("RGBA")
            nen = Image.new("RGB", goc.size, "white")
            nen.paste(goc, mask=goc.split()[-1])
            nen.thumbnail((768, 768))
            return nen
    return None


def main() -> int:
    sys.stdout.reconfigure(encoding="utf-8")
    args = [a for a in sys.argv[1:] if not a.startswith("--")]
    ve_lai = "--ve-lai" in sys.argv
    if not args:
        print(__doc__)
        return 1

    md = json.loads((PLAYERS / "mo_ta.json").read_text(encoding="utf-8"))
    viec = []
    for a in args:
        id_, _, bc = a.partition(":")
        if id_ not in md or bc not in DANG:
            sys.exit(f"✗  '{a}': cần dạng <id>:<bieu_cam>, id có trong mo_ta.json, biểu cảm thuộc {list(DANG)}")
        if (PLAYERS / id_ / f"{bc}.png").exists() and not ve_lai:
            print(f"  –  {id_}/{bc}: đã có, bỏ qua")
            continue
        viec.append((id_, bc))
    if len(viec) > TOI_DA:
        sys.exit(f"✗  {len(viec)} ảnh vượt giới hạn {TOI_DA} ảnh/lần chạy — chia thành nhiều lần")
    if not viec:
        return 0
    vnd = f"{len(viec) * 1700:,}".replace(",", ".")
    print(f"  Sẽ vẽ {len(viec)} ảnh, ước tính ${len(viec) * GIA_ANH:.2f} (~{vnd}đ)")

    load_dotenv(ROOT / ".env")
    if not os.getenv("GEMINI_API_KEY"):
        sys.exit("✗  Thiếu GEMINI_API_KEY trong .env")
    from google import genai
    from google.genai import types
    client = genai.Client(api_key=os.environ["GEMINI_API_KEY"])

    mau = Image.open(MAU).convert("RGB")
    mau.thumbnail((768, 768))
    loi = 0
    for id_, bc in viec:
        info = md[id_]
        rieng = anh_rieng(id_)  # avatar đã có của chính cầu thủ → giữ đúng mặt khi vẽ tư thế mới
        try:
            img = ve(client, types, mau, prompt(info["mo_ta"], md["_ao_doi"][info["doi"]], bc, rieng is not None), rieng)
        except Exception as e:  # lỗi 1 ảnh không dừng cả lượt
            print(f"  ✗  {id_}/{bc}: {e}")
            loi += 1
            continue
        jpg = PLAYERS / id_ / f"{bc}.jpg"
        jpg.parent.mkdir(parents=True, exist_ok=True)
        img.save(jpg, quality=95)
        print(f"  ✓  {tach_nen(jpg).relative_to(ROOT)}")
    return 1 if loi else 0


if __name__ == "__main__":
    sys.exit(main())
