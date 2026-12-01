// VIDEO DÀI 16:9 — sa bàn nghiêng 3D + lớp phủ 2D (chữ, biếm họa, lịch, bản đồ, bảng số liệu, Cú ở góc) + phụ đề.
// Dữ liệu do pipeline/dung_video_dai.py tạo (public/dai/props.json). Toạ độ sân: x 0..105 (trái→phải), y 0..68 (trên→dưới).
import React from "react";
import { AbsoluteFill, Audio, Easing, Img, Sequence, interpolate, spring, staticFile, useCurrentFrame, useVideoConfig } from "remotion";
import { loadFont } from "@remotion/fonts";
import { BanThang, BanThangProps } from "./BanThang";

loadFont({ family: "Oswald", url: staticFile("dai/Oswald.ttf"), weight: "700" });

const W = 1920, H = 1080;
const DO = "#D7141A", XANH = "#1E50C8", VANG = "#FFE600", DEN = "#141414";

type KF = [number, number, number]; // [t 0..1, x, y]
type Quan = { doi: "vn" | "dt" | "gk"; o: KF[]; ten?: string; to?: boolean; noi?: boolean; hien?: number };
type MuiTen = { tu: [number, number]; den: [number, number]; t0: number; t1: number; mau?: string; cong?: number; bong?: boolean };
type Vung = { x: number; y: number; w: number; h: number; mau: string; t0?: number };
type SaBan = {
  quan: Quan[];
  mui_ten?: MuiTen[];
  vung?: Vung[];
  khe?: { doi: string; t0?: number }; // vẽ khoảng trống giữa các hậu vệ kề nhau (đỏ = rộng, xanh = hẹp)
  may?: { zoom?: number; cx?: number; cy?: number; nghieng?: number; mo?: number };
};
type Phu =
  | { loai: "chu"; chu: string; x?: number; y: number; co: number; mau?: string; t0?: number; t1?: number; nen?: boolean }
  | { loai: "anh"; src: string; x: number; y: number; cao: number; t0?: number; t1?: number }
  | { loai: "cu"; bieu_cam: string; goc?: "phai" | "trai" | "giua" }
  | { loai: "lich"; chu: string; phu?: string; x: number; y: number }
  | { loai: "the"; dong: string[]; x: number; y: number; rong: number; nguon?: string }
  | { loai: "bang_so"; tieu_de: string; dong: [string, string][]; x: number; y: number }
  | { loai: "ban_do"; ghim: { x: number; y: number; chu: string; t0?: number }[]; tuyet?: boolean }
  | { loai: "tieu_de"; chu: string; phu?: string }
  | { loai: "toi"; mo: number }
  | ({ loai: "ban_thang" } & BanThangProps);
type Canh = { id: string; start_s: number; dur_s: number; audio: string; sa_ban?: SaBan; phu: Phu[] };
export type KeHoachDai = { fps: number; duration_s: number; canh: Canh[]; phu_de: { chu: string; start_s: number; end_s: number }[]; nhac?: { src: string; volume: number } };

const vien = (px: number) =>
  Array.from({ length: 12 }).map((_, i) => {
    const a = (i * Math.PI) / 6;
    return `${(Math.cos(a) * px).toFixed(1)}px ${(Math.sin(a) * px).toFixed(1)}px 0 #111`;
  }).join(",");
const mix = (a: number, b: number, k: number) => a + (b - a) * k;
const khoang = (t: number, a = 0, b = 1, e = Easing.inOut(Easing.cubic)) =>
  interpolate(t, [a, b], [0, 1], { extrapolateLeft: "clamp", extrapolateRight: "clamp", easing: e });

const viTri = (o: KF[], t: number): [number, number] => {
  if (t <= o[0][0]) return [o[0][1], o[0][2]];
  for (let i = 1; i < o.length; i++) {
    if (t <= o[i][0]) {
      const k = khoang(t, o[i - 1][0], o[i][0]);
      return [mix(o[i - 1][1], o[i][1], k), mix(o[i - 1][2], o[i][2], k)];
    }
  }
  const z = o[o.length - 1];
  return [z[1], z[2]];
};

