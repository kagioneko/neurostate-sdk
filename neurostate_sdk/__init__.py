"""
neurostate-sdk
==============

EmiliaLab 外縁系OSSの統合エントリーポイント。

    from neurostate_sdk import NeuroState, BiasEngine, MemoryEngine
    from neurostate_sdk.cognitive import CognitiveIntegration

サブモジュール:
    neurostate_sdk.core      — NeuroState 感情状態管理
    neurostate_sdk.bias      — BiasEngine 思考傾向管理
    neurostate_sdk.cognitive — CognitiveIntegration 統合層
    neurostate_sdk.memory    — Memory 記憶管理
"""

from neurostate_sdk.core import (
    NeuroState,
    Signals,
    EthicsGateResult,
    compute_next_neuro_state,
    evaluate_ethics_gate,
    event_to_power,
    build_system_prompt,
)
from neurostate_sdk.bias import BiasEngine, Bias, PRESETS
from neurostate_sdk.memory import (
    NeuroSnapshot,
    MemoryEntry,
    SessionSummary,
    save_snapshot,
    restore_latest_snapshot,
    add_memory,
    recall_memory,
    get_recent_summaries,
    save_summary,
)

__version__ = "0.1.0"

__all__ = [
    # core
    "NeuroState",
    "Signals",
    "EthicsGateResult",
    "compute_next_neuro_state",
    "evaluate_ethics_gate",
    "event_to_power",
    "build_system_prompt",
    # bias
    "BiasEngine",
    "Bias",
    "PRESETS",
    # memory
    "NeuroSnapshot",
    "MemoryEntry",
    "SessionSummary",
    "save_snapshot",
    "restore_latest_snapshot",
    "add_memory",
    "recall_memory",
    "get_recent_summaries",
    "save_summary",
]
