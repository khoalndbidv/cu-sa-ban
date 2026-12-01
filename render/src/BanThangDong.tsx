// BẢN THỬ 2 — bàn thắng chuyển động bằng TƯ THẾ VẼ SẴN (Gemini, cùng nét với avatar) + chuyển động giữa các tư thế.
// Minh Tâm đánh đầu (U23 VN – Thái Lan, phút 17), khớp lời bình cảnh 3.
// Render: npx remotion render src/index.ts BanThangDong ../matches/2026-11-10_VIE-THA/thu_motion_2.mp4
import React from "react";
import { AbsoluteFill, Audio, Easing, interpolate, spring, staticFile, useCurrentFrame, useVideoConfig } from "remotion";
import { loadFont } from "@remotion/fonts";

loadFont({ family: "Oswald", url: staticFile("thu/Oswald.ttf"), weight: "700" });

const W = 1080, H = 1920, DAT = 1410;

// Tư thế: tên ảnh, tỉ lệ rộng/cao, chiều cao hiển thị (px)
const TT = {
  chay_a: { r: 883 / 1180, h: 860 },
  chay_b: { r: 863 / 1141, h: 860 },
  bat_nhay: { r: 874 / 1124, h: 860 },
  danh_dau: { r: 627 / 1131, h: 920 },
  an_mung: { r: 805 / 1133, h: 860 },
} as const;
type Ten = keyof typeof TT;
type Hinh = { ten: Ten; x: number; y: number; xoay: number; sx: number; sy: number; mo?: number };

// Mốc thời gian khớp lời bình: "bóng tạt" ~0.8s, "bật cao" ~2.1s, "đầu" ~3.2s, "Một–không" ~4.2s
const T_NHUN = 2.2, T_BAT = 2.42, T_NGA = 2.95, T_CHAM = 3.25, T_XUONG = 3.8, T_MUNG = 3.95, T_TAT = 1.55;
const XOAY_CHAM = 10; // góc lúc bóng chạm (giữa cú gật đầu)

const tron = (t: number, a: number, b: number, e = Easing.inOut(Easing.quad)) =>
  interpolate(t, [a, b], [0, 1], { extrapolateLeft: "clamp", extrapolateRight: "clamp", easing: e });
const mix = (a: number, b: number, k: number) => a + (b - a) * k;

const hinhLuc = (t: number): Hinh => {
  if (t < T_NHUN) {
    const p = Math.sin((Math.PI * t) / 0.13);
    return { ten: Math.floor(t / 0.13) % 2 ? "chay_b" : "chay_a", x: interpolate(t, [0, T_NHUN], [-260, 430]),
      y: DAT - 22 * Math.abs(p), xoay: 0, sx: 1, sy: 1 };
  }
  if (t < T_BAT) {
    const k = tron(t, T_NHUN, T_BAT);
    return { ten: "chay_b", x: mix(430, 470, k), y: DAT, xoay: 0, sx: mix(1, 1.1, k), sy: mix(1, 0.85, k) };
  }
  if (t < T_NGA) {
    const k = tron(t, T_BAT, T_NGA, Easing.out(Easing.quad));
    const gian = 1 + 0.12 * (1 - tron(t, T_BAT, T_BAT + 0.18));
    return { ten: "bat_nhay", x: mix(470, 560, k), y: mix(DAT, 1060, k), xoay: 0, sx: 2 - gian, sy: gian };
  }
  if (t < T_CHAM) {
    const k = tron(t, T_NGA, T_CHAM, Easing.out(Easing.quad));
    return { ten: "danh_dau", x: mix(560, 600, k), y: mix(1060, 990, k), xoay: mix(0, -14, k), sx: 1, sy: 1 };
  }
  if (t < T_XUONG) {
    const gat = tron(t, T_CHAM - 0.04, T_CHAM + 0.08, Easing.out(Easing.cubic)); // gật đầu thật nhanh
    const k = tron(t, T_CHAM + 0.08, T_XUONG, Easing.in(Easing.quad));
    return { ten: "danh_dau", x: mix(600, 670, k), y: mix(990, DAT, k), xoay: mix(-14, 30, gat) - 18 * k, sx: 1, sy: 1 };
  }
  if (t < T_MUNG) {
    const k = tron(t, T_XUONG, T_MUNG);
    return { ten: "bat_nhay", x: 670, y: DAT, xoay: 0, sx: mix(1.12, 1, k), sy: mix(0.84, 1, k) };
  }
  const u = t - T_MUNG;
  const nay = Math.abs(Math.sin((Math.PI * u) / 0.45));
  const s = 1 + 0.12 * tron(t, T_MUNG, T_MUNG + 0.8);
  return { ten: "an_mung", x: mix(670, 560, tron(t, T_MUNG, T_MUNG + 0.8)), y: DAT - 70 * nay, xoay: 4 * Math.sin((2 * Math.PI * u) / 0.9),
    sx: s * (1 + 0.04 * (1 - nay)), sy: s * (1 - 0.04 * (1 - nay)) };
};

