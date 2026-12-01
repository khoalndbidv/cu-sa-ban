// "Kế hoạch dựng" do pipeline/render.py tạo ra. Thời gian tính bằng giây, vị trí x/y là tâm (0–1 theo khung hình).
import { Board } from "./SaBan";
import { BanThangProps } from "./BanThang";

export type Layer = {
  src?: string; // ảnh trong public/, ví dụ "job/avatar/cunha_10_an_mung.png" (không có nếu là sa bàn động)
  board?: Board; // sa bàn chuyển động (vẽ bằng SVG từ sa_ban.json)
  ban_thang?: BanThangProps; // bàn thắng chuyển động (tư thế vẽ sẵn)
  vao?: boolean; // sa bàn: true = khung đầu của cảnh (có hiệu ứng xuất hiện)
  start_s: number;
  end_s: number;
  x: number;
  y: number;
  w: number; // bề rộng theo tỉ lệ khung hình (1 = toàn khung)
  anim?: "zoom_in" | "none";
  dong?: "nhay" | "tho" | "dung"; // chuyển động liên tục: nhảy (ăn mừng), thở (nhún nhẹ), đứng yên
};

export type Text = {
  text: string; // "\n" để xuống dòng
  start_s: number;
  end_s: number;
  x: number;
  y: number;
  size: number; // px trên khung 1080x1920
  color: string;
  pop?: boolean; // bật lên khi xuất hiện
};

export type Sub = { text: string; start_s: number; end_s: number };

export type Plan = {
  fps: number;
  width: number;
  height: number;
  duration_s: number;
  background: string;
  voice: { src: string; start_s: number; rate: number }[];
  music?: { src: string; volume: number; fade_out_s: number };
  layers: Layer[];
  texts: Text[];
  subtitles: Sub[];
  subtitle_y: number;
};
