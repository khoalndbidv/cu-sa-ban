import React from "react";
import { Composition } from "remotion";
import { Video } from "./Video";
import { Plan } from "./plan";
import { BanThangDong, XemBong } from "./BanThangDong";
import { VideoDai, KeHoachDai } from "./VideoDai";

// Khung mặc định khi mở Remotion Studio; khi render, pipeline/render.py truyền plan thật qua --props
const planMau: Plan = {
  fps: 30,
  width: 1080,
  height: 1920,
  duration_s: 3,
  background: "",
  voice: [],
  layers: [],
  texts: [],
  subtitles: [],
  subtitle_y: 0.78,
};

export const Root: React.FC = () => (
  <>
  <Composition
    id="VideoDai"
    component={VideoDai}
    defaultProps={{ kh: { fps: 30, duration_s: 3, canh: [], phu_de: [] } as KeHoachDai }}
    fps={30}
    width={1920}
    height={1080}
    durationInFrames={90}
    calculateMetadata={({ props }) => ({ durationInFrames: Math.ceil(props.kh.duration_s * 30) })}
  />
  <Composition id="XemBong" component={XemBong} fps={30} width={600} height={300} durationInFrames={1} />
  <Composition id="BanThangDong" component={BanThangDong} fps={30} width={1080} height={1920} durationInFrames={165} />
  <Composition
    id="Video"
    component={Video}
    defaultProps={{ plan: planMau }}
    fps={30}
    width={1080}
    height={1920}
    durationInFrames={90}
    calculateMetadata={({ props }) => ({
      fps: props.plan.fps,
      width: props.plan.width,
      height: props.plan.height,
      durationInFrames: Math.ceil(props.plan.duration_s * props.plan.fps),
    })}
  />
  </>
);
