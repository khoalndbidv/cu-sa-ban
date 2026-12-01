"""Dựng VIDEO DÀI 16:9: canh.json (hình ảnh từng cảnh) + audio/canh_N.mp3 + loi_doc_tts.md → .mp4 (Remotion, composition VideoDai).

Dùng:  python pipeline/dung_video_dai.py long/2026-11_park-5-hau-ve                # cả video → video.mp4
       python pipeline/dung_video_dai.py long/2026-11_park-5-hau-ve --canh 1-19    # chỉ cảnh 1–19 → xem_thu_1-19.mp4
       ... --khong-nhac                                                            # không chèn nhạc nền

Trước đó: chạy `python long/<dir>/canh.py` để tạo canh.json; giọng bằng tts_vbee.py.
Phụ đề: lấy chữ trong loi_doc_tts.md, đổi phiên âm về chữ viết đúng (Park Hang-seo, wing-back, AFF Cup…).
"""
import json
import re
import shutil
import subprocess
import sys
from pathlib import Path

from mutagen.mp3 import MP3

ROOT = Path(__file__).resolve().parent.parent
RENDER = ROOT / "render"
PUB = RENDER / "public" / "dai"
FPS = 30
DEM = 0.7  # giây nghỉ sau mỗi câu để hình kịp chạy

# phiên âm → chữ viết trên phụ đề
CHU_VIET = [
    ("Pác Hang-xeo", "Park Hang-seo"), ("ông Pác", "ông Park"), ("uynh-bách", "wing-back"), ("A-ép-ép Cúp", "AFF Cup"),
    ("Vi-en Ếch-xprét", "VnExpress"), ("U hai mươi ba", "U23"), ("Uơn Cúp", "World Cup"), ("Ô-xtrây-li-a", "Australia"),
    ("A-rập Xê-út", "Saudi Arabia"), ("Ô-man", "Oman"), ("In-đô-nê-xi-a", "Indonesia"), ("Xinh-ga-po", "Singapore"),
    ("Kim Xang-xích", "Kim Sang-sik"), ("hai nghìn mười bảy", "2017"), ("hai nghìn mười tám", "2018"),
    ("hai nghìn hai mươi hai", "2022"), ("hai nghìn hai mươi ba", "2023"), ("hai nghìn hai mươi", "2020"),
    ("ba, bốn, ba", "3-4-3"), ("năm, bốn, một", "5-4-1"), ("năm, hai, ba", "5-2-3"),
]


def doc_loi(d: Path) -> dict[int, str]:
    canh, hien = {}, None
    for line in (d / "loi_doc_tts.md").read_text(encoding="utf-8").splitlines():
        m = re.match(r"##\s*canh_(\d+)", line)
        if m:
            hien = int(m.group(1)); canh[hien] = ""
        elif hien is not None and line.strip():
            canh[hien] = (canh[hien] + " " + line.strip()).strip()
    return canh


def viet_lai(s: str) -> str:
    for a, b in CHU_VIET:
        s = s.replace(a, b)
    return s


def cat_cum(s: str, toi_da: int = 62) -> list[str]:
    """Cắt câu thành cụm ≤ toi_da ký tự, ưu tiên cắt ở dấu câu."""
    manh = re.split(r"(?<=[,.:;!?])\s+", s)
    out = []
    for m in manh:
        while len(m) > toi_da:
            i = m.rfind(" ", 0, toi_da)
            out.append(m[:i]); m = m[i + 1:]
        out.append(m)
    gop = []
    for m in out:
        if gop and len(gop[-1]) + len(m) + 1 <= toi_da and not gop[-1].endswith((".", "!", "?")):
            gop[-1] += " " + m
        else:
            gop.append(m)
    return gop


