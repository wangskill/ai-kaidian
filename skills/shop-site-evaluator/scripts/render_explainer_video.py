#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
可选增强脚本：检测本机 FFmpeg + Pillow 环境，将街区航拍还原图与章节字幕/配音合成为 1920x1080 MP4 讲解视频。
若本机未安装 ffmpeg 或 Pillow，优雅退出并提示保留核心三件套（报告 + HTML沙盘 + 四表Excel）。
"""
import argparse
import json
import math
import os
import shutil
import subprocess
import sys


def main():
    parser = argparse.ArgumentParser(description="合成 1920x1080 街区实景选址讲解短视频")
    parser.add_argument("--timeline", required=True, help="章节时间轴与字幕 JSON")
    parser.add_argument("--aerial", required=True, help="16:9 街区航拍实景图路径")
    parser.add_argument("--audio", required=True, help="混音后主音轨路径 (.m4a/.wav/.mp3)")
    parser.add_argument("--output", required=True, help="输出 .mp4 路径")
    args = parser.parse_args()

    if not shutil.which("ffmpeg"):
        print("[SKIP] 未检测到本机 ffmpeg，已跳过可选 MP4 视频合成（核心报告/HTML沙盘/Excel不受影响）。")
        sys.exit(0)
    try:
        from PIL import Image, ImageDraw, ImageFont
    except ImportError:
        print("[SKIP] 未检测到 Python Pillow 库，已跳过可选 MP4 视频合成。")
        sys.exit(0)

    with open(args.timeline, "r", encoding="utf-8") as f:
        meta = json.load(f)

    W, H, FPS = 1920, 1080, 24
    total_dur = float(meta["total_duration"])
    segments = meta["segments"]
    total_frames = int(math.ceil(total_dur * FPS))

    aerial = Image.open(args.aerial).convert("RGB").resize((2400, 1350), Image.Resampling.LANCZOS)
    font_candidates = [
        "/System/Library/Fonts/Hiragino Sans GB.ttc",
        "/System/Library/Fonts/STHeiti Medium.ttc",
    ]
    font_path = next((p for p in font_candidates if os.path.exists(p)), None)
    f_title = ImageFont.truetype(font_path, 26) if font_path else ImageFont.load_default()
    f_sub = ImageFont.truetype(font_path, 27) if font_path else ImageFont.load_default()

    cmd = [
        "ffmpeg", "-y", "-f", "rawvideo", "-vcodec", "rawvideo",
        "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-",
        "-i", args.audio, "-c:v", "libx264", "-preset", "veryfast", "-crf", "18",
        "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "192k", "-shortest", args.output
    ]
    proc = subprocess.Popen(cmd, stdin=subprocess.PIPE)
    for fn in range(total_frames):
        t = fn / FPS
        seg = next((s for s in segments if s["start"] <= t < s["end"]), segments[-1])
        p = (t - seg["start"]) / max(0.1, seg["duration"])
        x0 = int(220 * p)
        y0 = int(120 * p)
        frame = aerial.crop((x0, y0, x0 + W, y0 + H)).convert("RGBA")
        ov = Image.new("RGBA", (W, H), (0, 0, 0, 0))
        d = ImageDraw.Draw(ov)
        d.rectangle((0, 0, W, 70), fill=(7, 11, 20, 220))
        d.text((36, 20), seg["title"], font=f_title, fill=(248, 250, 252, 255))
        subs = seg.get("subtitles", [])
        if subs:
            line = subs[min(len(subs) - 1, int(p * len(subs)))]
            d.rounded_rectangle((180, 975, W - 180, 1046), radius=16, fill=(7, 11, 20, 228))
            d.text((220, 994), line, font=f_sub, fill=(254, 249, 195, 255))
        out = Image.alpha_composite(frame, ov).convert("RGB")
        proc.stdin.write(out.tobytes())
    proc.stdin.close()
    proc.wait()
    print("VIDEO_DONE:", args.output)


if __name__ == "__main__":
    main()
