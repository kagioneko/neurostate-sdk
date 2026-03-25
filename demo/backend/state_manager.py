"""セッションごとの NeuroState をインメモリ管理する"""

import time
import uuid
from dataclasses import dataclass, field

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent.parent.parent))
import neurostate_sdk  # noqa: F401

from neurostate_sdk import NeuroState

SESSION_TTL_SECONDS = 1800  # 30分


@dataclass
class SessionEntry:
    state: NeuroState
    last_accessed: float = field(default_factory=time.time)


class StateManager:
    def __init__(self) -> None:
        self._sessions: dict[str, SessionEntry] = {}

    def _purge_expired(self) -> None:
        now = time.time()
        expired = [
            sid for sid, entry in self._sessions.items()
            if now - entry.last_accessed > SESSION_TTL_SECONDS
        ]
        for sid in expired:
            del self._sessions[sid]

    def get_or_create(self, session_id: str | None) -> tuple[str, NeuroState]:
        self._purge_expired()

        if session_id and session_id in self._sessions:
            entry = self._sessions[session_id]
            entry.last_accessed = time.time()
            return session_id, entry.state

        new_id = session_id or str(uuid.uuid4())
        state = NeuroState()
        self._sessions[new_id] = SessionEntry(state=state)
        return new_id, state

    def save(self, session_id: str, state: NeuroState) -> None:
        if session_id in self._sessions:
            self._sessions[session_id].state = state
            self._sessions[session_id].last_accessed = time.time()

    def reset(self, session_id: str) -> NeuroState:
        state = NeuroState()
        self._sessions[session_id] = SessionEntry(state=state)
        return state


# シングルトン
manager = StateManager()
