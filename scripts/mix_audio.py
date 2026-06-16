#!/usr/bin/env python3
"""
将配音合成到无声视频中
用法: python3 mix_audio.py <输入视频> <配音WAV>
输出: 同目录下的 *_FINAL.mp4
依赖: pip install pydub; sudo apt install ffmpeg
"""

import sys
from pathlib import Path
from pydub import AudioSegment
import subprocess


def mix_audio(video_path: str, audio_path: str) -> str:
    video_path = Path(video_path).resolve()
    audio_path = Path(audio_path).resolve()
    output_path = video_path.parent / f"{video_path.stem}_FINAL.mp4"

    print(f"🎬 视频: {video_path}")
    print(f"🎵 配音: {audio_path}")
    print(f"💾 输出: {output_path}")

    # 用 ffmpeg 混流（视频流 + 音频流）
    cmd = [
        "ffmpeg", "-y",
        "-i", str(video_path),
        "-i", str(audio_path),
        "-map", "0:v",        # 取第一个输入的视频流
        "-map", "1:a",        # 取第二个输入的音频流
        "-c:v", "copy",      # 复制视频流（不重编码）
        "-c:a", "aac",       # 音频编码为 AAC
        "-shortest",          # 以最短的流为准
        str(output_path)
    ]

    result = subprocess.run(cmd, capture_output=True, text=True)
    if result.returncode != 0:
        print("❌ ffmpeg 失败:")
        print(result.stderr[-500:])
        sys.exit(1)

    print(f"✅ 合成完成: {output_path}")
    return str(output_path)


def main():
    if len(sys.argv) < 3:
        print("用法: python3 mix_audio.py <视频.mp4> <配音.wav>")
        sys.exit(1)

    video = sys.argv[1]
    audio = sys.argv[2]

    if not Path(video).exists():
        print(f"❌ 视频文件不存在: {video}")
        sys.exit(1)
    if not Path(audio).exists():
        print(f"❌ 配音文件不存在: {audio}")
        sys.exit(1)

    mix_audio(video, audio)


if __name__ == "__main__":
    main()
