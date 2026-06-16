---
name: wechat-article-video
description: >
  读取微信公众号文章URL，自动抓取内容、生成压缩文案、AI配音、
  渲染竖屏9:16短视频。每次处理新文章时，必须重新编写所有场景组件。
  触发词：公众号转视频、文章生成视频、微信文章做视频
version: 2.1.0
metadata:
  openclaw:
    requires:
      bins:
        - node
        - python3
        - ffmpeg
      anyBins:
        - npm
        - pnpm
    emoji: "\U0001F4F9"
    homepage: https://github.com/yourname/wechat-article-video
    envVars:
      - name: EDGE_TTS_VOICE
        required: false
        description: "edge-tts 语音角色，默认 zh-CN-XiaoxiaoNeural"
---

# 公众号文章转视频 Skill

## !!! 关键约束（必须遵守，违反将导致视频画面与配音不匹配）!!!

### 🚫 绝对禁止的行为
- **严禁**复用或沿用旧文章的场景组件文件 —— 每次处理新文章都必须从零重新编写所有场景
- **严禁**保留任何旧文章的场景代码、文本内容、图片URL
- **严禁**跳过场景组件编写步骤，直接渲染
- **严禁**让任何场景显示与当前文章无关的内容

### ✅ 强制要求
- 每次接收到新文章 URL，必须按以下流程完整执行，缺一不可
- 必须根据新文章的标题、段落、图片，重新设计每一个场景的内容和视觉
- 场景的数量、每场主题、关键数据/标语，必须与当前文章的配音文案严格对应
- 每个场景的文本内容必须从当前文章的配音文案中提取，不得使用旧文章的文字

---

## 功能

输入微信公众号文章 URL，自动完成：

1. **抓取文章** — 标题、正文、图片
2. **生成压缩文案** — 适配 90s 短视频格式
3. **AI 配音** — edge-tts 中文语音合成（语速 +30%）
4. **新建场景组件** — 必须为新文章重新编写所有 `.tsx` 场景文件
5. **渲染视频** — Remotion React 视频渲染
6. **合成输出** — 画面 + 配音 → 最终 MP4

## 触发方式

用户发送以下类型的指令时激活：

- "把这篇公众号文章转成视频：<URL>"
- "公众号转视频 <URL>"
- "帮我用这个微信文章做个短视频"

## 执行流程

### Step 1: 抓取文章内容

```bash
python3 scripts/fetch_article.py "<公众号文章URL>"
```

- 使用 requests + BeautifulSoup 抓取
- 提取标题、段落、图片 URL
- 保存为 `articles/<文章ID>/article.json`

### Step 2: 撰写压缩配音文案

根据文章内容，AI 自动生成 ~200-400 字的压缩版配音文案：

- 保存到 `scripts/narration_script.txt`
- 短视频目标：60~90 秒
- 保留核心信息、金句、数据，删除过渡词和冗余背景
- 文案写好后再生成配音，不可先写文案再改

### Step 3: 生成 AI 配音

```bash
python3 scripts/build_narration.py
```

- 使用 edge-tts（中文女声 zh-CN-XiaoxiaoNeural）
- 语速 rate=+30%（短视频加速）
- 输出 WAV 格式到 `remotion-videos/public/narration.wav`

### Step 4: 计算时间轴

```bash
python3 scripts/calc_timeline.py
```

- 根据配音时长自动计算每个场景的帧数
- 输出 `timeline.json`（30fps）
- 默认 7 个场景（可增减）

### Step 5: ⚠️ 重新编写场景组件（核心步骤，不可跳过）

**这是最关键的步骤，必须为新文章重新编写所有场景。**

操作细则：

1. **删除旧文件** — 删除 `remotion-videos/src/scenes/` 下所有旧文章的场景文件
2. **编写新文件** — 根据文章内容重新创建场景 `.tsx` 文件，命名规则为 `{文章主题}{场景名}.tsx`
3. **每个场景必须**：
   - 从配音文案中提取该场景对应的关键文字
   - 使用与文章主题匹配的配色方案和视觉风格
   - 包含渐入动画（opacity interpolate）
   - 竖屏 9:16 布局（1080×1920）
   - 标题 64-80px，正文 32-44px
   - **★ 导入 `../safeZone` 并使用 `SAFE_FILL_STYLE` 保证安全边距**
   - **★ 底部固定元素使用 `BOTTOM_STYLE`，不得使用硬编码的 bottom 值**
