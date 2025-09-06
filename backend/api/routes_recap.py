# Recap API Routes
# FastAPI routes for story recap generation
from fastapi import APIRouter, HTTPException
from pathlib import Path
from backend.models.schemas import RecapReq
from backend.store.session_store import require
from backend.services.image_utils import stitch_panels

router = APIRouter()

@router.post("/recap")
def recap(req: RecapReq):
    try:
        state = require(req.session_id, needs_character=True)
    except ValueError as e:
        raise HTTPException(status_code=400, detail=str(e))
    if not state.scenes:
        raise HTTPException(400, "No scenes to recap")
    imgs = [s.image_ref for s in state.scenes[-4:]]
    caps = [s.caption for s in state.scenes[-4:]]
    out = stitch_panels(imgs, caps)
    out_path = Path("generated") / f"{req.session_id}_recap.png"
    out.save(out_path)
    return {"path": str(out_path)}
