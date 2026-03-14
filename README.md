# neurostate-sdk

EmiliaLab 外縁系OSSの統合SDK。

バラバラな4リポジトリを1つのネームスペースで使えるようにします。

## インポートの変化

```python
# これが…
from core.state_model import NeuroState
from bias_core.bias_engine import BiasEngine
from cognitive_core.cognitive_integration import CognitiveIntegration
from memory_core import save_snapshot

# これになる
from neurostate_sdk import NeuroState, BiasEngine, save_snapshot
from neurostate_sdk.cognitive import CognitiveIntegration
```

## 前提

同じ親ディレクトリに以下の4リポジトリをクローンしてください：

```bash
git clone https://github.com/kagioneko/neurostate-engine
git clone https://github.com/kagioneko/bias-engine-mcp
git clone https://github.com/kagioneko/cognitive-layer
git clone https://github.com/kagioneko/memory-engine-mcp
git clone https://github.com/kagioneko/neurostate-sdk
```

## セットアップ

```bash
cd neurostate-sdk
pip install mcp pydantic pyyaml
```

## クイックスタート

```python
from neurostate_sdk import (
    NeuroState,
    BiasEngine,
    event_to_power,
    compute_next_neuro_state,
    build_system_prompt,
    add_memory,
    recall_memory,
)
from neurostate_sdk.cognitive import CognitiveIntegration

# 感情状態を更新
state = NeuroState()
state = compute_next_neuro_state(state, event_to_power("praise", 2.0))

# 思考傾向を設定
bias = BiasEngine(persist=False)
bias.activate_preset("paranoid_reviewer")

# system prompt生成
prompt = build_system_prompt(state=state, persona_name="AI", blocks=["neuro"])

# 記憶を保存・検索
add_memory("user_01", "今日は盛り上がった", memory_type="episodic")
results = recall_memory("user_01", query="盛り上がった")

# 統合層で一括処理
ci = CognitiveIntegration(user_id="user_01")
snapshot = ci.update("criticism", power=2.0)
print(snapshot.policy)
```

動作確認：

```bash
python examples/demo.py
```

## サブモジュール

| モジュール | 元リポジトリ | 主なクラス・関数 |
|-----------|------------|----------------|
| `neurostate_sdk.core` | neurostate-engine | `NeuroState`, `compute_next_neuro_state`, `build_system_prompt` |
| `neurostate_sdk.bias` | bias-engine-mcp | `BiasEngine`, `PRESETS` |
| `neurostate_sdk.cognitive` | cognitive-layer | `CognitiveIntegration`, `CognitionSnapshot` |
| `neurostate_sdk.memory` | memory-engine-mcp | `add_memory`, `recall_memory`, `save_snapshot` |

トップレベル（`from neurostate_sdk import ...`）では主要クラス・関数を直接インポートできます。

## 関連リポジトリ

| リポジトリ | 役割 |
|-----------|------|
| [neurostate-engine](https://github.com/kagioneko/neurostate-engine) | 感情状態管理 |
| [bias-engine-mcp](https://github.com/kagioneko/bias-engine-mcp) | 思考傾向管理 |
| [cognitive-layer](https://github.com/kagioneko/cognitive-layer) | 統合層 |
| [memory-engine-mcp](https://github.com/kagioneko/memory-engine-mcp) | 記憶管理 |
| [apie](https://github.com/kagioneko/apie) | ビジュアルUI |

## ライセンス

MIT