// ---------- SA BÀN NGHIÊNG ----------
const S = 14; // px mỗi mét trên mặt sân
const SanCo: React.FC = () => (
  <g>
    {Array.from({ length: 10 }).map((_, i) => (
      <rect key={i} x={i * 10.5 * S} y={0} width={10.5 * S} height={68 * S} fill={i % 2 ? "#3a9e45" : "#45ad4f"} />
    ))}
    <g fill="none" stroke="#fff" strokeWidth={4} opacity={0.9}>
      <rect x={0} y={0} width={105 * S} height={68 * S} />
      <line x1={52.5 * S} y1={0} x2={52.5 * S} y2={68 * S} />
      <circle cx={52.5 * S} cy={34 * S} r={9.15 * S} />
      <rect x={0} y={13.85 * S} width={16.5 * S} height={40.3 * S} />
      <rect x={88.5 * S} y={13.85 * S} width={16.5 * S} height={40.3 * S} />
      <rect x={0} y={24.85 * S} width={5.5 * S} height={18.3 * S} />
      <rect x={99.5 * S} y={24.85 * S} width={5.5 * S} height={18.3 * S} />
    </g>
    <rect x={-2.2 * S} y={30.34 * S} width={2.2 * S} height={7.32 * S} fill="#fff" />
    <rect x={105 * S} y={30.34 * S} width={2.2 * S} height={7.32 * S} fill="#fff" />
    {/* bảng quảng cáo thương hiệu kênh */}
    <text x={52.5 * S} y={-1.6 * S} textAnchor="middle" fontFamily="Oswald" fontWeight={700} fontSize={2.6 * S} fill="#fff" opacity={0.85}>CÚ SA BÀN</text>
  </g>
);

const QuanCo: React.FC<{ q: Quan; t: number }> = ({ q, t }) => {
  const [x, y] = viTri(q.o, t);
  const hien = q.hien === undefined ? 1 : khoang(t, q.hien, q.hien + 0.12, Easing.out(Easing.back(2)));
  if (hien <= 0) return null;
  const r = (q.to ? 2.3 : 1.55) * S;
  const mau = q.doi === "vn" ? DO : q.doi === "gk" ? VANG : XANH;
  return (
    <g transform={`translate(${x * S} ${y * S}) scale(${hien})`}>
      <ellipse cx={0.25 * S} cy={0.35 * S} rx={r} ry={r * 0.8} fill="#000" opacity={0.25} />
      {q.noi && <circle r={r + 0.9 * S} fill="none" stroke={VANG} strokeWidth={6} />}
      <circle r={r} fill={mau} stroke={DEN} strokeWidth={5} />
      <circle r={r * 0.55} fill="none" stroke="#fff" strokeWidth={3} opacity={0.6} />
      {q.ten && (
        <g transform={`translate(0 ${-r - 1.4 * S})`}>
          <rect x={-q.ten.length * 0.62 * S} y={-1.5 * S} width={q.ten.length * 1.24 * S} height={2.6 * S} rx={6} fill={DEN} opacity={0.88} />
          <text textAnchor="middle" y={0.55 * S} fontFamily="Oswald" fontWeight={700} fontSize={1.9 * S} fill="#fff">{q.ten}</text>
        </g>
      )}
    </g>
  );
};