// Gốc toạ độ = điểm giữa hai bàn chân; xoay quanh giữa thân; co giãn quanh bàn chân
const Sprite: React.FC<{ h: Hinh }> = ({ h }) => {
  const { r, h: cao } = TT[h.ten];
  const rong = cao * r;
  return (
    <g transform={`translate(${h.x} ${h.y}) rotate(${h.xoay} 0 ${-cao / 2}) scale(${h.sx} ${h.sy})`} opacity={h.mo ?? 1}>
      <image href={staticFile(`thu/${h.ten}.png`)} x={-rong / 2} y={-cao} width={rong} height={cao} />
    </g>
  );
};

// Trán trong ảnh danh_dau (tỉ lệ 0–1 theo ảnh) → toạ độ khung hình
const tranLuc = (x: number, y: number, xoay: number) => {
  const { r, h: cao } = TT.danh_dau;
  const dx = (0.8 - 0.5) * cao * r, dy = -cao * 0.9 + cao / 2;
  const a = (xoay * Math.PI) / 180;
  return { x: x + dx * Math.cos(a) - dy * Math.sin(a), y: y - cao / 2 + dx * Math.sin(a) + dy * Math.cos(a) };
};
const TRAN = tranLuc(600, 990, XOAY_CHAM);

const CAU_MON = { x: 905, tren: 860, duoi: DAT };
const viTriBong = (t: number) => {
  if (t < T_TAT) return null;
  if (t < T_CHAM) {
    const k = tron(t, T_TAT, T_CHAM, Easing.linear);
    const a = { x: -60, y: 760 }, c = { x: 300, y: -60 };
    return { x: (1 - k) ** 2 * a.x + 2 * (1 - k) * k * c.x + k * k * (TRAN.x - 210), y: (1 - k) ** 2 * a.y + 2 * (1 - k) * k * c.y + k * k * (TRAN.y - 20), quay: t * 400 };
  }
  if (t < T_CHAM + 0.3) {
    const k = tron(t, T_CHAM, T_CHAM + 0.3, Easing.linear);
    const a = { x: TRAN.x - 210, y: TRAN.y - 20 }, c = { x: TRAN.x + 60, y: TRAN.y - 260 }, b = { x: 1000, y: 980 };
    return { x: (1 - k) ** 2 * a.x + 2 * (1 - k) * k * c.x + k * k * b.x, y: (1 - k) ** 2 * a.y + 2 * (1 - k) * k * c.y + k * k * b.y, quay: t * 900 };
  }
  const k = tron(t, T_CHAM + 0.3, T_CHAM + 0.9, Easing.bounce);
  return { x: mix(1000, 1035, k), y: mix(980, DAT - 25, k), quay: t * 300 };
};

// Quả bóng kiểu hoạt hình: hoa văn ngũ giác/lục giác xoay theo bóng; khối cầu (tối viền, điểm sáng) đứng yên → trông tròn và lăn thật
const R_BONG = 46;
const nguGiac = (cx: number, cy: number, r: number, goc: number) =>
  Array.from({ length: 5 }).map((_, i) => {
    const a = ((goc + 72 * i) * Math.PI) / 180;
    return [cx + r * Math.cos(a), cy + r * Math.sin(a)] as [number, number];
  });
