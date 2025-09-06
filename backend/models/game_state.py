# Game State Management
# Models for tracking game state and progress
from dataclasses import dataclass, field
from typing import Any, List, Dict

@dataclass
class ImageRef:
    id: str
    path: str  # local path to saved image

@dataclass
class SceneEntry:
    image_ref: ImageRef
    caption: str

@dataclass
class GameState:
    character_ref: ImageRef | None = None
    scenes: List[SceneEntry] = field(default_factory=list)