def main() -> int:
    sys.stdout.reconfigure(encoding="utf-8")
    args = sys.argv[1:]
    if not args:
        print(__doc__); return 1
    d = (ROOT / args[0]).resolve() if not Path(args[0]).is_absolute() else Path(args[0])
    hinh = json.loads((d / "canh.json").read_text(encoding="utf-8"))
    loi = doc_loi(d)
    so = sorted(int(k) for k in loi)
    if "--canh" in args:
        a, b = args[args.index("--canh") + 1].split("-")
        so = [n for n in so if int(a) <= n <= int(b)]
        ten_ra = f"xem_thu_{a}-{b}.mp4"
    else:
        ten_ra = "video.mp4"

    if PUB.exists():
        shutil.rmtree(PUB)
    (PUB / "audio").mkdir(parents=True)
    shutil.copy(ROOT / "assets" / "fonts" / "Oswald.ttf", PUB / "Oswald.ttf")
    from render import chep_sfx  # tiếng động bàn thắng → render/public/sfx/
    chep_sfx()
    shutil.copytree(ROOT / "assets" / "persona", PUB / "persona", ignore=shutil.ignore_patterns("*.jpg"))
    # chép ảnh cầu thủ được dùng
    for v in hinh.values():
        for p in v.get("phu", []):
            if p.get("loai") == "ban_thang":
                from PIL import Image
                id_ = p["thu_muc"].split("/")[-1]
                ten = ["chay_a", "chay_b", "bat_nhay", "an_mung", {"danh_dau": "danh_dau", "sut": "sut", "got": "danh_got"}[p["kieu"]]]
                (PUB / "players" / id_).mkdir(parents=True, exist_ok=True)
                p["kt"] = {}
                for n in ten:
                    src = ROOT / "assets" / "players" / id_ / f"{n}.png"
                    if not src.exists() and n == "bat_nhay":  # người sút không có bat_nhay → dùng chay_b
                        src = ROOT / "assets" / "players" / id_ / "chay_b.png"
                    shutil.copy(src, PUB / "players" / id_ / f"{n}.png")
                    p["kt"][n] = list(Image.open(src).size)
            if p.get("loai") == "anh" and p["src"].startswith("dai/players/"):
                rel = p["src"][len("dai/players/"):]
                (PUB / "players" / rel).parent.mkdir(parents=True, exist_ok=True)
                shutil.copy(ROOT / "assets" / "players" / rel, PUB / "players" / rel)

    canh, phu_de, t = [], [], 0.0
    for n in so:
        mp3 = d / "audio" / f"canh_{n}.mp3"
        dai = MP3(mp3).info.length
        dur = dai + DEM
        shutil.copy(mp3, PUB / "audio" / mp3.name)
        v = hinh.get(str(n), {"phu": []})
        canh.append({"id": f"canh_{n}", "start_s": round(t, 3), "dur_s": round(dur, 3), "audio": f"dai/audio/{mp3.name}",
                     **({"sa_ban": v["sa_ban"]} if "sa_ban" in v else {}), "phu": v.get("phu", [])})
        cum = cat_cum(viet_lai(loi[n]))
        tong = sum(len(c) for c in cum)
        s0 = t
        for c in cum:
            s1 = s0 + dai * len(c) / tong
            phu_de.append({"chu": c, "start_s": round(s0, 3), "end_s": round(s1, 3)})
            s0 = s1
        t += dur
    kh = {"fps": FPS, "duration_s": round(t + 0.5, 2), "canh": canh, "phu_de": phu_de}
    if "--khong-nhac" not in args:
        from nhac import chon_nhac  # chọn theo không khí "video_dai" (hoặc --khong-khi <ten>), tránh lặp bài
        kk = args[args.index("--khong-khi") + 1] if "--khong-khi" in args else "video_dai"
        nhac, ghi_nguon = chon_nhac(kk, d.name)
        print(f"  ♪  Nhạc: {ghi_nguon}  → ghi vào dang_bai.md")
        shutil.copy(nhac, PUB / "nhac_nen.mp3")
        kh["nhac"] = {"src": "dai/nhac_nen.mp3", "volume": 0.06}
    props = PUB / "props.json"
    props.write_text(json.dumps({"kh": kh}, ensure_ascii=False), encoding="utf-8")
    print(f"  {len(canh)} cảnh, {t:.1f} giây")

    if "--chi-ke-hoach" in args:
        return 0
    tho = PUB / "tho.mp4"
    npx = "npx.cmd" if sys.platform == "win32" else "npx"
    kq = subprocess.run([npx, "remotion", "render", "src/index.ts", "VideoDai", str(tho), f"--props={props}", "--codec=h264", "--crf=18", "--log=error"], cwd=RENDER)
    if kq.returncode != 0:
        print("  ✗  Render lỗi"); return 1
    import imageio_ffmpeg
    out = d / ten_ra
    ff = [imageio_ffmpeg.get_ffmpeg_exe(), "-hide_banner", "-loglevel", "error", "-y", "-i", str(tho), "-c:v", "libx264", "-pix_fmt", "yuv420p", "-color_range", "tv",
          "-crf", "18", "-preset", "medium", "-c:a", "aac", "-b:a", "192k", "-ar", "44100", "-movflags", "+faststart", str(out)]
    if subprocess.run(ff).returncode != 0:
        print("  ✗  Lỗi ffmpeg"); return 1
    print(f"  ✓  {out.relative_to(ROOT)}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
