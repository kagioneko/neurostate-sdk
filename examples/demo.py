"""neurostate-sdk 動作確認デモ"""

# ── これだけでOK ──────────────────────────────────────────────────
from neurostate_sdk import (
    NeuroState,
    BiasEngine,
    event_to_power,
    compute_next_neuro_state,
    build_system_prompt,
    add_memory,
    recall_memory,
    save_summary,
    get_recent_summaries,
    SessionSummary,
)
from neurostate_sdk.cognitive import CognitiveIntegration

print("=== neurostate-sdk デモ ===\n")

# ── 1. NeuroState ───────────────────────────────────────────────
print("── 1. NeuroState ──")
state = NeuroState()
signals = event_to_power("praise", 2.0)
state = compute_next_neuro_state(state, signals)
print(f"praise後: D={state.D:.1f}, S={state.S:.1f}, O={state.O:.1f}")

# ── 2. BiasEngine ───────────────────────────────────────────────
print("\n── 2. BiasEngine ──")
engine = BiasEngine(persist=False)
engine.activate_preset("paranoid_reviewer")
biases = engine.get_biases()
print(f"paranoid_reviewer: {biases}")

# ── 3. System Prompt 生成 ───────────────────────────────────────
print("\n── 3. System Prompt ──")
prompt = build_system_prompt(
    state=state,
    persona_name="テストAI",
    blocks=["neuro", "anti_yesman"],
)
print(prompt[:200] + "...")

# ── 4. Memory ───────────────────────────────────────────────────
print("\n── 4. Memory ──")
add_memory("sdk_demo", "SDKのデモを実行した", memory_type="episodic", tags=["demo"])
results = recall_memory("sdk_demo", query="デモ")
print(f"recall: {[r.content for r in results]}")

# ── 5. CognitiveIntegration ────────────────────────────────────
print("\n── 5. CognitiveIntegration ──")
ci = CognitiveIntegration(user_id="sdk_demo")
snapshot = ci.update("criticism", power=2.0)
print(f"criticism後 policy: {snapshot.policy}")

print("\n=== デモ完了 ===")
