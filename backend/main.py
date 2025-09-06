# Backend main entry point
# FastAPI application for the Nano Banana Game
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from backend.api.routes_character import router as character_router
from backend.api.routes_scene import router as scene_router
from backend.api.routes_edit import router as edit_router
from backend.api.routes_recap import router as recap_router

app = FastAPI(title="Nano Banana Game API")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"], allow_credentials=True,
    allow_methods=["*"], allow_headers=["*"],
)

app.include_router(character_router, prefix="/api")
app.include_router(scene_router, prefix="/api")
app.include_router(edit_router, prefix="/api")
app.include_router(recap_router, prefix="/api")