4. **更新 `VideoComposition.tsx`** — 导入新场景组件，按时间轴编排 `Sequence`
5. **更新 `Root.tsx`** — 设置 `durationInFrames` 为最新总帧数
6. **自我检查** — 逐一核对：
   - 每个场景的文字是否来自当前文章的配音文案？
   - 是否还有旧文章的残留内容？
   - **★ 所有场景是否都使用了 `safeZone` 常量？有无硬编码 padding？**

### Step 6: 渲染视频

```bash
cd remotion-videos
rm -rf .remotion node_modules/.cache output/
npm install
npx remotion render src/index.ts VideoComposition output/video.mp4
```

- Remotion 渲染无声视频
- 输出到 `output/` 目录

### Step 7: 合成配音

```bash
python3 scripts/mix_audio.py remotion-videos/output/video.mp4 remotion-videos/public/narration.wav
```

- ffmpeg 混流：视频流 + 音频流
- 输出 `*_FINAL.mp4`

## 竖屏 9:16 布局规范

### 分辨率与安全区

```
╭──────────────────────────────────╮  ← 原始画面边缘 (1080×1920)
│  ┌────────────────────────────┐  │  ← SAFE_SIDE = 80px
│  │                            │  │
│  │    文字/标题安全区          │  │  ← SAFE_TOP = 120px
│  │    (920 × 1680)            │  │
│  │                            │  │
│  │                            │  │
│  │                            │  │
│  │                            │  │  ← SAFE_BOTTOM = 120px
│  └────────────────────────────┘  │
╰──────────────────────────────────╯
```

| 属性 | 值 | 说明 |
|------|-----|------|
| 分辨率 | 1080×1920 | 竖屏 9:16 |
| 顶部安全区 | 120px | 刘海、状态栏、挖孔摄像头 |
| 底部安全区 | 120px | 导航栏、指示条、字幕安全区 |
| 左右安全区 | 80px | 屏幕圆角、边缘裁剪 |
| 安全区内可用尺寸 | 920×1680 | 文字内容严格限定在此区域内 |
| 标题字号 | 64-80px（可适当放大到100px） | |
| 正文字号 | 32-44px | |
| 字间距 | 1.2em | |
| 动画 | opacity interpolate, 渐变入场 | |

### 安全区使用规则（所有场景必须遵守）

1. **所有场景必须从 `../safeZone` 导入安全区常量**
2. 使用 `...SAFE_FILL_STYLE` 作为 `AbsoluteFill` 的基础样式
3. 底部固定元素使用 `...BOTTOM_STYLE` 替代手写 `position:absolute;bottom:XXpx`
4. **绝对禁止**使用小于安全区值的 padding（如 `padding: 20px`）
5. 居中场景使用 `CENTER_STYLE` 确保上下留足安全空间
6. 任何锚定在底部的文字（署名、小字备注）必须使用 `SAFE_BOTTOM`（120px）
7. 文字内容不得超出安全区边界

## 文案压缩技巧

短视频 90 秒限制下的文案压缩方法：

1. **删除过渡词** — "此外"、"另外"、"需要指出的是"等
2. **合并同类信息** — 多个数据点用逗号连接
3. **保留金句** — 文章核心观点必须保留
4. **数字替代描述** — "大幅增长" → "增长300%"
5. **省略背景** — 读者已知信息直接跳过

## 注意事项

- 公众号文章需公开可访问（非付费墙）
- Remotion 需要 Node.js 18+ 和至少 4GB 内存
- 渲染前务必清除缓存：`rm -rf .remotion node_modules/.cache output/`
- 配音文件路径需与 Remotion `public/` 目录对应
- **每次处理新文章，必须重新编写所有场景文件，不得沿用旧代码**
- 输出格式：H.264 MP4，30fps

## 依赖

- Node.js 18+, npm/pnpm
- Python 3.9+, edge-tts, pydub, requests, beautifulsoup4
- FFmpeg (sudo apt install ffmpeg)
- Remotion 4.x (npm install 自动安装)