const VeMuiTen: React.FC<{ m: MuiTen; t: number }> = ({ m, t }) => {
  const k = khoang(t, m.t0, m.t1, Easing.out(Easing.quad));
  if (k <= 0) return null;
  const [x1, y1] = [m.tu[0] * S, m.tu[1] * S], [x2, y2] = [m.den[0] * S, m.den[1] * S];
  const c = m.cong ?? 0;
  const cx = (x1 + x2) / 2 - (y2 - y1) * c, cy = (y1 + y2) / 2 + (x2 - x1) * c;
  const d = `M ${x1} ${y1} Q ${cx} ${cy} ${x2} ${y2}`;
  const len = Math.hypot(x2 - x1, y2 - y1) * 1.2;
  const mau = m.mau ?? "#fff";
  const px = (1 - k) ** 2 * x1 + 2 * (1 - k) * k * cx + k * k * x2, py = (1 - k) ** 2 * y1 + 2 * (1 - k) * k * cy + k * k * y2;
  const goc = Math.atan2(y2 - cy, x2 - cx) * 180 / Math.PI;
  return (
    <g>
      <path d={d} fill="none" stroke={DEN} strokeWidth={13} strokeDasharray={len} strokeDashoffset={len * (1 - k)} strokeLinecap="round" opacity={0.5} />
      <path d={d} fill="none" stroke={mau} strokeWidth={7} strokeDasharray={len} strokeDashoffset={len * (1 - k)} strokeLinecap="round" />
      {k > 0.97 && <polygon points="0,-14 26,0 0,14" fill={mau} stroke={DEN} strokeWidth={3} transform={`translate(${x2} ${y2}) rotate(${goc})`} />}
      {m.bong && <circle cx={px} cy={py} r={0.9 * S} fill="#fff" stroke={DEN} strokeWidth={4} />}
    </g>
  );
};

const Khe: React.FC<{ sb: SaBan; t: number }> = ({ sb, t }) => {
  if (!sb.khe || t < (sb.khe.t0 ?? 0)) return null;
  // hậu vệ = quân của đội đó đứng thấp nhất (x < 25), không tính thủ môn
  const hv = sb.quan.filter((q) => q.doi === sb.khe!.doi).map((q) => viTri(q.o, t)).filter(([x]) => x < 25).sort((a, b) => a[1] - b[1]);
  return (
    <g>
      {hv.slice(1).map(([x, y], i) => {
        const [x0, y0] = hv[i];
        const rong = Math.hypot(x - x0, y - y0);
        return <line key={i} x1={x0 * S} y1={(y0 + 1.6) * S} x2={x * S} y2={(y - 1.6) * S} stroke={rong > 12.5 ? "#FF4D4D" : "#4DFF88"} strokeWidth={9} strokeLinecap="round" strokeDasharray="14 10" />;
      })}
    </g>
  );
};

const SaBanNghieng: React.FC<{ sb: SaBan; t: number; vao: number }> = ({ sb, t, vao }) => {
  const may = sb.may ?? {};
  const zoom = may.zoom ?? 1, cx = may.cx ?? 52.5, cy = may.cy ?? 34;
  return (
    <AbsoluteFill style={{ perspective: 1700, opacity: may.mo ?? 1 }}>
      <div style={{
        position: "absolute", left: W / 2 - 52.5 * S, top: H / 2 - 34 * S + 40, width: 105 * S, height: 68 * S,
        transformOrigin: `${cx * S}px ${cy * S}px`,
        transform: `translate(${(52.5 - cx) * S * (zoom - 1) * 0.5}px, 0) rotateX(${may.nghieng ?? 40}deg) scale(${zoom * (0.94 + 0.06 * vao)})`,
      }}>
        <svg width={105 * S} height={68 * S} viewBox={`${-4 * S} ${-5 * S} ${113 * S} ${77 * S}`} style={{ overflow: "visible", width: 105 * S, height: 68 * S }}>
          <SanCo />
          {(sb.vung ?? []).map((v, i) => t >= (v.t0 ?? 0) && (
            <rect key={i} x={v.x * S} y={v.y * S} width={v.w * S} height={v.h * S} fill={v.mau} opacity={0.35 * khoang(t, v.t0 ?? 0, (v.t0 ?? 0) + 0.15)} />
          ))}
          <Khe sb={sb} t={t} />
          {(sb.mui_ten ?? []).map((m, i) => <VeMuiTen key={i} m={m} t={t} />)}
          {sb.quan.map((q, i) => <QuanCo key={i} q={q} t={t} />)}
        </svg>
      </div>
    </AbsoluteFill>
  );
};

