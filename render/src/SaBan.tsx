// Sa bàn CHUYỂN ĐỘNG: vẽ trực tiếp từ 1 khung trong sa_ban.json (cùng tọa độ và kiểu dáng với pipeline/ve_sa_ban.py).
// Kịch bản chuyển động trong 1 khung:
//   1. Các mũi tên tự vẽ dần lần lượt theo thứ tự khai báo.
//   2. Mũi tên có "bong": true → quả bóng chạy theo đầu mũi tên.
//   3. Mũi tên kiểu "chay" (không có bóng) bắt đầu sát 1 cầu thủ → cầu thủ đó chạy theo.
//   4. Vẽ xong mũi tên → chữ (nhan) bật lên; chữ cỡ ≥ 100 (tỷ số) làm sân rung nhẹ.
import React from "react";
import { interpolate, spring, useCurrentFrame, useVideoConfig } from "remotion";

export type UV = [number, number];
export type CauThu = { doi: string; o: UV; mau?: string; ten?: string };
export type MuiTen = { tu: UV; den: UV; kieu?: string; cong?: number; mau?: string; bong?: boolean };
export type Khung = {
  ten: string;
  cau_thu?: CauThu[];
  bong?: UV;
  mui_ten?: MuiTen[];
  vung?: { tu: UV; den: UV; mau?: string }[];
  nhan?: { o: UV; chu: string; co?: number; mau?: string }[];
};
export type Board = { khung: Khung; doi: Record<string, { mau: string; vien?: string }> };

const SAN = [62, 105, 1016, 1819]; // khung vạch biên trên nền sân 1080x1920
const DEN = "#141414";
const FONT = "Oswald";

const px = (uv: UV): [number, number] => [SAN[0] + uv[0] * (SAN[2] - SAN[0]), SAN[1] + uv[1] * (SAN[3] - SAN[1])];

// Đường cong bậc 2 giống ve_sa_ban.py, lấy mẫu 60 điểm + độ dài tích lũy
const duongCong = (a: [number, number], b: [number, number], cong: number) => {
  const mx = (a[0] + b[0]) / 2, my = (a[1] + b[1]) / 2;
  const dx = b[0] - a[0], dy = b[1] - a[1];
  const c = [mx - dy * cong, my + dx * cong];
  const pts: [number, number][] = [];
  for (let i = 0; i <= 60; i++) {
    const t = i / 60;
    pts.push([
      (1 - t) ** 2 * a[0] + 2 * (1 - t) * t * c[0] + t ** 2 * b[0],
      (1 - t) ** 2 * a[1] + 2 * (1 - t) * t * c[1] + t ** 2 * b[1],
    ]);
  }
  const len = [0];
  for (let i = 1; i < pts.length; i++) len.push(len[i - 1] + Math.hypot(pts[i][0] - pts[i - 1][0], pts[i][1] - pts[i - 1][1]));
  return { pts, len };
};

// Cắt đường cong tới tỉ lệ p (0–1) → danh sách điểm + điểm đầu mút + góc
const catDuong = (d: ReturnType<typeof duongCong>, p: number) => {
  const L = d.len[d.len.length - 1] * p;
  const out: [number, number][] = [d.pts[0]];
  for (let i = 1; i < d.pts.length; i++) {
    if (d.len[i] <= L) {
      out.push(d.pts[i]);
    } else {
      const k = (L - d.len[i - 1]) / (d.len[i] - d.len[i - 1] || 1);
      out.push([d.pts[i - 1][0] + (d.pts[i][0] - d.pts[i - 1][0]) * k, d.pts[i - 1][1] + (d.pts[i][1] - d.pts[i - 1][1]) * k]);
      break;
    }
  }
  const q = out[out.length - 1];
  const r = out[Math.max(0, out.length - 4)];
  const goc = Math.atan2(q[1] - r[1], q[0] - r[0]);
  return { out, q, goc };
};

const dauMuiTen = (q: [number, number], goc: number, L: number) =>
  [q, [q[0] - L * Math.cos(goc - 0.45), q[1] - L * Math.sin(goc - 0.45)], [q[0] - L * Math.cos(goc + 0.45), q[1] - L * Math.sin(goc + 0.45)]]
    .map((p) => p.join(","))
    .join(" ");

const gan = (a: UV, b: UV, r = 0.05) => Math.hypot(a[0] - b[0], a[1] - b[1]) < r;

