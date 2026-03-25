"""APIエンドポイントの統合テスト"""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent.parent))
sys.path.insert(0, str(Path(__file__).parent.parent.parent.parent))

import pytest
from httpx import AsyncClient, ASGITransport
from main import app


@pytest.mark.asyncio
async def test_health():
    async with AsyncClient(transport=ASGITransport(app=app), base_url="http://test") as client:
        res = await client.get("/api/health")
    assert res.status_code == 200
    assert res.json()["status"] == "ok"


@pytest.mark.asyncio
async def test_analyze_basic():
    async with AsyncClient(transport=ASGITransport(app=app), base_url="http://test") as client:
        res = await client.post("/api/analyze", json={"text": "ありがとう"})
    assert res.status_code == 200
    data = res.json()
    assert data["success"] is True
    assert "session_id" in data["data"]
    assert "neuro_state" in data["data"]


@pytest.mark.asyncio
async def test_analyze_session_continuity():
    async with AsyncClient(transport=ASGITransport(app=app), base_url="http://test") as client:
        res1 = await client.post("/api/analyze", json={"text": "ありがとう"})
        session_id = res1.json()["data"]["session_id"]

        res2 = await client.post("/api/analyze", json={"text": "楽しい", "session_id": session_id})
    assert res2.json()["data"]["session_id"] == session_id


@pytest.mark.asyncio
async def test_analyze_text_too_long():
    long_text = "あ" * 201
    async with AsyncClient(transport=ASGITransport(app=app), base_url="http://test") as client:
        res = await client.post("/api/analyze", json={"text": long_text})
    assert res.status_code == 422


@pytest.mark.asyncio
async def test_analyze_empty_text():
    async with AsyncClient(transport=ASGITransport(app=app), base_url="http://test") as client:
        res = await client.post("/api/analyze", json={"text": ""})
    assert res.status_code == 422


@pytest.mark.asyncio
async def test_reset():
    async with AsyncClient(transport=ASGITransport(app=app), base_url="http://test") as client:
        res1 = await client.post("/api/analyze", json={"text": "疲れた"})
        session_id = res1.json()["data"]["session_id"]

        res2 = await client.post("/api/reset", json={"session_id": session_id})
    assert res2.status_code == 200
    data = res2.json()
    assert data["success"] is True
    # リセット後はデフォルト値（50.0付近）に戻る
    ns = data["data"]["neuro_state"]
    assert 45.0 <= ns["D"] <= 55.0