const HOA_VAN = (() => {
  const giua = nguGiac(0, 0, R_BONG * 0.3, -90);
  const ngoai = giua.map((_, i) => {
    const a = ((-90 + 72 * i) * Math.PI) / 180;
    return nguGiac(Math.cos(a) * R_BONG * 1.14, Math.sin(a) * R_BONG * 1.14, R_BONG * 0.36, 90 + 72 * i);
  });
  const duong: [number, number, number, number][] = [];
  giua.forEach((v, i) => {
    const p = ngoai[i][0]; // đỉnh hướng vào trong của ngũ giác ngoài
    duong.push([v[0], v[1], p[0], p[1]]);
    const q = ngoai[i][1], s = ngoai[(i + 1) % 5][4]; // nối 2 ngũ giác ngoài kề nhau → cạnh lục giác
    duong.push([q[0], q[1], s[0], s[1]]);
  });
  return { giua, ngoai, duong };
})();
const diem = (ps: [number, number][]) => ps.map((p) => p.map((v) => v.toFixed(1)).join(",")).join(" ");

export const Bong: React.FC<{ x: number; y: number; quay: number }> = ({ x, y, quay }) => (
  <g transform={`translate(${x} ${y})`}>
    <defs>
      <clipPath id="bong-cat"><circle r={R_BONG} /></clipPath>
      <radialGradient id="bong-nen" cx="0.38" cy="0.32" r="0.75">
        <stop offset="0" stopColor="#ffffff" />
        <stop offset="0.6" stopColor="#eef2f5" />
        <stop offset="1" stopColor="#c3ccd4" />
      </radialGradient>
      <radialGradient id="bong-khoi" cx="0.38" cy="0.32" r="0.8">
        <stop offset="0.55" stopColor="#000" stopOpacity="0" />
        <stop offset="1" stopColor="#0b1a26" stopOpacity="0.26" />
      </radialGradient>
    </defs>
    <circle r={R_BONG} fill="url(#bong-nen)" />
    <g clipPath="url(#bong-cat)">
      <g transform={`rotate(${quay})`}>
        {HOA_VAN.duong.map(([a, b, c, d], i) => (
          <line key={i} x1={a} y1={b} x2={c} y2={d} stroke="#2a2f35" strokeWidth={3.2} strokeLinecap="round" />
        ))}
        <polygon points={diem(HOA_VAN.giua)} fill="#1d2228" stroke="#1d2228" strokeWidth={3} strokeLinejoin="round" />
        {HOA_VAN.ngoai.map((ng, i) => (
          <polygon key={i} points={diem(ng)} fill="#1d2228" stroke="#1d2228" strokeWidth={3} strokeLinejoin="round" />
        ))}
      </g>
      <circle r={R_BONG} fill="url(#bong-khoi)" />
    </g>
    {/* điểm sáng */}
    <ellipse cx={-R_BONG * 0.36} cy={-R_BONG * 0.42} rx={R_BONG * 0.16} ry={R_BONG * 0.09} fill="#fff" opacity={0.75} transform={`rotate(-35 ${-R_BONG * 0.36} ${-R_BONG * 0.42})`} />
    <circle r={R_BONG} fill="none" stroke="#1a1a1a" strokeWidth={6} />
  </g>
);

const Nen: React.FC = () => (
  <>
    <defs>
      <linearGradient id="troi" x1="0" y1="0" x2="0" y2="1">
        <stop offset="0" stopColor="#0b5159" />
        <stop offset="1" stopColor="#1b7a73" />
      </linearGradient>
    </defs>
    <rect width={W} height={H} fill="url(#troi)" />
    {Array.from({ length: 7 }).map((_, r) =>
      Array.from({ length: 24 }).map((_, c) => (
        <circle key={`${r}-${c}`} cx={c * 47 + (r % 2) * 23} cy={720 + r * 46} r={15}
          fill={["#c0392b", "#e74c3c", "#f1c40f", "#ecf0f1", "#2c3e50"][(r * 7 + c * 3) % 5]} opacity={0.5} />
      ))
    )}
    <rect y={1030} width={W} height={30} fill="#0a3d43" />
    {Array.from({ length: 10 }).map((_, i) => <rect key={i} y={1060 + i * 90} width={W} height={90} fill={i % 2 ? "#3fae49" : "#57c25a"} />)}
    <rect y={DAT - 6} width={W} height={10} fill="#fff" opacity={0.9} />
  </>
);

