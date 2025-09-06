# Edit API Routes
# FastAPI routes for editing characters and scenes
from fastapi import APIRouter, HTTPException
from backend.models.schemas import EditReq
from backend.models.game_state import SceneEntry
from backend.store.session_store import require, set_
from backend.services.gemini_client import edit_scene

router = APIRouter()

@router.post("/edit")
def edit_scene_handler(req: EditReq):
    try:
        state = require(req.session_id, needs_character=True)
    except ValueError as e:
        raise HTTPException(status_code=400, detail=str(e))
    
    # Use the latest scene image for editing, not the original character
    if not state.scenes:
        raise HTTPException(status_code=400, detail="No scenes to edit. Create a scene first.")
    
    latest_scene_ref = state.scenes[-1].image_ref
    ref = edit_scene(latest_scene_ref, req.change)
    state.scenes.append(SceneEntry(image_ref=ref, caption=req.change))
    set_(req.session_id, state)
    return {"image_id": ref.id, "path": ref.path}
