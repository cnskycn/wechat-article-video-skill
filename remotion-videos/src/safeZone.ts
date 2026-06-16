/**
 * 竖屏视频安全区配置 (Safe Zone)
 *
 * 不同手机屏幕尺寸、刘海屏、挖孔屏、圆角等因素可能导致
 * 画面边缘的内容被裁剪。本文件定义统一的安全边距。
 *
 * 参考标准：
 * - 抖音/TikTok 安全区: 左右 60-80px, 上下 100-120px
 * - Instagram Reels 安全区: 上下 14% 标题安全区
 * - iOS/Android 刘海区域: 顶部约 80-120px
 *
 * 分辨率: 1080 × 1920 (9:16 竖屏)
 */

/** 顶部安全区（刘海/状态栏） */
export const SAFE_TOP = 120;

/** 底部安全区（导航栏/指示条） */
export const SAFE_BOTTOM = 120;

/** 左右安全区（圆角/屏幕边缘） */
export const SAFE_SIDE = 80;

/** 各方向的 padding 简写字符串 */
export const SAFE_PADDING = `${SAFE_TOP}px ${SAFE_SIDE}px ${SAFE_BOTTOM}px`;

/** 仅水平方向 padding */
export const SAFE_PADDING_H = `0 ${SAFE_SIDE}px`;

/** 安全区内可用宽度 = 1080 - 左右安全区 */
export const SAFE_WIDTH = 1080 - SAFE_SIDE * 2;

/** 安全区内可用高度 = 1920 - 上下安全区 */
export const SAFE_HEIGHT = 1920 - SAFE_TOP - SAFE_BOTTOM;

/**
 * 在 AbsoluteFill 中居中对齐时使用的安全内边距
 * 用法: <AbsoluteFill style={{ ...SAFE_FILL_STYLE }}>
 */
export const SAFE_FILL_STYLE = {
  padding: SAFE_PADDING,
  justifyContent: "flex-start" as const,
};

/**
 * 底部固定元素样式（如字幕、署名等）
 * 使用 position:absolute + bottom 放置在安全区内
 */
export const BOTTOM_STYLE = {
  position: "absolute" as const,
  bottom: SAFE_BOTTOM,
  left: SAFE_SIDE,
  right: SAFE_SIDE,
  textAlign: "center" as const,
};

/**
 * 居中容器样式（用于标题场景）
 */
export const CENTER_STYLE = {
  justifyContent: "center" as const,
  alignItems: "center" as const,
  padding: SAFE_PADDING,
  textAlign: "center" as const,
};
