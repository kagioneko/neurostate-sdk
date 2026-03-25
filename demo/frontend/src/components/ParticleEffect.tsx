import { useMemo } from "react";

interface Props {
  count: number;
  hue: number;
  animSpeed: number;
}

const MAX_PARTICLES = 20;

export function ParticleEffect({ count, hue, animSpeed }: Props) {
  const safeCount = Math.min(Math.max(0, count), MAX_PARTICLES);

  const particles = useMemo(() => (
    Array.from({ length: safeCount }, (_, i) => ({
      id: i,
      left: Math.random() * 100,
      bottom: Math.random() * 20,
      size: 4 + Math.random() * 8,
      delay: Math.random() * 3,
      opacity: 0.4 + Math.random() * 0.4,
    }))
  ), [safeCount]);

  if (safeCount === 0) return null;

  return (
    <div className="absolute inset-0 overflow-hidden pointer-events-none" aria-hidden="true">
      {particles.map((p) => (
        <div
          key={p.id}
          className="particle"
          style={{
            left: `${p.left}%`,
            bottom: `${p.bottom}%`,
            width: p.size,
            height: p.size,
            background: `hsla(${hue}, 70%, 65%, ${p.opacity})`,
            animationDelay: `${p.delay}s`,
            "--anim-speed": animSpeed,
          } as React.CSSProperties}
        />
      ))}
    </div>
  );
}