export const SaBan: React.FC<{ board: Board; dur_s: number; vao?: boolean }> = ({ board, dur_s, vao = true }) => {
  const frame = useCurrentFrame();
  const { fps } = useVideoConfig();
  const t = frame / fps;
  const k = board.khung;
  const muiTen = k.mui_ten ?? [];
  const n = muiTen.length;

  // Chia thời gian: chờ 0.15s (khung nối tiếp: 0), các mũi tên chiếm tối đa 65% khung (mỗi mũi tên 0.35–0.9s)
  const cho = vao ? 0.15 : 0;
  const moi = n ? Math.min(0.9, Math.max(0.35, (dur_s * 0.65 - cho) / n)) : 0;
  const tienDo = (i: number) =>
    interpolate(t, [cho + i * moi, cho + (i + 1) * moi], [0, 1], { extrapolateLeft: "clamp", extrapolateRight: "clamp" });
  const xongMuiTen = cho + n * moi;

  const duong = muiTen.map((m) => duongCong(px(m.tu), px(m.den), m.cong ?? 0));

  // Vị trí bóng
  const bongIdx = muiTen.map((m, i) => (m.bong ? i : -1)).filter((i) => i >= 0);
  let bong: [number, number] | null = k.bong ? px(k.bong) : null;
  if (bongIdx.length) {
    bong = px(muiTen[bongIdx[0]].tu);
    for (const i of bongIdx) {
      const p = tienDo(i);
      if (p > 0) bong = catDuong(duong[i], p).q;
    }
  }

  // Cầu thủ chạy theo mũi tên "chay" bắt đầu sát mình
  const viTriCauThu = (ct: CauThu): [number, number] => {
    let pos = px(ct.o);
    muiTen.forEach((m, i) => {
      if (!m.bong && m.kieu === "chay" && gan(m.tu, ct.o)) {
        const p = tienDo(i);
        if (p > 0) pos = catDuong(duong[i], p).q;
      }
    });
    return pos;
  };

  // Chữ bật lên sau khi vẽ xong mũi tên; chữ to → rung sân
  const nhanK = spring({ frame: frame - Math.round(xongMuiTen * fps), fps, config: { damping: 10, mass: 0.5 } });
  const coChuTo = (k.nhan ?? []).some((nh) => (nh.co ?? 56) >= 100);
  const tr = t - xongMuiTen;
  const rung = coChuTo && tr > 0 && tr < 0.35 ? Math.sin(tr * 90) * 10 * (1 - tr / 0.35) : 0;

  // Khung đầu của cảnh: mờ dần vào 0.15s; khung nối tiếp trong cùng cảnh: hiện ngay, không giật
  const hien = vao ? interpolate(t, [0, 0.15], [0, 1], { extrapolateRight: "clamp" }) : 1;

  return (
    <svg viewBox="0 0 1080 1920" style={{ position: "absolute", inset: 0, width: "100%", height: "100%", opacity: hien }}>
      <g transform={`translate(${rung},${rung * 0.4})`}>
        {(k.vung ?? []).map((v, i) => {
          const a = px(v.tu), b = px(v.den);
          const mau = v.mau ?? "#FFD600";
          return (
            <rect key={`v${i}`} x={a[0]} y={a[1]} width={b[0] - a[0]} height={b[1] - a[1]}
              fill={mau} fillOpacity={0.35 * hien} stroke={mau} strokeWidth={6} />
          );
        })}

        {muiTen.map((m, i) => {
          const p = tienDo(i);
          if (p <= 0) return null;
          const { out, q, goc } = catDuong(duong[i], p);
          const net = out.map((pt) => pt.join(",")).join(" ");
          const dut = m.kieu === "chuyen";
          const mau = m.mau ?? (dut ? "#FFD600" : "#FFFFFF");
          const dash = dut ? "26 26" : undefined;
          return (
            <g key={`m${i}`}>
              <polyline points={net} fill="none" stroke={DEN} strokeWidth={15} strokeDasharray={dash} strokeLinejoin="round" />
              <polyline points={net} fill="none" stroke={mau} strokeWidth={9} strokeDasharray={dash} strokeLinejoin="round" />
              <polygon points={dauMuiTen(q, goc, 40)} fill={DEN} />
              <polygon points={dauMuiTen(q, goc, 34)} fill={mau} />
            </g>
          );
        })}

        {(k.cau_thu ?? []).map((ct, i) => {
          const [x, y] = viTriCauThu(ct);
          const doi = board.doi[ct.doi];
          // mỗi chấm nảy vào lệch nhau 2 khung hình
          const s = vao ? spring({ frame: frame - i * 2, fps, config: { damping: 12, mass: 0.4 } }) : 1;
          return (
            <g key={`c${i}`} transform={`translate(${x},${y}) scale(${s})`}>
              <circle r={41} fill={DEN} />
              <circle r={37} fill={doi.vien ?? DEN} />
              <circle r={29} fill={ct.mau ?? doi.mau} />
              {ct.ten && (
                <text y={64} textAnchor="middle" dominantBaseline="central" fontFamily={FONT} fontWeight={700}
                  fontSize={36} fill="#FFFFFF" stroke={DEN} strokeWidth={8} paintOrder="stroke">
                  {ct.ten}
                </text>
              )}
            </g>
          );
        })}

        {bong && (
          <g transform={`translate(${bong[0]},${bong[1]})`}>
            <circle r={19} fill={DEN} />
            <circle r={15} fill="#FFFFFF" />
          </g>
        )}

        {(k.nhan ?? []).map((nh, i) => {
          const [x, y] = px(nh.o);
          return (
            <text key={`n${i}`} x={x} y={y} textAnchor="middle" dominantBaseline="central" fontFamily={FONT}
              fontWeight={700} fontSize={nh.co ?? 56} fill={nh.mau ?? "#FFFFFF"} stroke={DEN} strokeWidth={8}
              paintOrder="stroke" opacity={Math.min(1, nhanK * 1.5)} style={{ whiteSpace: "pre" }}
              transform={`translate(${x},${y}) scale(${nhanK}) translate(${-x},${-y})`}>
              {nh.chu}
            </text>
          );
        })}
      </g>
    </svg>
  );
};
