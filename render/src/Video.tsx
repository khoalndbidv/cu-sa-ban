import React from "react";
import {
  AbsoluteFill,
  Audio,
  Img,
  Sequence,
  interpolate,
  spring,
  staticFile,
  useCurrentFrame,
  useVideoConfig,
} from "remotion";
import { loadFont } from "@remotion/fonts";
import { Layer, Plan, Text } from "./plan";
import { SaBan } from "./SaBan";
import { BanThang } from "./BanThang";

// Oswald — Google Fonts, giấy phép SIL OFL (render.py chép file font vào public/job/)
const FONT = "Oswald";
loadFont({ family: FONT, url: staticFile("job/Oswald.ttf"), weight: "700" });

// Viền đen quanh chữ (giống kiểu chữ trắng/vàng viền đen trong CapCut)
const vienChu = (px: number) => {
  const s: string[] = [];
  for (let a = 0; a < 360; a += 30) {
    const r = (a * Math.PI) / 180;
    s.push(`${(Math.cos(r) * px).toFixed(1)}px ${(Math.sin(r) * px).toFixed(1)}px 0 #111`);
  }
  return s.join(",");
};

const LopAnh: React.FC<{ l: Layer }> = ({ l }) => {
  const frame = useCurrentFrame();
  const { fps, width, height } = useVideoConfig();
  const t = frame / fps;

  if (l.board) return <SaBan board={l.board} dur_s={l.end_s - l.start_s} vao={l.vao} />;
  if (l.ban_thang) return <BanThang {...l.ban_thang} doc />;

  // Xuất hiện: zoom_in bật từ 0; mặc định nảy nhẹ từ 0.85
  const vao =
    l.anim === "zoom_in"
      ? spring({ frame, fps, config: { damping: 12, mass: 0.6 } })
      : 0.85 + 0.15 * spring({ frame, fps, config: { damping: 14, mass: 0.5 } });

  // Chuyển động liên tục
  let dy = 0, xoay = 0, gian = 1;
  if (l.dong === "nhay") {
    dy = -Math.abs(Math.sin((Math.PI * t) / 0.55)) * 0.018 * height; // nhảy lên xuống
    xoay = Math.sin((2 * Math.PI * t) / 1.1) * 2.5;
  } else if (l.dong === "tho") {
    dy = Math.sin((2 * Math.PI * t) / 1.8) * 0.005 * height; // nhún nhẹ như thở
    gian = 1 + Math.sin((2 * Math.PI * t) / 1.8) * 0.012;
  }

  return (
    <Img
      src={staticFile(l.src!)}
      style={{
        position: "absolute",
        width: l.w * width,
        left: l.x * width - (l.w * width) / 2,
        top: l.y * height,
        transformOrigin: "50% 100%",
        transform: `translateY(-50%) translateY(${dy}px) rotate(${xoay}deg) scale(${vao * gian}, ${vao / gian})`,
        opacity: Math.min(1, vao * 1.5),
      }}
    />
  );
};

const LopChu: React.FC<{ t: Text }> = ({ t }) => {
  const frame = useCurrentFrame();
  const { fps, width, height } = useVideoConfig();
  const k = t.pop ? spring({ frame, fps, config: { damping: 10, mass: 0.5 } }) : 1;
  return (
    <div
      style={{
        position: "absolute",
        left: width * 0.06,
        width: width * 0.88,
        top: t.y * height,
        transform: `translateY(-50%) scale(${k})`,
        opacity: Math.min(1, k * 1.5),
        textAlign: "center",
        fontFamily: FONT,
        fontWeight: 700,
        fontSize: t.size,
        lineHeight: 1.15,
        color: t.color,
        textShadow: vienChu(Math.max(3, t.size / 18)),
        whiteSpace: "pre-line",
      }}
    >
      {t.text}
    </div>
  );
};

export const Video: React.FC<{ plan: Plan }> = ({ plan }) => {
  const { fps } = useVideoConfig();
  const f = (s: number) => Math.round(s * fps);
  const tong = f(plan.duration_s);

  return (
    <AbsoluteFill style={{ backgroundColor: "#0b5159" }}>
      {plan.background && <Img src={staticFile(plan.background)} style={{ width: "100%", height: "100%" }} />}

      {plan.layers.map((l, i) => (
        <Sequence key={`l${i}`} from={f(l.start_s)} durationInFrames={Math.max(1, f(l.end_s) - f(l.start_s))}>
          <LopAnh l={l} />
        </Sequence>
      ))}

      {plan.texts.map((t, i) => (
        <Sequence key={`t${i}`} from={f(t.start_s)} durationInFrames={Math.max(1, f(t.end_s) - f(t.start_s))}>
          <LopChu t={t} />
        </Sequence>
      ))}

      {plan.subtitles.map((s, i) => (
        <Sequence key={`s${i}`} from={f(s.start_s)} durationInFrames={Math.max(1, f(s.end_s) - f(s.start_s))}>
          <LopChu t={{ ...s, x: 0.5, y: plan.subtitle_y, size: 58, color: "#ffffff" }} />
        </Sequence>
      ))}

      {plan.voice.map((v, i) => (
        <Sequence key={`v${i}`} from={f(v.start_s)}>
          <Audio src={staticFile(v.src)} playbackRate={v.rate} />
        </Sequence>
      ))}

      {plan.music && (
        <Audio
          src={staticFile(plan.music.src)}
          volume={(fr) =>
            plan.music!.volume *
            interpolate(fr, [tong - f(plan.music!.fade_out_s), tong], [1, 0], {
              extrapolateLeft: "clamp",
              extrapolateRight: "clamp",
            })
          }
        />
      )}
    </AbsoluteFill>
  );
};
