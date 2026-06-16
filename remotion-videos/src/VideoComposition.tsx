import { Sequence } from "remotion";

// ⚠️ 重要：每次处理新文章时，必须更新此文件！
// 1. 删除旧场景的 import 和 Sequence
// 2. 导入新文章的场景组件
// 3. 按时间轴编排 Sequence（from + durationInFrames 与 timeline.json 一致）
// 4. 确保总帧数与 Root.tsx 中的 durationInFrames 一致

// 示例（请替换为当前文章的场景）：
// import { HuaweiTitleScene } from "./scenes/HuaweiTitleScene";
// import { HuaweiIntroScene } from "./scenes/HuaweiIntroScene";

export const VideoComposition: React.FC = () => {
  return (
    <>
      {/*
        示例（请替换为当前文章的时间轴）：
        <Sequence from={0} durationInFrames={132}><HuaweiTitleScene /></Sequence>
        <Sequence from={132} durationInFrames={283}><HuaweiIntroScene /></Sequence>
      */}
    </>
  );
};
