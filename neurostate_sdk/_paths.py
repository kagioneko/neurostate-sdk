"""依存リポジトリのパスをsys.pathに追加する"""

import sys
from pathlib import Path

_SDK_DIR = Path(__file__).parent.parent
_WORKSPACE = _SDK_DIR.parent

_REPOS = [
    _WORKSPACE / "neurostate-engine",
    _WORKSPACE / "bias-engine-mcp",
    _WORKSPACE / "cognitive-layer",
    _WORKSPACE / "memory-engine-mcp",
]

for _repo in _REPOS:
    _str = str(_repo)
    if _repo.exists() and _str not in sys.path:
        sys.path.insert(0, _str)