const KhungThanh: React.FC<{ rung: number }> = ({ rung }) => (
  <g>
    {Array.from({ length: 12 }).map((_, i) => (
      <path key={`n${i}`} d={`M ${CAU_MON.x} ${CAU_MON.tren + i * 46} q ${90 + rung * 30} ${rung * 20} 175 ${i * 4}`} stroke="#fff" strokeWidth={3} fill="none" opacity={0.75} />
    ))}
    {Array.from({ length: 5 }).map((_, i) => (
      <path key={`d${i}`} d={`M ${CAU_MON.x + i * 40 + rung * 15} ${CAU_MON.tren} L ${CAU_MON.x + i * 40 + rung * 25} ${CAU_MON.duoi}`} stroke="#fff" strokeWidth={3} opacity={0.75} />
    ))}
    <rect x={CAU_MON.x - 14} y={CAU_MON.tren - 14} width={28} height={CAU_MON.duoi - CAU_MON.tren + 14} fill="#fff" stroke="#1a1a1a" strokeWidth={5} />
    <rect x={CAU_MON.x - 14} y={CAU_MON.tren - 14} width={200} height={28} fill="#fff" stroke="#1a1a1a" strokeWidth={5} />
  </g>
);

const TiaSang: React.FC<{ x: number; y: number; k: number }> = ({ x, y, k }) => {
  if (k <= 0 || k >= 1) return null;
  const pts = Array.from({ length: 16 }).map((_, i) => {
    const r = i % 2 ? 40 : 110, a = (i * Math.PI) / 8;
    return `${Math.cos(a) * r},${Math.sin(a) * r}`;
  });
  return <polygon points={pts.join(" ")} transform={`translate(${x} ${y}) scale(${0.5 + 1.2 * k})`} fill="#FFE600" stroke="#1a1a1a" strokeWidth={6} opacity={1 - k} />;
};

// Bụi khi tiếp đất
const Bui: React.FC<{ x: number; k: number }> = ({ x, k }) => {
  if (k <= 0 || k >= 1) return null;
  return (
    <g opacity={1 - k}>
      {[-1, 1].map((s) => [0, 1, 2].map((i) => (
        <circle key={`${s}${i}`} cx={x + s * (60 + k * (90 + i * 40))} cy={DAT - 10 - i * 18 - k * 20} r={18 + k * 22 - i * 4} fill="#e8f5e9" stroke="#1a1a1a" strokeWidth={4} />
      )))}
    </g>
  );
};

const PHU_DE: [number, number, string][] = [
  [0.0, 0.79, "Phút mười bảy,"],
  [0.79, 2.02, "bóng tạt từ cánh trái,"],
  [2.02, 3.2, "Minh Tâm bật cao đánh"],
  [3.2, 4.78, "đầu vào góc lưới. Một–không!"],
];
const vien = (px: number) =>
  Array.from({ length: 12 }).map((_, i) => {
    const a = (i * Math.PI) / 6;
    return `${(Math.cos(a) * px).toFixed(1)}px ${(Math.sin(a) * px).toFixed(1)}px 0 #111`;
  }).join(",");

