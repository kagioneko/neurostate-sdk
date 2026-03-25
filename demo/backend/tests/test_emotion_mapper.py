"""emotion_mapper のテスト"""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent.parent))
sys.path.insert(0, str(Path(__file__).parent.parent.parent.parent))

import neurostate_sdk  # noqa: F401

from emotion_mapper import detect_events, apply_events
from neurostate_sdk import NeuroState


def test_detect_stress():
    events = detect_events("今日は疲れた")
    assert any(e.event_type == "stress" for e in events)


def test_detect_praise():
    events = detect_events("ありがとう！最高だった")
    assert any(e.event_type == "praise" for e in events)


def test_detect_no_match():
    events = detect_events("今日は晴れでした")
    assert events == []


def test_max_events():
    # 多数のキーワードを含むテキスト
    text = "疲れた 締め切り 嫌い ありがとう 落ち着く 一緒に"
    events = detect_events(text)
    assert len(events) <= 3


def test_apply_events_changes_state():
    state = NeuroState()
    events = detect_events("ありがとう")
    new_state = apply_events(state, events)
    # praiseイベントでDopamineが変化しているはず
    assert new_state.D != state.D or new_state.E != state.E


def test_apply_no_events():
    state = NeuroState()
    new_state = apply_events(state, [])
    assert new_state.D == state.D
    assert new_state.S == state.S
