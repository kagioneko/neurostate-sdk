import { useState } from "react";
import type { NeuroStateData, DetectedEvent, EthicsGateResult } from "../types/neurostate";

interface Props {
  state: NeuroStateData;
  events: DetectedEvent[];
  gate: EthicsGateResult | null;
}

const LABELS: [keyof NeuroStateData, string, string][] = [
  ["D", "Dopamine", "#f97316"],
  ["S", "Serotonin", "#10b981"],
  ["C", "Acetylcholine", "#3b82f6"],
  ["O", "Oxytocin", "#ec4899"],
  ["G", "GABA", "#8b5cf6"],
  ["E", "Endorphin", "#eab308"],
];

export function StateDebug({ state, events, gate }: Props) {
  const [open, setOpen] = useState(false);

  return (
    <div className="fixed bottom-4 right-4 z-50">
      <button
        onClick={() => setOpen((v) => !v)}
        className="px-4 py-2 rounded-xl bg-black/20 backdrop-blur-sm text-white text-sm hover:bg-black/30 transition-colors"
        type="button"
      >
        {open ? "▾ 閉じる" : "▸ NeuroState"}
      </button>

      {open && (
        <div className="mt-2 p-4 rounded-2xl bg-white/80 backdrop-blur-sm shadow-xl w-72 text-sm">
          <p className="font-bold text-gray-700 mb-3">NeuroState</p>

          {LABELS.map(([key, label, color]) => (
            <div key={key} className="mb-2">
              <div className="flex justify-between text-xs text-gray-500 mb-1">
                <span>{label}</span>
                <span>{(state[key] as number).toFixed(1)}</span>
              </div>
              <div className="h-2 bg-gray-100 rounded-full overflow-hidden">
                <div
                  className="h-full rounded-full transition-all duration-500"
                  style={{ width: `${state[key]}%`, background: color }}
                />
              </div>
            </div>
          ))}

          {state.corruption > 0 && (
            <div className="mt-2 text-xs text-red-500">
              corruption: {state.corruption.toFixed(1)}
            </div>
          )}

          {gate && (
            <div className={`mt-3 text-xs px-2 py-1 rounded-lg ${gate.status === "PASS" ? "bg-green-50 text-green-700" : "bg-red-50 text-red-700"}`}>
              EthicsGate: {gate.status}
              {gate.reason && ` — ${gate.reason}`}
            </div>
          )}

          {events.length > 0 && (
            <div className="mt-3">
              <p className="text-xs text-gray-500 mb-1">検出イベント</p>
              {events.map((e, i) => (
                <div key={i} className="text-xs bg-gray-50 rounded px-2 py-1 mb-1">
                  <span className="font-medium">{e.event_type}</span>
                  <span className="text-gray-400 ml-1">「{e.keyword}」×{e.power_scale}</span>
                </div>
              ))}
            </div>
          )}
        </div>
      )}
    </div>
  );
}
