# Scene API Routes
# FastAPI routes for scene generation and management
from fastapi import APIRouter, HTTPException
from backend.models.schemas import SceneReq
from backend.models.game_state import GameState, SceneEntry
from backend.store.session_store import require, set_
from backend.services.gemini_client import generate_scene

router = APIRouter()

@router.post("/scene")
def new_scene(req: SceneReq):
    try:
        state = require(req.session_id, needs_character=True)
    except ValueError as e:
        raise HTTPException(status_code=400, detail=str(e))
    ref = generate_scene(state.character_ref, f"{req.scene}")
    state.scenes.append(SceneEntry(image_ref=ref, caption=req.scene))
    set_(req.session_id, state)
    return {"image_id": ref.id, "path": ref.path}
