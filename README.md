# 微信公众号文章转视频 Skill

> 输入公众号文章 URL，自动生成竖屏 9:16 短视频 🎬

## ✨ 功能

1. 🕷️ **抓取文章** — 自动提取标题、正文、图片
2. ✍️ **压缩文案** — AI 生成适配 90s 短视频的配音文案
3. 🔊 **AI 配音** — edge-tts 中文语音合成（语速 +30%）
4. 🎬 **场景编排** — 为每篇文章重新编写 Remotion 场景组件
5. 🎥 **渲染视频** — Remotion React 渲染竖屏视频
6. 🔗 **合成输出** — 画面 + 配音 → 最终 MP4

## 🚀 快速开始

### 安装依赖

```bash
# Node.js 依赖
cd remotion-videos
npm install

# Python 依赖
pip install edge-tts pydub requests beautifulsoup4
```

### 使用

对 AI 助手说：

```
把这篇公众号文章转成视频：https://mp.weixin.qq.com/s/xxxxx
```

## 📐 视频规范

| 属性 | 值 |
|------|-----|
| 分辨率 | 1080×1920（竖屏 9:16）|
| 帧率 | 30fps |
| 时长 | 60~90 秒 |
| 格式 | H.264 MP4 |
| 配音 | zh-CN-XiaoxiaoNeural（可配置）|

## ⚠️ 重要约束

- **每次处理新文章，必须重新编写所有场景组件**，不得复用旧代码
- 场景文字必须从当前文章的配音文案中提取
- 所有场景必须使用 `safeZone` 常量，确保内容在安全区内

## 🔧 依赖

- Node.js 18+
- Python 3.9+
- FFmpeg
- Remotion 4.x

## 📄 License

MIT

## 🙏 作者

Claw Team — [cnskycn](https://github.com/cnskycn)