// ---------- LỚP PHỦ 2D ----------
const LopPhu: React.FC<{ p: Phu; t: number; f: number; tong: number }> = ({ p, t, f, tong }) => {
  const { fps } = useVideoConfig();
  const t0 = "t0" in p && p.t0 !== undefined ? p.t0 : 0;
  const t1 = "t1" in p && p.t1 !== undefined ? p.t1 : 1;
  if (t < t0 || t > t1) return null;
  const nay = spring({ frame: f - Math.round(t0 * tong), fps, config: { damping: 11, mass: 0.6 } });
  switch (p.loai) {
    case "ban_thang":
      return <BanThang {...p} />;
    case "toi":
      return <AbsoluteFill style={{ backgroundColor: "#000", opacity: p.mo }} />;
    case "chu":
      return (
        <div style={{ position: "absolute", left: (p.x ?? 0.5) * W - 900, width: 1800, top: p.y * H, transform: `translateY(-50%) scale(${nay})`,
          textAlign: "center", fontFamily: "Oswald", fontWeight: 700, fontSize: p.co, color: p.mau ?? VANG, textShadow: vien(p.co / 16), whiteSpace: "pre-line", lineHeight: 1.1 }}>
          {p.nen ? <span style={{ background: "rgba(20,20,20,0.85)", padding: "6px 28px", borderRadius: 10, textShadow: "none" }}>{p.chu}</span> : p.chu}
        </div>
      );
    case "anh":
      return <Img src={staticFile(p.src)} style={{ position: "absolute", height: p.cao * H, left: p.x * W, top: p.y * H, transform: `translate(-50%, -100%) scale(${nay})`, transformOrigin: "50% 100%" }} />;
    case "cu": {
      const goc = p.goc ?? "phai";
      const x = goc === "phai" ? W - 230 : goc === "trai" ? 230 : W / 2;
      const cao = goc === "giua" ? 0.6 : 0.42;
      const tho = Math.sin((f / fps) * 2 * Math.PI / 1.8) * 6;
      return <Img src={staticFile(`dai/persona/${p.bieu_cam}.png`)} style={{ position: "absolute", height: cao * H, left: x, top: H - 10 + tho, transform: `translate(-50%, -100%) scale(${nay})`, transformOrigin: "50% 100%" }} />;
    }
    case "lich":
      return (
        <div style={{ position: "absolute", left: p.x * W, top: p.y * H, transform: `translate(-50%,-50%) rotate(-4deg) scale(${nay})`, width: 600, background: "#fffdf5",
          border: `8px solid ${DEN}`, borderRadius: 18, boxShadow: "12px 14px 0 rgba(0,0,0,0.35)", fontFamily: "Oswald", fontWeight: 700, textAlign: "center", overflow: "hidden" }}>
          <div style={{ background: DO, color: "#fff", fontSize: 44, padding: "8px 0", borderBottom: `6px solid ${DEN}` }}>{p.phu ?? "LỊCH"}</div>
          <div style={{ fontSize: 104, color: DEN, padding: "10px 0 18px" }}>{p.chu}</div>
        </div>
      );
    case "the":
      return (
        <div style={{ position: "absolute", left: p.x * W, top: p.y * H, width: p.rong * W, transform: `translate(-50%,-50%) scale(${nay})`, background: "#f5efe0",
          border: `7px solid ${DEN}`, borderRadius: 14, padding: "28px 36px", boxShadow: "10px 12px 0 rgba(0,0,0,0.35)", fontFamily: "Oswald", fontWeight: 700, color: DEN }}>
          {p.dong.map((d, i) => <div key={i} style={{ fontSize: i === 0 ? 54 : 40, lineHeight: 1.25, color: i === 0 ? DO : DEN }}>{d}</div>)}
          {p.nguon && <div style={{ fontSize: 26, marginTop: 14, color: "#555", fontFamily: "Oswald" }}>Nguồn: {p.nguon}</div>}
        </div>
      );
    case "bang_so":
      return (
        <div style={{ position: "absolute", left: p.x * W, top: p.y * H, transform: `translate(-50%,-50%) scale(${nay})`, background: "rgba(14,22,30,0.92)",
          border: `5px solid ${VANG}`, borderRadius: 16, padding: "26px 44px", fontFamily: "Oswald", fontWeight: 700, minWidth: 640 }}>
          <div style={{ color: VANG, fontSize: 48, marginBottom: 12 }}>{p.tieu_de}</div>
          {p.dong.map(([a, b], i) => (
            <div key={i} style={{ display: "flex", justifyContent: "space-between", gap: 60, fontSize: 52, color: "#fff", opacity: khoang(t, t0 + 0.1 + i * 0.12, t0 + 0.2 + i * 0.12) }}>
              <span>{a}</span><span style={{ color: i === p.dong.length - 1 ? "#4DFF88" : "#fff" }}>{b}</span>
            </div>
          ))}
        </div>
      );
    case "ban_do":
      return (
        <AbsoluteFill>
          <svg width={W} height={H} viewBox={`0 0 ${W} ${H}`}>
            <rect width={W} height={H} fill="#e9dfc7" />
            {/* giấy cũ + lưới mờ + đường nét đứt nối các ghim (minh họa hành trình, không phải bản đồ thật) */}
            {Array.from({ length: 13 }).map((_, i) => <line key={`v${i}`} x1={i * 160} y1={0} x2={i * 160} y2={H} stroke="#d6c9a8" strokeWidth={2} />)}
            {Array.from({ length: 8 }).map((_, i) => <line key={`h${i}`} x1={0} y1={i * 160} x2={W} y2={i * 160} stroke="#d6c9a8" strokeWidth={2} />)}
            {p.ghim.slice(1).map((g, i) => {
              const a0 = p.ghim[i], k = khoang(t, (g.t0 ?? 0.3) - 0.15, g.t0 ?? 0.3);
              const x1 = a0.x * W, y1 = a0.y * H - 40, x2 = g.x * W, y2 = g.y * H - 40;
              const len = Math.hypot(x2 - x1, y2 - y1) * 1.15;
              return <path key={`d${i}`} d={`M ${x1} ${y1} Q ${(x1 + x2) / 2} ${Math.min(y1, y2) - 160} ${x2} ${y2}`} fill="none" stroke={DO} strokeWidth={8}
                strokeDasharray={`22 16`} strokeDashoffset={0} opacity={k} />;
            })}
            <g transform={`translate(${W - 170} 170)`} opacity={0.6}>
              <circle r={90} fill="none" stroke="#8a7650" strokeWidth={5} />
              <polygon points="0,-80 16,0 0,80 -16,0" fill="#8a7650" />
              <text y={-100} textAnchor="middle" fontFamily="Oswald" fontWeight={700} fontSize={40} fill="#8a7650">B</text>
            </g>
            {p.ghim.map((g, i) => {
              const k = khoang(t, g.t0 ?? 0.1, (g.t0 ?? 0.1) + 0.12, Easing.out(Easing.back(2)));
              return k > 0 && (
                <g key={i} transform={`translate(${g.x * W} ${g.y * H}) scale(${k})`}>
                  <path d="M 0 0 C -26 -40 -26 -70 0 -76 C 26 -70 26 -40 0 0 Z" fill={DO} stroke={DEN} strokeWidth={5} />
                  <circle cy={-52} r={10} fill="#fff" />
                  <rect x={30} y={-78} width={g.chu.length * 26 + 40} height={64} rx={10} fill={DEN} />
                  <text x={50} y={-34} fontFamily="Oswald" fontWeight={700} fontSize={42} fill="#fff">{g.chu}</text>
                </g>
              );
            })}
          </svg>
          {p.tuyet && Array.from({ length: 70 }).map((_, i) => {
            const x = (i * 137) % W, sp = 60 + (i * 17) % 80;
            const y = ((f * sp) / 30 + i * 97) % H;
            return <div key={i} style={{ position: "absolute", left: x + Math.sin(f / 20 + i) * 20, top: y, width: 10, height: 10, borderRadius: 5, background: "#fff", opacity: 0.85 }} />;
          })}
        </AbsoluteFill>
      );
    case "tieu_de":
      return (
        <AbsoluteFill style={{ justifyContent: "center", alignItems: "center", background: "rgba(10,20,26,0.72)" }}>
          <div style={{ fontFamily: "Oswald", fontWeight: 700, fontSize: 130, color: VANG, textShadow: vien(8), transform: `scale(${nay})`, textAlign: "center", lineHeight: 1.05, whiteSpace: "pre-line" }}>{p.chu}</div>
          {p.phu && <div style={{ fontFamily: "Oswald", fontWeight: 700, fontSize: 56, color: "#fff", marginTop: 24, opacity: khoang(t, 0.25, 0.4) }}>{p.phu}</div>}
        </AbsoluteFill>
      );
  }
  return null;
};

