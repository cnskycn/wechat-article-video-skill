#!/usr/bin/env python3
"""
用 edge-tts 生成视频配音
用法: python3 build_narration.py
依赖: pip install edge-tts pydub
"""

import asyncio
import sys
import os
from pathlib import Path

AUDIO_DIR = Path(__file__).parent.parent / "remotion-videos" / "public"
AUDIO_DIR.mkdir(parents=True, exist_ok=True)
OUTPUT_WAV = AUDIO_DIR / "narration.wav"

# 读取配音文案（需手动创建）
SCRIPT_FILE = Path(__file__).parent / "narration_script.txt"

# edge-tts 语音（中文女声）
VOICE = "zh-CN-XiaoxiaoNeural"
# 短视频语速加快
RATE = "+30%"


async def text_to_speech(text: str, output_path: str):
    """用 edge-tts 将文字转为语音"""
    import edge_tts
    communicate = edge_tts.Communicate(text, VOICE, rate=RATE)
    await communicate.save(output_path)
    print(f"✅ 配音已生成: {output_path}")


async def main():
    if not SCRIPT_FILE.exists():
        print(f"❌ 找不到 {SCRIPT_FILE}")
        print("请先创建 scripts/narration_script.txt，写入配音文案")
        sys.exit(1)

    script = SCRIPT_FILE.read_text(encoding="utf-8").strip()
    if not script:
        print("❌ narration_script.txt 为空")
        sys.exit(1)

    print(f"📝 文案长度: {len(script)} 字")
    print(f"🎤 语音: {VOICE}, 语速: {RATE}")

    # 先输出为 mp3，再转为 wav
    tmp_mp3 = str(AUDIO_DIR / "narration.mp3")
    await text_to_speech(script, tmp_mp3)

    # 转为 wav（Remotion 需要）
    from pydub import AudioSegment
    audio = AudioSegment.from_mp3(tmp_mp3)
    audio.export(str(OUTPUT_WAV), format="wav")
    print(f"✅ WAV 已生成: {OUTPUT_WAV}")

    # 清理临时文件
    os.remove(tmp_mp3)


if __name__ == "__main__":
    asyncio.run(main())
