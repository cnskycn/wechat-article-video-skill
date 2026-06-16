/**
 * 渲染脚本模板
 * 
 * ⚠️ 每次处理新文章时，更新 durationInFrames 为当前总帧数
 */

const { bundle } = require("@remotion/bundler");
const { renderMedia, selectComposition } = require("@remotion/renderer");
const path = require("path");
const fs = require("fs");

async function main() {
  const entry = path.resolve(__dirname, "./src/index.ts");
  const bundled = await bundle({ entryPoint: entry });

  const composition = await selectComposition({
    serveUrl: bundled,
    id: "VideoComposition",
    inputProps: {},
  });

  // ⚠️ 将这里的 durationInFrames 改为当前 timeline.json 中的总帧数
  composition.durationInFrames = 1661; // 请修改此值

  const outputLocation = path.resolve(__dirname, "output/video.mp4");

  console.log(`🎬 开始渲染: ${composition.durationInFrames} frames (${composition.durationInFrames / 30}s)`);

  await renderMedia({
    composition,
    serveUrl: bundled,
    codec: "h264",
    outputLocation,
    inputProps: {},
  });

  console.log(`✅ 渲染完成: ${outputLocation}`);
}

main().catch(console.error);
