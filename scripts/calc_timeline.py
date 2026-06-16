#!/usr/bin/env python3
"""
根据配音时长计算 Remotion 时间轴
用法: python3 calc_timeline.py
输出: remotion-videos/timeline.json
"""

import json
import sys
from pathlib import Path

from pydub import AudioSegment

AUDIO_FILE = Path(__file__).parent.parent / "remotion-videos" / "public" / "narration.wav"
OUTPUT_JSON = Path(__file__).parent.parent / "remotion-videos" / "timeline.json"
FPS = 30

# 默认场景分段（按配音顺序）
# 格式: (场景名, 配音起始秒, 配音结束秒)
DEFAULT_SEGMENTS = [
    ("Title",      0,   6),
    ("Intro",      6,  18),
    ("Body1",     18,  35),
    ("Body2",     35,  52),
    ("Body3",     52,  68),
    ("Conclusion", 68,  90),
]


def calc_timeline():
    if not AUDIO_FILE.exists():
        print(f"⚠️  配音文件不存在，使用默认时间轴")
        total_seconds = DEFAULT_SEGMENTS[-1][2]
    else:
        audio = AudioSegment.from_wav(str(AUDIO_FILE))
        total_seconds = len(audio) / 1000.0
        print(f"🎵 配音总时长: {total_seconds:.1f}s")

    # 按等比例分配时间段
    total_frames = int(total_seconds * FPS)
    num_segments = len(DEFAULT_SEGMENTS)
    seg_frames = total_frames // num_segments
    rem_frames = total_frames % num_segments

    timeline = []
    cursor = 0
    for i, (name, _, _) in enumerate(DEFAULT_SEGMENTS):
        extra = 1 if i < rem_frames else 0
        duration = seg_frames + extra
        timeline.append({
            "scene": name,
            "from": cursor,
            "durationInFrames": duration,
        })
        cursor += duration

    # 校正总帧数
    timeline[-1]["durationInFrames"] += total_frames - cursor

    with open(OUTPUT_JSON, "w", encoding="utf-8") as f:
        json.dump({"fps": FPS, "durationInFrames": total_frames, "segments": timeline}, f, indent=2)

    print(f"✅ 时间轴已生成: {OUTPUT_JSON}")
    print(f"   总帧数: {total_frames} ({total_seconds:.1f}s @ {FPS}fps)")
    for seg in timeline:
        print(f"   {seg['scene']:15s}: {seg['from']:5d} ~ {seg['from']+seg['durationInFrames']:5d}  ({seg['durationInFrames']} frames)")


if __name__ == "__main__":
    calc_timeline()
