# Character API Routes
# FastAPI routes for character generation and management
from fastapi import APIRouter
from pathlib import Path
from backend.models.schemas import CharacterReq
from backend.models.game_state import GameState, SceneEntry
from backend.store.session_store import get, set_
from backend.services.gemini_client import generate_character

router = APIRouter()

def render_character(desc: str, style: str) -> str:
    return f"Style={style}\n{desc}"

@router.post("/character")
def create_character(req: CharacterReq):
    prompt = render_character(req.description, req.style or "comic")
    ref = generate_character(prompt)
    state = get(req.session_id) or GameState()
    state.character_ref = ref
    set_(req.session_id, state)
    return {"image_id": ref.id, "path": ref.path}
