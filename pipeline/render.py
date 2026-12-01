"""Dựng video tự động: scene_graph.json + giọng + sa bàn + avatar + phụ đề → output.mp4 (Remotion).

Dùng:  python pipeline/render.py matches/2026-11-01_LIV-ARS
       python pipeline/render.py matches/2026-11-01_LIV-ARS --khong-nhac   # bản TikTok/Facebook → output_tiktok.mp4
       python pipeline/render.py matches/2026-11-01_LIV-ARS --sa-ban-tinh  # dùng ảnh PNG tĩnh thay sa bàn động
       python pipeline/render.py matches/2026-11-01_LIV-ARS --ten output_thu.mp4

Cần có trước: audio/canh_N.mp3 (tts_vbee.py), sa_ban/*.png (ve_sa_ban.py), phu_de.srt (tao_phu_de.py, không bắt buộc).
"""
import json
import re
import shutil
import subprocess
import sys
from pathlib import Path

from jsonschema import Draft202012Validator
from mutagen.mp3 import MP3

ROOT = Path(__file__).resolve().parent.parent
RENDER = ROOT / "render"
JOB = RENDER / "public" / "job"
FPS, W, H = 30, 1080, 1920


def doc_srt(p: Path) -> list[dict]:
    def giay(s: str) -> float:
        h, m, rest = s.split(":")
        sec, ms = rest.split(",")
        return int(h) * 3600 + int(m) * 60 + int(sec) + int(ms) / 1000

    subs = []
    for khoi in p.read_text(encoding="utf-8").strip().split("\n\n"):
        dong = khoi.strip().splitlines()
        a, b = dong[1].split(" --> ")
        subs.append({"text": " ".join(dong[2:]), "start_s": giay(a), "end_s": giay(b)})
    return subs


def chep(src: Path, ten: str) -> str:
    """Chép file vào public/job/ và trả về đường dẫn dùng trong Remotion."""
    if not src.exists():
        sys.exit(f"✗  Thiếu file: {src}")
    dst = JOB / ten
    dst.parent.mkdir(parents=True, exist_ok=True)
    shutil.copyfile(src, dst)
    return f"job/{ten}"


def chep_sfx() -> None:
    """Chép tiếng động bàn thắng (assets/sfx/, tạo bằng tao_sfx.py) sang render/public/sfx/."""
    sfx = ROOT / "assets" / "sfx"
    if not (sfx / "khan_gia.wav").exists():
        sys.exit("✗  Thiếu tiếng động — chạy: python pipeline/tao_sfx.py")
    shutil.copytree(sfx, RENDER / "public" / "sfx", dirs_exist_ok=True)


def anh_avatar(id_: str, bieu_cam: str) -> Path:
    if id_ == "persona":
        return ROOT / "assets" / "persona" / f"{bieu_cam}.png"
    return ROOT / "assets" / "players" / id_ / f"{bieu_cam}.png"


# Biểu cảm → kiểu chuyển động liên tục của avatar
DONG = {"an_mung": "nhay", "cuoi_lon": "nhay"}


