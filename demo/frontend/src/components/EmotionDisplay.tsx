import type { ColorState } from "../types/neurostate";
import { ParticleEffect } from "./ParticleEffect";

interface Props {
  colorState: ColorState;
}

export function EmotionDisplay({ colorState }: Props) {
  const { hue, saturation, lightness, particleCount, animSpeed, moodText, moodColor } = colorState;

  const bg = `hsl(${hue}, ${saturation}%, ${lightness}%)`;
  const padding = lightness > 85 ? "py-32" : "py-24";

  return (
    <div
      className={`relative flex flex-col items-center justify-center ${padding} transition-all duration-700 ease-in-out rounded-3xl mx-4 overflow-hidden`}
      style={{ background: bg }}
      role="region"
      aria-label="感情状態の可視化"
    >
      <ParticleEffect count={particleCount} hue={hue} animSpeed={animSpeed} />

      <div className="relative z-10 text-center">
        <p
          className="text-5xl font-bold tracking-wide transition-all duration-500"
          style={{ color: moodColor, textShadow: "0 2px 12px rgba(0,0,0,0.15)" }}
        >
          {moodText}
        </p>
      </div>
    </div>
  );
}
