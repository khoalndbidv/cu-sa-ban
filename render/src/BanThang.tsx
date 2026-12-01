// Bàn thắng chuyển động — DÙNG CHUNG cho Shorts dọc (1080x1920) và video dài ngang (1920x1080).
// Tư thế vẽ sẵn (Gemini, cùng nét với avatar) + chuyển động giữa các tư thế + bóng/lưới/tia sáng.
// kieu "danh_dau": chay_a/chay_b → nhún → bat_nhay → danh_dau → an_mung
// kieu "sut":      chay_a/chay_b → sut (vô-lê/dứt điểm) → an_mung
// kieu "got":      chay_a/chay_b → quay lưng (chay_a lật ngược) → danh_got (bóng thủ môn đẩy ra, hất gót vào lưới) → an_mung
import React from "react";
import { AbsoluteFill, Audio, Easing, Img, Sequence, interpolate, spring, staticFile, useCurrentFrame, useVideoConfig } from "remotion";
import { Bong } from "./BanThangDong";

export type BanThangProps = {
  kieu: "danh_dau" | "sut" | "got";
  thu_muc: string; // thư mục ảnh tư thế trong public/, ví dụ "dai/players/tantai_00"
  kt: Record<string, [number, number]>; // kích thước ảnh từng tư thế (bộ dựng Python tự điền)
  t_cham: number; // giây (tính từ đầu lớp) bóng chạm đầu/chân — canh đúng lúc giọng đọc nói "đánh đầu"/"dứt điểm"
  chu: string; // chữ lớn sau khi bóng vào (tỷ số)
  chu2?: string; // chữ phụ
  doc?: boolean; // true = Shorts dọc
  sfx?: boolean; // false = tắt tiếng động (mặc định bật; file ở public/sfx/, tạo bằng pipeline/tao_sfx.py)
};

// Tiếng động khớp chuyển động: chạm bóng đúng t_cham, lưới rung lúc bóng vào, khán giả ồ lên rồi lắng.
// Âm lượng để thấp hơn giọng đọc (giọng vẫn là chính).
const TiengDong: React.FC<{ kieu: BanThangProps["kieu"]; T: number }> = ({ kieu, T }) => {
  const { fps } = useVideoConfig();
  const f = (s: number) => Math.max(0, Math.round(s * fps));
  const am = (ten: string, s: number, vol: number) => (
    <Sequence from={f(s)} layout="none"><Audio src={staticFile(`sfx/${ten}.wav`)} volume={vol} /></Sequence>
  );
  return (
    <>
      {kieu === "got" && am("dap", T - 0.87, 0.35)}
      {am(kieu === "danh_dau" ? "dau" : "sut", T - 0.02, 0.55)}
      {am("luoi", T + 0.3, 0.4)}
      {am("khan_gia", T + 0.25, 0.32)}
    </>
  );
};

type BoCuc = { W: number; H: number; DAT: number; cao: number; cmX: number; xChay: number; xMung: number; yStand: number; yChu: number; coChu: number };
const NGANG: BoCuc = { W: 1920, H: 1080, DAT: 930, cao: 560, cmX: 1560, xChay: 760, xMung: 760, yStand: 300, yChu: 70, coChu: 130 };
const DOC: BoCuc = { W: 1080, H: 1920, DAT: 1250, cao: 820, cmX: 880, xChay: 330, xMung: 470, yStand: 560, yChu: 230, coChu: 140 };

const tron = (t: number, a: number, b: number, e = Easing.inOut(Easing.quad)) =>
  interpolate(t, [a, b], [0, 1], { extrapolateLeft: "clamp", extrapolateRight: "clamp", easing: e });
const mix = (a: number, b: number, k: number) => a + (b - a) * k;
type P = { x: number; y: number };
const q = (a: P, c: P, b: P, k: number): P => ({ x: (1 - k) ** 2 * a.x + 2 * (1 - k) * k * c.x + k * k * b.x, y: (1 - k) ** 2 * a.y + 2 * (1 - k) * k * c.y + k * k * b.y });

