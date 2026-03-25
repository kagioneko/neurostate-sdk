"""テキスト → 感情イベント変換ロジック"""

import sys
from pathlib import Path

# neurostate-sdk のパス解決
sys.path.insert(0, str(Path(__file__).parent.parent.parent))
import neurostate_sdk  # noqa: F401 (パス解決のサイドエフェクト)

from neurostate_sdk import event_to_power, compute_next_neuro_state, NeuroState
from schemas import DetectedEvent

# (キーワードリスト, イベントタイプ, パワースケール)
KEYWORD_RULES: list[tuple[list[str], str, float]] = [
    # ストレス系（高パワー）
    (["締め切り", "間に合わない", "急いで", "やばい", "終わらない", "焦る"], "stress", 2.0),
    # ストレス系（通常）
    (["疲れた", "しんどい", "眠れない", "辛い", "きつい", "だるい", "つらい"], "stress", 1.0),
    # 批判系
    (["ダメだ", "最悪", "むかつく", "腹立つ", "嫌い", "うざい", "失敗した"], "criticism", 1.0),
    # 称賛系
    (["ありがとう", "うれしい", "嬉しい", "最高", "すごい", "素晴らしい", "よかった"], "praise", 1.5),
    # リラックス系
    (["落ち着く", "のんびり", "ゆっくり", "癒される", "安心", "穏やか", "休む"], "relaxation", 1.5),
    # 開放・高揚系
    (["楽しい", "旅行", "新しい", "わくわく", "冒険", "発見", "挑戦", "やってみたい"], "relaxation", 1.0),
    # 絆系
    (["一緒に", "友達", "家族", "仲間", "みんな", "愛してる", "好き", "大切"], "bonding", 1.5),
]

MAX_EVENTS_PER_REQUEST = 3


def detect_events(text: str) -> list[DetectedEvent]:
    """テキストからイベントリストを検出する（最大3件）"""
    detected: list[DetectedEvent] = []

    for keywords, event_type, power_scale in KEYWORD_RULES:
        for keyword in keywords:
            if keyword in text:
                detected.append(DetectedEvent(
                    event_type=event_type,
                    keyword=keyword,
                    power_scale=power_scale,
                ))
                break  # 同ルール内で1キーワードのみ

        if len(detected) >= MAX_EVENTS_PER_REQUEST:
            break

    return detected


def apply_events(state: NeuroState, events: list[DetectedEvent]) -> NeuroState:
    """イベントリストを順次適用してNeuroStateを更新する"""
    for event in events:
        power = event_to_power(event.event_type, event.power_scale)
        state = compute_next_neuro_state(state, power)
    return state