const CanhView: React.FC<{ c: Canh }> = ({ c }) => {
  const f = useCurrentFrame();
  const { fps } = useVideoConfig();
  const t = Math.min(1, f / (c.dur_s * fps));
  const vao = khoang(f / fps, 0, 0.5, Easing.out(Easing.cubic));
  return (
    <AbsoluteFill>
      {c.sa_ban && <SaBanNghieng sb={c.sa_ban} t={t} vao={vao} />}
      {c.phu.map((p, i) => <LopPhu key={i} p={p} t={t} f={f} tong={c.dur_s * fps} />)}
      <Audio src={staticFile(c.audio)} />
      {/* chuyển cảnh: chớp tối 6 khung đầu */}
      <AbsoluteFill style={{ backgroundColor: "#000", opacity: 1 - khoang(f, 0, 6, Easing.linear) }} />
    </AbsoluteFill>
  );
};

export const VideoDai: React.FC<{ kh: KeHoachDai }> = ({ kh }) => {
  const { fps } = useVideoConfig();
  const fr = (s: number) => Math.round(s * fps);
  return (
    <AbsoluteFill style={{ background: "radial-gradient(ellipse at 50% 30%, #1b6b6a 0%, #0b3540 70%)" }}>
      {kh.canh.map((c) => (
        <Sequence key={c.id} from={fr(c.start_s)} durationInFrames={Math.max(1, fr(c.dur_s))}>
          <CanhView c={c} />
        </Sequence>
      ))}
      {kh.phu_de.map((s, i) => (
        <Sequence key={`s${i}`} from={fr(s.start_s)} durationInFrames={Math.max(1, fr(s.end_s) - fr(s.start_s))}>
          <div style={{ position: "absolute", bottom: 46, width: "100%", textAlign: "center", fontFamily: "Oswald", fontWeight: 700, fontSize: 50, color: "#fff", textShadow: vien(4) }}>{s.chu}</div>
        </Sequence>
      ))}
      {/* nhạc nền LẶP LẠI (bài 3:06 ngắn hơn video), nhỏ dần 2 giây cuối */}
      {kh.nhac && (
        <Audio src={staticFile(kh.nhac.src)} loop
          volume={(f) => kh.nhac!.volume * interpolate(f, [fr(kh.duration_s) - 60, fr(kh.duration_s)], [1, 0], { extrapolateLeft: "clamp", extrapolateRight: "clamp" })} />
      )}
    </AbsoluteFill>
  );
};
