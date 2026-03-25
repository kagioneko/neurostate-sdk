export interface NeuroStateData {
  D: number;  // Dopamine  — 報酬・高揚
  S: number;  // Serotonin — 安定・幸福感
  C: number;  // Acetylcholine — 集中
  O: number;  // Oxytocin  — 絆・親密
  G: number;  // GABA      — 抑制・リラックス
  E: number;  // Endorphin — 快感・達成
  corruption: number;
}

export interface DetectedEvent {
  event_type: string;
  keyword: string;
  power_scale: number;
}

export interface EthicsGateResult {
  status: string;
  reason: string;
}

export interface AnalyzeData {
  session_id: string;
  neuro_state: NeuroStateData;
  detected_events: DetectedEvent[];
  ethics_gate: EthicsGateResult;
}

export interface ApiResponse<T> {
  success: boolean;
  data?: T;
  error?: string;
}

export interface ColorState {
  hue: number;
  saturation: number;
  lightness: number;
  particleCount: number;
  animSpeed: number;
  moodText: string;
  moodColor: string;
}