def lap_ke_hoach(match_dir: Path, co_nhac: bool, sa_ban_dong: bool = True) -> dict:
    sg = json.loads((match_dir / "scene_graph.json").read_text(encoding="utf-8"))
    schema = json.loads((ROOT / "schemas" / "scene_graph.schema.json").read_text(encoding="utf-8"))
    loi = sorted(Draft202012Validator(schema).iter_errors(sg), key=lambda e: list(e.path))
    if loi:
        for e in loi:
            print(f"  ✗  scene_graph.json {list(e.path)}: {e.message}")
        sys.exit(1)

    sb_file = match_dir / "sa_ban.json"
    sb = json.loads(sb_file.read_text(encoding="utf-8")) if sb_file.exists() else {"khung": [], "doi": {}}
    khung = {k["ten"]: k for k in sb["khung"]}

    toc_do = sg.get("voice_speed", 1.0)
    plan = {"fps": FPS, "width": W, "height": H, "background": chep(
        ROOT / "assets" / "stadium" / "san_doc_1080x1920.png", "san.png"),
        "voice": [], "layers": [], "texts": [], "subtitles": [], "subtitle_y": sg.get("subtitle_y", 0.77)}
    chep(ROOT / "assets" / "fonts" / "Oswald.ttf", "Oswald.ttf")

    t0 = 0.0
    for canh in sg["scenes"]:
        mp3 = match_dir / canh["voiceover"]
        dai = MP3(mp3).info.length / toc_do
        plan["voice"].append({"src": chep(mp3, f"audio/{mp3.name}"), "start_s": round(t0, 3), "rate": toc_do})
        for l in canh.get("layers", []):
            a = t0 + dai * l.get("tu", 0)
            b = t0 + dai * l.get("den", 1)
            if l["loai"] == "sa_ban" and sa_ban_dong and l["ten"] in khung and "bang" not in khung[l["ten"]]:
                # sa bàn chuyển động: Remotion vẽ SVG từ sa_ban.json (bảng xếp hạng vẫn dùng PNG)
                plan["layers"].append({"board": {"khung": khung[l["ten"]], "doi": sb["doi"]},
                                       "start_s": a, "end_s": b, "x": 0.5, "y": 0.5, "w": 1,
                                       "vao": l.get("tu", 0) == 0})
            elif l["loai"] == "sa_ban":
                src = chep(match_dir / "sa_ban" / f"{l['ten']}.png", f"sa_ban/{l['ten']}.png")
                plan["layers"].append({"src": src, "start_s": a, "end_s": b, "x": 0.5, "y": 0.5, "w": 1})
            elif l["loai"] == "ban_thang":
                # bàn thắng chuyển động: chép ảnh tư thế của cầu thủ, đo kích thước, tính giây chạm bóng
                from PIL import Image
                ten = ["chay_a", "chay_b", "bat_nhay", "an_mung", {"danh_dau": "danh_dau", "sut": "sut", "got": "danh_got"}[l["kieu"]]]
                kt = {}
                for n in ten:
                    f = ROOT / "assets" / "players" / l["id"] / f"{n}.png"
                    if not f.exists() and n == "bat_nhay":
                        f = f.with_name("chay_b.png")  # người sút không cần ảnh bật nhảy
                    if not f.exists():
                        sys.exit(f"✗  Thiếu tư thế {l['id']}/{n}.png — chạy: python pipeline/tao_avatar.py {l['id']}:{n}")
                    chep(f, f"players/{l['id']}/{n}.png")
                    kt[n] = list(Image.open(f).size)
                plan["layers"].append({"ban_thang": {"kieu": l["kieu"], "thu_muc": f"job/players/{l['id']}", "kt": kt,
                                                     "t_cham": round(t0 + dai * l["t_cham"] - a, 3), "chu": l.get("chu", ""),
                                                     **({"chu2": l["chu2"]} if l.get("chu2") else {})},
                                       "start_s": a, "end_s": b, "x": 0.5, "y": 0.5, "w": 1})
            elif l["loai"] == "avatar":
                src = chep(anh_avatar(l["id"], l["bieu_cam"]), f"avatar/{l['id']}_{l['bieu_cam']}.png")
                plan["layers"].append({"src": src, "start_s": a, "end_s": b, "x": l.get("x", 0.5),
                                       "y": l.get("y", 0.6), "w": l.get("w", 0.6), "anim": l.get("anim", "none"),
                                       "dong": l.get("dong", DONG.get(l["bieu_cam"], "tho"))})
            else:
                plan["texts"].append({"text": l["chu"], "start_s": a, "end_s": b, "x": 0.5, "y": l.get("y", 0.25),
                                      "size": l.get("co", 90), "color": l.get("mau", "#FFFFFF"), "pop": True})
        print(f"  {canh['id']:<16} {t0:5.1f}s → {t0 + dai:5.1f}s")
        t0 += dai

    # ảnh sa bàn/avatar vẽ trước, chữ vẽ sau; trong cùng loại: lớp khai báo sau nằm trên
    plan["duration_s"] = round(t0 + 0.3, 3)
    if t0 > sg["duration_s"]:
        print(f"  ⚠  Giọng dài {t0:.1f}s, vượt mục tiêu {sg['duration_s']}s")

    srt = match_dir / "phu_de.srt"
    if srt.exists():
        plan["subtitles"] = doc_srt(srt)
    else:
        print("  ⚠  Chưa có phu_de.srt — chạy: python pipeline/tao_phu_de.py " + str(match_dir) + f" {toc_do}")

    if co_nhac and sg.get("music"):
        m = sg["music"]
        if m.get("khong_khi"):  # chọn nhạc tự động theo không khí (assets/music/nhac.json), tránh lặp bài
            from nhac import chon_nhac
            src, ghi_nguon = chon_nhac(m["khong_khi"], match_dir.name)
            print(f"  ♪  Nhạc: {ghi_nguon}  → ghi vào dang_bai.md")
        else:
            src = match_dir / m["src"]
        plan["music"] = {"src": chep(src, "nhac_nen.mp3"),
                         "volume": 10 ** (m.get("volume_db", -20) / 20), "fade_out_s": m.get("fade_out_s", 1)}
    return plan


def main() -> int:
    args = sys.argv[1:]
    if not args or args[0].startswith("--"):
        print(__doc__)
        return 1
    match_dir = Path(args[0]).resolve()
    co_nhac = "--khong-nhac" not in args
    ten = args[args.index("--ten") + 1] if "--ten" in args else ("output.mp4" if co_nhac else "output_tiktok.mp4")

    if JOB.exists():
        shutil.rmtree(JOB)
    JOB.mkdir(parents=True)
    chep_sfx()
    plan = lap_ke_hoach(match_dir, co_nhac, "--sa-ban-tinh" not in args)
    props = JOB / "props.json"
    props.write_text(json.dumps({"plan": plan}, ensure_ascii=False), encoding="utf-8")

    out = match_dir / ten
    tho = JOB / "render_tho.mp4"
    npx = "npx.cmd" if sys.platform == "win32" else "npx"
    cmd = [npx, "remotion", "render", "src/index.ts", "Video", str(tho), f"--props={props}", "--codec=h264", "--crf=16"]
    print("  … đang render (lần đầu có thể mất vài phút để tải trình duyệt dựng hình)")
    kq = subprocess.run(cmd, cwd=RENDER)
    if kq.returncode != 0:
        print("  ✗  Render lỗi — xem thông báo ở trên")
        return kq.returncode

    # Chuẩn hóa cho TikTok/YouTube: hệ màu yuv420p (Remotion xuất yuvj420p), AAC 192k 44.1kHz, phát được khi đang tải
    import imageio_ffmpeg
    ff = [imageio_ffmpeg.get_ffmpeg_exe(), "-hide_banner", "-loglevel", "error", "-y", "-i", str(tho),
          "-c:v", "libx264", "-pix_fmt", "yuv420p", "-color_range", "tv", "-crf", "18", "-preset", "slow",
          "-c:a", "aac", "-b:a", "192k", "-ar", "44100", "-movflags", "+faststart", str(out)]
    if subprocess.run(ff).returncode != 0:
        print("  ✗  Lỗi chuẩn hóa ffmpeg")
        return 1
    print(f"  ✓  {out}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
