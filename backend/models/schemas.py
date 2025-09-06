# Pydantic Schemas
# Data models and validation schemas
from pydantic import BaseModel

class CharacterReq(BaseModel):
    session_id: str
    description: str
    style: str | None = "comic"

class SceneReq(BaseModel):
    session_id: str
    scene: str

class EditReq(BaseModel):
    session_id: str
    change: str

class RecapReq(BaseModel):
    session_id: str