export const BanThangDong: React.FC = () => {
  const frame = useCurrentFrame();
  const { fps } = useVideoConfig();
  const t = frame / fps;
  const h = hinhLuc(t);
  const bong = viTriBong(t);

  const zoom = 1 + 0.16 * tron(t, T_BAT, T_CHAM) - 0.16 * tron(t, T_CHAM + 0.25, T_MUNG + 0.3);
  const rung = t > T_CHAM && t < T_CHAM + 0.25 ? Math.sin(t * 90) * 16 * (1 - (t - T_CHAM) / 0.25) : 0;
  const luoi = t > T_CHAM + 0.28 ? Math.sin((t - T_CHAM) * 30) * Math.exp(-(t - T_CHAM - 0.28) * 4) : 0;
  const tySo = spring({ frame: frame - Math.round((T_CHAM + 0.35) * fps), fps, config: { damping: 9, mass: 0.6 } });
  const sub = PHU_DE.find(([a, b]) => t >= a && t < b);

  // Bóng mờ phía sau khi gật đầu (nhòe chuyển động)
  const nhoe = t > T_CHAM - 0.02 && t < T_CHAM + 0.14 ? [0.03, 0.06] : [];
  const vetChay = t < T_NHUN;

  return (
    <AbsoluteFill style={{ backgroundColor: "#0b5159" }}>
      <svg width={W} height={H} viewBox={`0 0 ${W} ${H}`}
        style={{ transform: `translate(${rung}px, ${rung * 0.6}px) scale(${zoom})`, transformOrigin: `${mix(540, TRAN.x, 0.5)}px ${mix(960, TRAN.y + 300, 0.5)}px` }}>
        <Nen />
        <KhungThanh rung={luoi} />
        <ellipse cx={h.x} cy={DAT} rx={170 * (1 - Math.min(0.6, (DAT - h.y) / 700))} ry={24} fill="#000" opacity={0.22} />
        {vetChay && [0, 1, 2].map((i) => (
          <rect key={i} x={h.x - 330 - i * 30} y={DAT - 560 + i * 140} width={150 - i * 30} height={10} rx={5} fill="#fff" opacity={0.55} />
        ))}
        {/* Sau cú chạm, bóng bay vòng SAU đầu (vẽ trước người) để không đè lên mặt */}
        {bong && t > T_CHAM + 0.03 && t < T_CHAM + 0.3 && (
          <>
            {[1, 2, 3].map((i) => (
              <circle key={i} cx={bong.x - i * 38} cy={bong.y - i * 22} r={R_BONG - 6 - i * 9} fill="#fff" opacity={0.4 - i * 0.11} />
            ))}
            <Bong x={bong.x} y={bong.y} quay={bong.quay} />
          </>
        )}
        {nhoe.map((d) => <Sprite key={d} h={{ ...hinhLuc(t - d), mo: 0.3 }} />)}
        <Sprite h={h} />
        {bong && !(t > T_CHAM + 0.03 && t < T_CHAM + 0.3) && <Bong x={bong.x} y={bong.y} quay={bong.quay} />}
        <TiaSang x={TRAN.x - 210} y={TRAN.y - 20} k={tron(t, T_CHAM, T_CHAM + 0.3, Easing.out(Easing.quad))} />
        <Bui x={670} k={tron(t, T_XUONG, T_XUONG + 0.45, Easing.out(Easing.quad))} />
      </svg>

      {t > T_CHAM + 0.3 && (
        <div style={{ position: "absolute", top: 210, width: "100%", textAlign: "center", fontFamily: "Oswald", fontWeight: 700,
          fontSize: 150, color: "#FFE600", textShadow: vien(8), transform: `scale(${tySo})` }}>
          17'&nbsp;&nbsp;1 – 0
        </div>
      )}
      {sub && (
        <div style={{ position: "absolute", top: H * 0.7, width: "100%", padding: "0 6%", boxSizing: "border-box", textAlign: "center",
          fontFamily: "Oswald", fontWeight: 700, fontSize: 58, color: "#fff", textShadow: vien(4) }}>
          {sub[2]}
        </div>
      )}
      <Audio src={staticFile("thu/canh_3.mp3")} playbackRate={1.1} />
    </AbsoluteFill>
  );
};

// Khung xem riêng quả bóng (kiểm tra thiết kế): npx remotion still src/index.ts XemBong out.png
export const XemBong: React.FC = () => (
  <AbsoluteFill style={{ backgroundColor: "#3fae49" }}>
    <svg width={600} height={300} viewBox="0 0 600 300">
      <g transform="translate(150 150) scale(2.4)"><Bong x={0} y={0} quay={0} /></g>
      <g transform="translate(450 150) scale(2.4)"><Bong x={0} y={0} quay={40} /></g>
    </svg>
  </AbsoluteFill>
);