type Hinh = { ten: string; x: number; y: number; xoay: number; sx: number; sy: number; cao: number };
const DIEM = { danh_dau: [0.97, 0.1], sut: [0.93, 0.71], got: [0.95, 0.64] } as const; // điểm chạm trong ảnh (tỉ lệ)

const toaDo = (h: Hinh, kt: [number, number], u: number, v: number): P => {
  const rong = (h.cao * kt[0]) / kt[1];
  const dx = (u - 0.5) * rong * h.sx, dy = (v - 1) * h.cao * h.sy + (h.cao * h.sy) / 2;
  const a = (h.xoay * Math.PI) / 180;
  return { x: h.x + dx * Math.cos(a) - dy * Math.sin(a), y: h.y - (h.cao * h.sy) / 2 + dx * Math.sin(a) + dy * Math.cos(a) };
};

export const BanThang: React.FC<BanThangProps> = (p) => {
  const frame = useCurrentFrame();
  const { fps } = useVideoConfig();
  const t = frame / fps;
  const L = p.doc ? DOC : NGANG;
  const s = L.cao / 560; // tỉ lệ so với bố cục ngang gốc
  const T = p.t_cham, dd = p.kieu === "danh_dau", gt = p.kieu === "got", DAT = L.DAT;
  const xGot = L.cmX - 330 * s; // đánh gót: đứng sát khung thành, lưng quay về khung thành
  const T_CHAY = dd ? T - 1.0 : gt ? T - 1.1 : T - 0.28;
  const yDinh = DAT - 0.42 * L.cao;
  const cm = { x: L.cmX, tren: DAT - 0.66 * L.cao, duoi: DAT };

  const hinh = (t: number): Hinh => {
    if (t < T_CHAY) {
      const b = Math.sin((Math.PI * t) / 0.13);
      return { ten: Math.floor(t / 0.13) % 2 ? "chay_b" : "chay_a", x: interpolate(t, [0, T_CHAY], [-200 * s, gt ? xGot : dd ? L.xChay : L.xChay + 80 * s]),
        y: DAT - 16 * s * Math.abs(b), xoay: 0, sx: 1, sy: 1, cao: L.cao };
    }
    if (dd) {
      const x0 = L.xChay;
      if (t < T - 0.78) { const k = tron(t, T - 1.0, T - 0.78); return { ten: "chay_b", x: x0 + 30 * s * k, y: DAT, xoay: 0, sx: mix(1, 1.1, k), sy: mix(1, 0.86, k), cao: L.cao }; }
      if (t < T - 0.3) { const k = tron(t, T - 0.78, T - 0.3, Easing.out(Easing.quad)); const g = 1 + 0.1 * (1 - tron(t, T - 0.78, T - 0.6));
        return { ten: "bat_nhay", x: x0 + mix(30, 90, k) * s, y: mix(DAT, yDinh + 40 * s, k), xoay: 0, sx: 2 - g, sy: g, cao: L.cao }; }
      if (t < T + 0.55) {
        const len = tron(t, T - 0.3, T, Easing.out(Easing.quad)), gat = tron(t, T - 0.05, T + 0.08, Easing.out(Easing.cubic)), xuong = tron(t, T + 0.08, T + 0.55, Easing.in(Easing.quad));
        return { ten: "danh_dau", x: x0 + (mix(90, 120, len) + 40 * xuong) * s, y: mix(yDinh + 40 * s, yDinh, len) + (DAT - yDinh) * xuong,
          xoay: -10 + 26 * gat - 10 * xuong, sx: 1, sy: 1, cao: L.cao * 1.07 };
      }
    } else if (gt) {
      if (t < T - 0.25) { // quay lưng về khung thành, nhún chờ bóng bật ra
        const u = t - T_CHAY, k = tron(t, T_CHAY, T_CHAY + 0.15);
        return { ten: "chay_a", x: xGot + 20 * s * k, y: DAT - 10 * s * Math.abs(Math.sin((Math.PI * u) / 0.25)), xoay: 0, sx: -1, sy: 1, cao: L.cao };
      }
      if (t < T + 0.45) {
        const k = tron(t, T - 0.25, T + 0.05, Easing.out(Easing.quad)), ve = tron(t, T + 0.1, T + 0.45);
        return { ten: "danh_got", x: xGot + 20 * s, y: DAT, xoay: mix(0, -7, k) + 7 * ve, sx: 1, sy: 1, cao: L.cao * 1.04 };
      }
    } else if (t < T + 0.45) {
      const k = tron(t, T - 0.28, T + 0.1, Easing.out(Easing.quad));
      return { ten: "sut", x: L.xChay + mix(80, 140, k) * s, y: DAT - 10 * s * Math.sin(k * Math.PI), xoay: -6 + 10 * k, sx: 1, sy: 1, cao: L.cao * 1.04 };
    }
    const T_MUNG = dd ? T + 0.55 : T + 0.45, xNoi = gt ? xGot + 20 * s : L.xChay + (dd ? 160 : 140) * s;
    if (t < T_MUNG + 0.15) { const k = tron(t, T_MUNG, T_MUNG + 0.15); return { ten: "bat_nhay", x: xNoi, y: DAT, xoay: 0, sx: mix(1.12, 1, k), sy: mix(0.85, 1, k), cao: L.cao }; }
    const u = t - T_MUNG - 0.15, nay = Math.abs(Math.sin((Math.PI * u) / 0.45)), sc = 1 + 0.1 * tron(u, 0, 0.8);
    return { ten: "an_mung", x: mix(xNoi, L.xMung, tron(u, 0, 0.8)), y: DAT - 60 * s * nay, xoay: 4 * Math.sin((2 * Math.PI * u) / 0.9), sx: sc, sy: sc, cao: L.cao * 1.07 };
  };

  const hc = hinh(T);
  const diem = toaDo(hc, p.kt[hc.ten], DIEM[p.kieu][0], DIEM[p.kieu][1]);
  const vaoLuoi = gt ? { x: cm.x + 90 * s, y: DAT - 120 * s } : { x: cm.x + 80 * s, y: cm.tren + 70 * s };
  const chan = { x: cm.x + 30 * s, y: cm.tren + 140 * s }; // đánh gót: chỗ thủ môn đẩy bóng ra
  const bong = (() => {
    const tBat = T - (dd ? 1.7 : gt ? 1.45 : 1.3);
    if (t < tBat) return null;
    if (gt && t < T - 0.85) { // cú sút (đồng đội) bay qua sau lưng vào khung thành
      const k = tron(t, tBat, T - 0.85, Easing.linear);
      return { ...q({ x: -80, y: DAT - 200 * s }, { x: cm.x / 2, y: DAT - 330 * s }, chan, k), quay: t * 800, sau: true };
    }
    if (gt && t < T) { // thủ môn đẩy ra → bóng vòng lên rồi rơi xuống gót
      const k = tron(t, T - 0.85, T, Easing.linear);
      return { ...q(chan, { x: (chan.x + diem.x) / 2 + 40 * s, y: diem.y - 520 * s }, diem, k), quay: -t * 600, sau: false };
    }
    if (t < T) {
      const k = tron(t, tBat, T, Easing.linear);
      const a = dd ? { x: -80, y: DAT - 550 * s } : { x: -80, y: DAT - 170 * s };
      const c = dd ? { x: diem.x + 260 * s, y: diem.y - 460 * s } : { x: (diem.x - 80) / 2, y: DAT - 330 * s };
      return { ...q(a, c, diem, k), quay: t * 500, sau: false };
    }
    if (t < T + 0.32) {
      const k = tron(t, T, T + 0.32, Easing.linear);
      const c = dd ? { x: diem.x + 120 * s, y: diem.y - 160 * s } : gt ? { x: (diem.x + vaoLuoi.x) / 2, y: diem.y - 90 * s } : { x: (diem.x + vaoLuoi.x) / 2, y: diem.y - 120 * s };
      return { ...q(diem, c, vaoLuoi, k), quay: t * 1000, sau: dd && k < 0.5 };
    }
    const k = tron(t, T + 0.32, T + 0.9, Easing.bounce);
    return { x: mix(vaoLuoi.x, vaoLuoi.x + 50 * s, k), y: mix(vaoLuoi.y, DAT - 26 * s, k), quay: t * 300, sau: false };
  })();

  const h = hinh(t);
  const zoom = 1 + 0.12 * tron(t, T - 0.8, T) - 0.12 * tron(t, T + 0.3, T + 1.0);
  const rung = t > T && t < T + 0.22 ? Math.sin(t * 90) * 14 * (1 - (t - T) / 0.22) : 0;
  const luoi = t > T + 0.3 ? Math.sin((t - T) * 30) * Math.exp(-(t - T - 0.3) * 4) : 0;
  const tySo = spring({ frame: frame - Math.round((T + 0.35) * fps), fps, config: { damping: 9, mass: 0.6 } });
  const tySo2 = spring({ frame: frame - Math.round((T + 1.3) * fps), fps, config: { damping: 12, mass: 0.6 } });
  const tia = tron(t, T, T + 0.3, Easing.out(Easing.quad));
  const tiaChan = gt ? tron(t, T - 0.87, T - 0.6, Easing.out(Easing.quad)) : 0; // lóe trắng lúc thủ môn đẩy bóng

  // Ảnh tư thế vẽ bằng <Img> (Remotion chờ ảnh tải xong mới chụp khung → không chớp mất hình)
  const Sprite: React.FC<{ h: Hinh; mo?: number }> = ({ h, mo }) => {
    const kt = p.kt[h.ten];
    const rong = (h.cao * kt[0]) / kt[1];
    const c = (h.cao * h.sy) / 2;
    return (
      <Img src={staticFile(`${p.thu_muc}/${h.ten}.png`)} style={{
        position: "absolute", left: h.x - rong / 2, top: h.y - h.cao, width: rong, height: h.cao, opacity: mo ?? 1,
        transformOrigin: `${rong / 2}px ${h.cao}px`,
        transform: `translate(0px, ${-c}px) rotate(${h.xoay}deg) translate(0px, ${c}px) scale(${h.sx}, ${h.sy})`,
      }} />
    );
  };
  const VeBong = bong ? <Bong x={bong.x} y={bong.y} quay={bong.quay} /> : null;
  const vien = (px: number) => `${px}px ${px}px 0 #111, -${px}px ${px}px 0 #111, ${px}px -${px}px 0 #111, -${px}px -${px}px 0 #111`;
  const W = L.W, H = L.H, yBien = L.yStand + 260 * (p.doc ? 1.2 : 1);

  return (
    <AbsoluteFill>
      {p.sfx !== false && <TiengDong kieu={p.kieu} T={T} />}
      <div style={{ position: "absolute", left: 0, top: 0, width: W, height: H, transform: `translate(${rung}px, ${rung * 0.5}px) scale(${zoom})`, transformOrigin: `${diem.x}px ${diem.y + 150 * s}px` }}>
        <svg width={W} height={H} viewBox={`0 0 ${W} ${H}`} style={{ position: "absolute", left: 0, top: 0 }}>
        <defs><linearGradient id="troiBT" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stopColor="#0b5159" /><stop offset="1" stopColor="#1b7a73" /></linearGradient></defs>
        <rect width={W} height={H} fill="url(#troiBT)" />
        {Array.from({ length: 7 }).map((_, r) => Array.from({ length: Math.ceil(W / 47) + 1 }).map((_, c) => (
          <circle key={`${r}-${c}`} cx={c * 47 + (r % 2) * 23} cy={L.yStand + r * 44} r={14} fill={["#c0392b", "#e74c3c", "#f1c40f", "#ecf0f1", "#2c3e50"][(r * 7 + c * 3) % 5]} opacity={0.5} />
        )))}
        <rect y={yBien} width={W} height={28} fill="#0a3d43" />
        <text x={W / 2} y={yBien + 21} textAnchor="middle" fontFamily="Oswald" fontWeight={700} fontSize={22} fill="#fff" opacity={0.8}>CÚ SA BÀN · CÚ SA BÀN · CÚ SA BÀN</text>
        {Array.from({ length: 12 }).map((_, i) => <rect key={i} y={yBien + 28 + i * 90} width={W} height={90} fill={i % 2 ? "#3fae49" : "#57c25a"} />)}
        <rect y={DAT - 4} width={W} height={8} fill="#fff" opacity={0.9} />
        {Array.from({ length: 9 }).map((_, i) => <path key={`n${i}`} d={`M ${cm.x} ${cm.tren + i * (cm.duoi - cm.tren) / 8.5} q ${100 * s + luoi * 30} ${luoi * 20} ${200 * s} ${i * 4}`} stroke="#fff" strokeWidth={3} fill="none" opacity={0.75} />)}
        {Array.from({ length: 6 }).map((_, i) => <path key={`d${i}`} d={`M ${cm.x + i * 40 * s + luoi * 15} ${cm.tren} L ${cm.x + i * 40 * s + luoi * 25} ${cm.duoi}`} stroke="#fff" strokeWidth={3} opacity={0.75} />)}
        <rect x={cm.x - 13} y={cm.tren - 13} width={26} height={cm.duoi - cm.tren + 13} fill="#fff" stroke="#1a1a1a" strokeWidth={5} />
        <rect x={cm.x - 13} y={cm.tren - 13} width={230 * s} height={26} fill="#fff" stroke="#1a1a1a" strokeWidth={5} />
        <ellipse cx={h.x} cy={DAT} rx={150 * s * (1 - Math.min(0.6, (DAT - h.y) / (600 * s)))} ry={20 * s} fill="#000" opacity={0.22} />
        {t < T_CHAY && t > T_CHAY - 1.2 && [0, 1, 2].map((i) => <rect key={i} x={h.x - 330 * s - i * 30} y={DAT - (470 - i * 120) * s} width={(150 - i * 30) * s} height={9} rx={5} fill="#fff" opacity={0.5} />)}
        {bong?.sau && VeBong}
        </svg>
        {t > T - 0.02 && t < T + 0.14 && [0.03, 0.06].map((d) => <Sprite key={d} h={hinh(t - d)} mo={0.3} />)}
        <Sprite h={h} />
        <svg width={W} height={H} viewBox={`0 0 ${W} ${H}`} style={{ position: "absolute", left: 0, top: 0 }}>
        {bong && !bong.sau && VeBong}
        {tiaChan > 0 && tiaChan < 1 && (
          <polygon points={Array.from({ length: 12 }).map((_, i) => { const r = i % 2 ? 30 : 80, a = (i * Math.PI) / 6; return `${Math.cos(a) * r},${Math.sin(a) * r}`; }).join(" ")}
            transform={`translate(${chan.x} ${chan.y}) scale(${(0.5 + 1.0 * tiaChan) * s})`} fill="#fff" stroke="#1a1a1a" strokeWidth={5} opacity={1 - tiaChan} />
        )}
        {tia > 0 && tia < 1 && (
          <polygon points={Array.from({ length: 16 }).map((_, i) => { const r = i % 2 ? 40 : 110, a = (i * Math.PI) / 8; return `${Math.cos(a) * r},${Math.sin(a) * r}`; }).join(" ")}
            transform={`translate(${diem.x} ${diem.y}) scale(${(0.5 + 1.2 * tia) * s})`} fill="#FFE600" stroke="#1a1a1a" strokeWidth={6} opacity={1 - tia} />
        )}
        </svg>
      </div>
      {t > T + 0.3 && (
        <div style={{ position: "absolute", top: L.yChu, width: "100%", textAlign: "center", fontFamily: "Oswald", fontWeight: 700, fontSize: L.coChu, color: "#FFE600",
          textShadow: vien(6), transform: `scale(${tySo})`, lineHeight: 1.05, whiteSpace: "pre-line" }}>{p.chu}</div>
      )}
      {p.chu2 && t > T + 1.25 && (
        <div style={{ position: "absolute", top: L.yChu + L.coChu * 1.25, width: "100%", padding: "0 5%", boxSizing: "border-box", textAlign: "center", fontFamily: "Oswald", fontWeight: 700,
          fontSize: p.doc ? 58 : 64, color: "#fff", textShadow: vien(4), transform: `scale(${tySo2})` }}>{p.chu2}</div>
      )}
    </AbsoluteFill>
  );
};
