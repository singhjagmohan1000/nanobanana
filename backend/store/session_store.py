# Session Store
# Session management and data persistence
from typing import Dict
# simple in-memory store (OK for hackathon)
from backend.models.game_state import GameState

_STORE: Dict[str, GameState] = {}

def get(session_id: str) -> GameState | None:
    return _STORE.get(session_id)

def set_(session_id: str, state: GameState) -> None:
    _STORE[session_id] = state

def require(session_id: str, needs_character: bool = False) -> GameState:
    state = _STORE.get(session_id)
    if state is None:
        state = GameState()
        _STORE[session_id] = state
    if needs_character and state.character_ref is None:
        raise ValueError("Character not created yet for this session")
    return state
