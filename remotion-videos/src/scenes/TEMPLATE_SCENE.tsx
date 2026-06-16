/**
 * 场景组件模板
 * 
 * ⚠️ 重要：每次处理新文章时，必须根据当前文章的内容重新编写此文件。
 * 不要直接使用此模板中的文本内容，它只是结构参考。
 *
 * 命名规则：{文章主题}{场景名}.tsx
 * 如：HuaweiTitleScene.tsx, DeepSeekIntroScene.tsx
 *
 * 模板代码结构（请替换所有文本内容）：
 */
import { AbsoluteFill, useCurrentFrame, interpolate } from "remotion";
// ★ 必须导入安全区配置文件
import { SAFE_FILL_STYLE } from "../safeZone";

// 1. 将组件名改为 {文章主题}{场景名}
// 2. 从配音文案中提取该场景的关键文字
// 3. 使用与文章主题匹配的配色
// 4. 竖屏 9:16 布局（1080×1920）— ★ 使用 SAFE_FILL_STYLE 保证安全边距
// 5. 标题 64-80px，正文 32-44px
// 6. 添加渐入动画

export const TemplateScene: React.FC = () => {
  const frame = useCurrentFrame();
  const opacity = interpolate(frame, [0, 20], [0, 1], { extrapolateRight: "clamp" });

  return (
    <AbsoluteFill
      style={{
        background: "linear-gradient(180deg, #0a1628, #1a0a3e)",
        ...SAFE_FILL_STYLE,  // ★ 使用安全边距：顶部120px、左右80px、底部120px
        opacity,
      }}
    >
      <div
        style={{
          fontSize: 72,
          fontWeight: 900,
          color: "#FFFFFF",
          lineHeight: 1.3,
        }}
      >
        {/* 替换为配音文案中该场景的文字 */}
        示例标题
      </div>
      <div
        style={{
          fontSize: 36,
          color: "rgba(255,255,255,0.8)",
          marginTop: 30,
          lineHeight: 1.8,
        }}
      >
        {/* 替换为配音文案中该场景的正文 */}
        示例正文内容，来自配音文案。
      </div>
    </AbsoluteFill>
  );
};
