import { useState, useRef, useCallback } from "react";
import type { NeuroStateData, DetectedEvent, EthicsGateResult } from "../types/neurostate";
import { analyzeText, resetState } from "../utils/api";

interface UseNeuroStateReturn {
  neuroState: NeuroStateData | null;
  detectedEvents: DetectedEvent[];
  ethicsGate: EthicsGateResult | null;
  isLoading: boolean;
  error: string | null;
  analyze: (text: string) => Promise<void>;
  reset: () => Promise<void>;
}

const DEFAULT_STATE: NeuroStateData = {
  D: 50, S: 50, C: 50, O: 20, G: 50, E: 50, corruption: 0,
};

export function useNeuroState(): UseNeuroStateReturn {
  const [neuroState, setNeuroState] = useState<NeuroStateData | null>(DEFAULT_STATE);
  const [detectedEvents, setDetectedEvents] = useState<DetectedEvent[]>([]);
  const [ethicsGate, setEthicsGate] = useState<EthicsGateResult | null>(null);
  const [isLoading, setIsLoading] = useState(false);
  const [error, setError] = useState<string | null>(null);

  const sessionIdRef = useRef<string | null>(null);
  const abortRef = useRef<AbortController | null>(null);

  const analyze = useCallback(async (text: string) => {
    // 前のリクエストをキャンセル
    abortRef.current?.abort();
    abortRef.current = new AbortController();

    setIsLoading(true);
    setError(null);

    try {
      const res = await analyzeText(text, sessionIdRef.current, abortRef.current.signal);

      if (res.success && res.data) {
        sessionIdRef.current = res.data.session_id;
        setNeuroState(res.data.neuro_state);
        setDetectedEvents(res.data.detected_events);
        setEthicsGate(res.data.ethics_gate);
      } else {
        setError(res.error ?? "エラーが発生しました");
      }
    } catch (err) {
      if (err instanceof Error && err.name === "AbortError") return;
      setError("サーバーに接続できません");
    } finally {
      setIsLoading(false);
    }
  }, []);

  const reset = useCallback(async () => {
    if (!sessionIdRef.current) {
      setNeuroState(DEFAULT_STATE);
      setDetectedEvents([]);
      setEthicsGate(null);
      return;
    }

    setIsLoading(true);
    try {
      const res = await resetState(sessionIdRef.current);
      if (res.success && res.data) {
        setNeuroState(res.data.neuro_state);
        setDetectedEvents([]);
        setEthicsGate(null);
        setError(null);
      }
    } catch {
      setError("リセットに失敗しました");
    } finally {
      setIsLoading(false);
    }
  }, []);

  return { neuroState, detectedEvents, ethicsGate, isLoading, error, analyze, reset };
}
