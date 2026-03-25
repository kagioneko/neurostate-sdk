import { useEffect } from "react";
import { useNeuroState } from "./hooks/useNeuroState";
import { computeColorState } from "./utils/colorMapper";
import { SearchBar } from "./components/SearchBar";
import { EmotionDisplay } from "./components/EmotionDisplay";
import { StateDebug } from "./components/StateDebug";
import type { NeuroStateData } from "./types/neurostate";

const DEFAULT_STATE: NeuroStateData = {
  D: 50, S: 50, C: 50, O: 20, G: 50, E: 50, corruption: 0,
};

export default function App() {
  const { neuroState, detectedEvents, ethicsGate, isLoading, error, analyze, reset } =
    useNeuroState();

  const state = neuroState ?? DEFAULT_STATE;
  const colorState = computeColorState(state);

  // 背景色を body にも反映
  useEffect(() => {
    const bg = `hsl(${colorState.hue}, ${colorState.saturation}%, ${Math.min(colorState.lightness + 4, 100)}%)`;
    document.body.style.background = bg;
    document.body.style.transition = "background 0.8s ease-in-out";
  }, [colorState.hue, colorState.saturation, colorState.lightness]);

  return (
    <div className="min-h-screen flex flex-col items-center justify-center gap-8 px-4 py-12">
      <div className="text-center">
        <h1 className="text-3xl font-bold text-gray-700/80 mb-1">NeuroState UI</h1>
        <p className="text-gray-400 text-sm">文字を打つと気分が変わります</p>
      </div>

      <SearchBar onAnalyze={analyze} onReset={reset} isLoading={isLoading} />

      {error && (
        <p className="text-red-500 text-sm bg-red-50 px-4 py-2 rounded-xl" role="alert">
          {error}
        </p>
      )}

      <div className="w-full max-w-2xl">
        <EmotionDisplay colorState={colorState} />
      </div>

      <StateDebug state={state} events={detectedEvents} gate={ethicsGate} />
    </div>
  );
}
