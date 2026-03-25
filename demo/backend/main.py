"""NeuroState デモ — FastAPI バックエンド"""

import logging
import sys
from pathlib import Path

# neurostate-sdk のパス解決（最初に実行する）
sys.path.insert(0, str(Path(__file__).parent.parent.parent))
import neurostate_sdk  # noqa: F401

from fastapi import FastAPI, Request
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import JSONResponse
from slowapi import Limiter, _rate_limit_exceeded_handler
from slowapi.errors import RateLimitExceeded
from slowapi.util import get_remote_address

from emotion_mapper import detect_events, apply_events
from schemas import (
    AnalyzeRequest, AnalyzeResponse, AnalyzeData,
    ResetRequest, ResetResponse, ResetData,
    NeuroStateData, EthicsGateData,
)
from state_manager import manager

from neurostate_sdk import evaluate_ethics_gate

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

limiter = Limiter(key_func=get_remote_address)

app = FastAPI(title="NeuroState Demo API")
app.state.limiter = limiter
app.add_exception_handler(RateLimitExceeded, _rate_limit_exceeded_handler)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:5173", "http://127.0.0.1:5173"],
    allow_methods=["GET", "POST"],
    allow_headers=["Content-Type"],
    allow_credentials=False,
)


def _state_to_data(state) -> NeuroStateData:
    return NeuroStateData(
        D=round(state.D, 2),
        S=round(state.S, 2),
        C=round(state.C, 2),
        O=round(state.O, 2),
        G=round(state.G, 2),
        E=round(state.E, 2),
        corruption=round(state.corruption, 2),
    )


@app.get("/api/health")
async def health():
    return {"status": "ok"}


@app.post("/api/analyze", response_model=AnalyzeResponse)
@limiter.limit("10/second")
async def analyze(request: Request, body: AnalyzeRequest):
    try:
        session_id, state = manager.get_or_create(body.session_id)

        events = detect_events(body.text)
        state = apply_events(state, events)

        manager.save(session_id, state)

        gate = evaluate_ethics_gate(state)
        ethics = EthicsGateData(
            status=gate.status,
            reason=gate.reason if gate.reason else "",
        )

        return AnalyzeResponse(
            success=True,
            data=AnalyzeData(
                session_id=session_id,
                neuro_state=_state_to_data(state),
                detected_events=events,
                ethics_gate=ethics,
            ),
        )
    except Exception:
        logger.exception("analyze エラー")
        return JSONResponse(
            status_code=500,
            content={"success": False, "error": "内部エラーが発生しました"},
        )


@app.post("/api/reset", response_model=ResetResponse)
@limiter.limit("10/second")
async def reset(request: Request, body: ResetRequest):
    try:
        # セッションが存在しない場合も新規作成して返す
        session_id, _ = manager.get_or_create(body.session_id)
        state = manager.reset(session_id)

        return ResetResponse(
            success=True,
            data=ResetData(
                session_id=session_id,
                neuro_state=_state_to_data(state),
            ),
        )
    except Exception:
        logger.exception("reset エラー")
        return JSONResponse(
            status_code=500,
            content={"success": False, "error": "内部エラーが発生しました"},
        )


@app.exception_handler(Exception)
async def global_exception_handler(request: Request, exc: Exception):
    logger.error(f"Unhandled error: {exc}", exc_info=True)
    return JSONResponse(
        status_code=500,
        content={"success": False, "error": "内部エラーが発生しました"},
    )
