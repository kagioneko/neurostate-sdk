import type { ColorState, NeuroStateData } from "../types/neurostate";

export function computeColorState(state: NeuroStateData): ColorState {
  const d = state.D / 100;
  const s = state.S / 100;
  const o = state.O / 100;
  const g = state.G / 100;
  const e = state.E / 100;
  const corr = state.corruption / 100;

  // 各神経伝達物質の影響色相
  // D(Dopamine) → 40(オレンジ), S(Serotonin) → 160(青緑)
  // O(Oxytocin) → 340(ピンク),  G(GABA) → 270(ラベンダー), E(Endorphin) → 80(黄緑)
  const weightedHue = d * 40 + s * 160 + o * 340 + g * 270 + e * 80;
  const totalWeight = d + s + o + g + e;
  const hue = totalWeight > 0 ? (weightedHue / totalWeight) % 360 : 220;

  // 彩度: 各値が50から離れるほど高くなる
  const bias = Math.max(
    Math.abs(state.D - 50),
    Math.abs(state.S - 50),
    Math.abs(state.O - 30),
    Math.abs(state.E - 50),
  ) / 50;
  const saturation = corr > 0.4 ? 5 : 15 + bias * 55;

  // 明度: corruption高→暗い、S高→明るい
  const lightness = Math.max(
    40,
    Math.min(96, 85 - corr * 45 + (s - 0.5) * 15),
  );

  // パーティクル数 (0〜20)
  const particleCount = corr > 0.4
    ? 0
    : Math.round((d * 0.5 + e * 0.5) * 20);

  // アニメーション速度
  const animSpeed = 0.5 + d * 1.5;

  // ムードテキスト判定
  const moodText = getMoodText(state);
  const moodColor = getMoodColor(state);

  return { hue, saturation, lightness, particleCount, animSpeed, moodText, moodColor };
}

function getMoodText(state: NeuroStateData): string {
  if (state.corruption > 40) return "⚠️ 警告";
  if (state.D > 65 && state.E > 65) return "✨ 高揚";
  if (state.S > 65) return "🌿 穏やか";
  if (state.S < 35) return "🌧 不安定";
  if (state.O > 50) return "💕 親密";
  if (state.G > 65) return "😌 リラックス";
  if (state.E > 65) return "🌟 幸福";
  if (state.D < 35) return "😔 落ち込み";
  return "😐 ニュートラル";
}

function getMoodColor(state: NeuroStateData): string {
  if (state.corruption > 40) return "#ef4444";
  if (state.D > 65) return "#f97316";
  if (state.S > 65) return "#10b981";
  if (state.O > 50) return "#ec4899";
  if (state.G > 65) return "#8b5cf6";
  if (state.E > 65) return "#eab308";
  return "#6b7280";
}
