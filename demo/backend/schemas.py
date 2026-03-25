"""リクエスト/レスポンスの Pydantic スキーマ"""

import re
from pydantic import BaseModel, Field, field_validator


class AnalyzeRequest(BaseModel):
    text: str = Field(..., min_length=1, max_length=200)
    session_id: str | None = None

    @field_validator("text")
    @classmethod
    def sanitize_text(cls, v: str) -> str:
        # 制御文字の除去（改行・タブは許可）
        return re.sub(r"[\x00-\x08\x0b\x0c\x0e-\x1f\x7f]", "", v.strip())


class ResetRequest(BaseModel):
    session_id: str = Field(..., min_length=1, max_length=64)


class DetectedEvent(BaseModel):
    event_type: str
    keyword: str
    power_scale: float


class NeuroStateData(BaseModel):
    D: float
    S: float
    C: float
    O: float
    G: float
    E: float
    corruption: float


class EthicsGateData(BaseModel):
    status: str
    reason: str


class AnalyzeData(BaseModel):
    session_id: str
    neuro_state: NeuroStateData
    detected_events: list[DetectedEvent]
    ethics_gate: EthicsGateData


class ResetData(BaseModel):
    session_id: str
    neuro_state: NeuroStateData


class AnalyzeResponse(BaseModel):
    success: bool
    data: AnalyzeData | None = None
    error: str | None = None


class ResetResponse(BaseModel):
    success: bool
    data: ResetData | None = None
    error: str | None = None
