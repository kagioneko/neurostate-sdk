# neurostate-sdk

**Unified SDK for the EmiliaLab AI psychology stack**

[![Python](https://img.shields.io/badge/python-3.10%2B-blue)](https://www.python.org/)
[![License: MIT](https://img.shields.io/badge/License-MIT-green.svg)](LICENSE)

> 🇯🇵 [日本語版 README はこちら](README.md)

One import namespace for four repositories: NeuroState, BiasEngine, CognitiveLayer, and MemoryEngine.

---

## Before / After

```python
# Before — importing from 4 separate repos
from core.state_model import NeuroState
from bias_core.bias_engine import BiasEngine
from cognitive_core.cognitive_integration import CognitiveIntegration
from memory_core import save_snapshot

# After — unified SDK
from neurostate_sdk import NeuroState, BiasEngine, save_snapshot
from neurostate_sdk.cognitive import CognitiveIntegration
```

---

## The Stack

| Layer | Repository | Role |
|-------|-----------|------|
| Internal state | [neurostate-engine](https://github.com/kagioneko/neurostate-engine) | Neurotransmitter balance, EthicsGate |
| Cognitive bias | [bias-engine-mcp](https://github.com/kagioneko/bias-engine-mcp) | Reasoning tendencies, interpretation bias |
| Cognition integration | [cognitive-layer](https://github.com/kagioneko/cognitive-layer) | Combines state + bias → behavioral policy |
| Session memory | [memory-engine-mcp](https://github.com/kagioneko/memory-engine-mcp) | Persistent memory across sessions |

---

## Installation

Clone all repositories into the same parent directory:

```bash
git clone https://github.com/kagioneko/neurostate-engine
git clone https://github.com/kagioneko/bias-engine-mcp
git clone https://github.com/kagioneko/cognitive-layer
git clone https://github.com/kagioneko/memory-engine-mcp
git clone https://github.com/kagioneko/neurostate-sdk
```

Install dependencies:

```bash
cd neurostate-sdk
pip install mcp pydantic pyyaml
```

---

## Quick Start

```python
from neurostate_sdk import NeuroState, BiasEngine, event_to_power, compute_next_neuro_state
from neurostate_sdk.cognitive import CognitiveIntegration

# Initialize
state = NeuroState()
bias = BiasEngine()
cog = CognitiveIntegration(state, bias)

# Apply an event
power = event_to_power("praise", 2.0)
state = compute_next_neuro_state(state, power)

# Get behavioral policy
policy = cog.get_policy()
print(policy)  # {"warmth": 0.8, "openness": 0.7, "defensiveness": 0.1, ...}

# Generate system prompt
prompt = cog.generate_system_prompt()
```

---

## Related Projects

- [neurostate-engine](https://github.com/kagioneko/neurostate-engine) — Emotional state modeling
- [bias-engine-mcp](https://github.com/kagioneko/bias-engine-mcp) — Cognitive bias management
- [cognitive-layer](https://github.com/kagioneko/cognitive-layer) — Cognition integration
- [memory-engine-mcp](https://github.com/kagioneko/memory-engine-mcp) — Session memory
- [ai-red-teaming-engine](https://github.com/kagioneko/ai-red-teaming-engine) — Security auditing (uses NeuroState for AI Immune System)

---

## License

MIT © [Emilia Lab](https://kagioneko.com/emilia_lab/)
