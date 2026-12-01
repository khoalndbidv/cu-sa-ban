"""Tạo hiệu ứng âm thanh (SFX) cho bàn thắng chuyển động — TỔNG HỢP BẰNG CODE, không tải file ngoài
→ không có rủi ro bản quyền / Content ID.

Dùng:  python pipeline/tao_sfx.py          # tạo lại toàn bộ file trong assets/sfx/
Ra:    assets/sfx/sut.wav       tiếng chân sút bóng (bụp chắc)
       assets/sfx/dau.wav       tiếng đánh đầu (bụp trầm, mềm hơn)
       assets/sfx/luoi.wav      bóng vào lưới (sột soạt)
       assets/sfx/khan_gia.wav  khán giả ồ lên rồi lắng dần (~3.5 giây)
       assets/sfx/dap.wav       thủ môn đẩy bóng (dùng cho kiểu "got")
Bộ dựng (render.py, dung_video_dai.py) tự chép assets/sfx/ sang render/public/sfx/.
Chỉ dùng thư viện có sẵn của Python (math, random, wave).
"""
import math
import random
import struct
import wave
from pathlib import Path

SR = 44100
OUT = Path(__file__).resolve().parent.parent / "assets" / "sfx"


def luu(ten: str, x: list[float], dinh: float = 0.9) -> None:
    m = max(1e-9, max(abs(v) for v in x))
    k = dinh / m
    OUT.mkdir(parents=True, exist_ok=True)
    with wave.open(str(OUT / ten), "wb") as w:
        w.setnchannels(1)
        w.setsampwidth(2)
        w.setframerate(SR)
        w.writeframes(b"".join(struct.pack("<h", int(max(-1, min(1, v * k)) * 32767)) for v in x))
    print(f"  ✓  {OUT / ten}  ({len(x) / SR:.2f}s)")


def loc_thong(x: list[float], f: float, q: float = 0.7, kieu: str = "thap") -> list[float]:
    """Bộ lọc biquad (thấp/cao/dải) — công thức RBJ cookbook."""
    w0 = 2 * math.pi * f / SR
    a = math.sin(w0) / (2 * q)
    c = math.cos(w0)
    if kieu == "thap":
        b0, b1, b2 = (1 - c) / 2, 1 - c, (1 - c) / 2
    elif kieu == "cao":
        b0, b1, b2 = (1 + c) / 2, -(1 + c), (1 + c) / 2
    else:  # dải
        b0, b1, b2 = a, 0.0, -a
    a0, a1, a2 = 1 + a, -2 * c, 1 - a
    b0, b1, b2, a1, a2 = b0 / a0, b1 / a0, b2 / a0, a1 / a0, a2 / a0
    y, x1, x2, y1, y2 = [], 0.0, 0.0, 0.0, 0.0
    for v in x:
        o = b0 * v + b1 * x1 + b2 * x2 - a1 * y1 - a2 * y2
        x2, x1, y2, y1 = x1, v, y1, o
        y.append(o)
    return y


def nhieu(n: int, rd: random.Random) -> list[float]:
    return [rd.uniform(-1, 1) for _ in range(n)]


def bup(f0: float, f1: float, giam: float, dai: float, click: float, loc_click: float, rd: random.Random) -> list[float]:
    """Tiếng va chạm: sóng sin trượt tần số (thân tiếng) + tiếng tách ngắn (bề mặt bóng)."""
    n = int(dai * SR)
    out, pha = [], 0.0
    ck = loc_thong(nhieu(n, rd), loc_click, 0.8, "dai")
    for i in range(n):
        t = i / SR
        f = f1 + (f0 - f1) * math.exp(-t * 35)
        pha += 2 * math.pi * f / SR
        than = math.sin(pha) * math.exp(-t * giam)
        tach = ck[i] * click * math.exp(-t * 180)
        out.append(than + tach)
    return out


def luoi(rd: random.Random) -> list[float]:
    n = int(0.75 * SR)
    x = loc_thong(loc_thong(nhieu(n, rd), 2500, 0.6, "dai"), 900, 0.7, "cao")
    # sột soạt: biên độ rung ngẫu nhiên như dây lưới va nhau
    out, g = [], 0.0
    for i in range(n):
        t = i / SR
        if i % 300 == 0:
            g = rd.uniform(0.4, 1.0)
        env = min(1, t / 0.012) * math.exp(-t * 5.5)
        out.append(x[i] * env * g)
    return out


def khan_gia(rd: random.Random) -> list[float]:
    """Đám đông 'ồ' lên: nhiều giọng (răng cưa lệch cao độ, rung nhẹ) qua lọc formant + nền ồn ào."""
    dai = 3.6
    n = int(dai * SR)
    env = [min(1, (i / SR) / 0.35) ** 1.5 * (1 if i / SR < 1.2 else math.exp(-((i / SR) - 1.2) * 1.1)) for i in range(n)]
    giong = [0.0] * n
    for _ in range(36):
        f = rd.uniform(130, 330)
        rung, toc, pha, tre = rd.uniform(0.01, 0.03), rd.uniform(4, 7), rd.random(), rd.uniform(0, 0.25)
        bien = rd.uniform(0.4, 1.0)
        for i in range(int(tre * SR), n):
            t = i / SR
            # cao độ hơi lên khi hò reo rồi chùng xuống
            ff = f * (1 + 0.12 * min(1, t / 0.4) - 0.06 * max(0, t - 1.2) / 2.4) * (1 + rung * math.sin(2 * math.pi * toc * t))
            pha = (pha + ff / SR) % 1.0
            giong[i] += (2 * pha - 1) * bien
    # formant nguyên âm "ô/a" (~650 Hz và ~1100 Hz)
    g = [a + b for a, b in zip(loc_thong(giong, 650, 2.0, "dai"), loc_thong(giong, 1100, 3.0, "dai"))]
    nen = loc_thong(loc_thong(nhieu(n, rd), 1800, 0.7, "thap"), 200, 0.7, "cao")
    mg, mn = max(abs(v) for v in g), max(abs(v) for v in nen)
    return [(0.75 * g[i] / mg + 0.45 * nen[i] / mn) * env[i] for i in range(n)]


def main() -> None:
    import sys
    sys.stdout.reconfigure(encoding="utf-8")
    rd = random.Random(2026)  # cố định để chạy lại ra đúng tiếng cũ
    luu("sut.wav", bup(190, 55, 22, 0.35, 0.9, 3000, rd))
    luu("dau.wav", bup(150, 65, 28, 0.30, 0.35, 1400, rd))
    luu("dap.wav", bup(230, 90, 30, 0.25, 0.6, 2200, rd), 0.7)
    luu("luoi.wav", luoi(rd), 0.8)
    luu("khan_gia.wav", khan_gia(rd), 0.85)


if __name__ == "__main__":
    main()
