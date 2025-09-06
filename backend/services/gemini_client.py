# Gemini AI Client Service
# Service for interacting with Google Gemini API
import os, uuid, base64
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont
from dotenv import load_dotenv
from io import BytesIO
from google import genai
from google.genai import types
from backend.models.game_state import ImageRef

load_dotenv()
GENERATED_DIR = Path("generated")
GENERATED_DIR.mkdir(exist_ok=True)
MODEL_NAME = "gemini-2.5-flash-image-preview" 
API_KEY = os.getenv("GEMINI_API_KEY", "")

# Configure the client with API key
client = genai.Client(api_key=API_KEY)

# Model generation config for consistency
GENERATION_CONFIG = types.GenerateContentConfig(
    temperature=0.3,  # Lower temperature for more consistent outputs
    top_p=0.8,
    top_k=20,
    max_output_tokens=1024,
)

# Store character seed for consistency
_character_seed = None

def _fake_image(text: str, hint: str) -> Image.Image:
    img = Image.new("RGB", (896, 896), (240, 240, 250))
    d = ImageDraw.Draw(img)
    d.text((24, 24), hint, align="left")
    d.text((24, 64), text, align="left")
    return img

def _save(img: Image.Image) -> ImageRef:
    img_id = str(uuid.uuid4())
    path = GENERATED_DIR / f"{img_id}.png"
    img.save(path)
    return ImageRef(id=img_id, path=str(path))

def generate_character(prompt_text: str) -> ImageRef:
    """
    Create the base character image with consistent seed.
    """
    global _character_seed
    
    # Generate a seed for character consistency
    if _character_seed is None:
        _character_seed = str(uuid.uuid4())[:8]
    
    # Enhanced prompt with consistency instructions
    enhanced_prompt = f"{prompt_text}. Character ID: {_character_seed}. Create a unique, memorable character with distinctive features that can be easily recognized in future scenes."
    
    response = client.models.generate_content(
        model=MODEL_NAME,
        contents=enhanced_prompt,
        config=GENERATION_CONFIG,
    )
    
    image_parts = [
        part.inline_data.data
        for part in response.candidates[0].content.parts
        if part.inline_data
    ]
    
    if image_parts:
        image = Image.open(BytesIO(image_parts[0]))
        img_id = str(uuid.uuid4())
        path = GENERATED_DIR / f"{img_id}.png"
        image.save(path)
        return ImageRef(id=img_id, path=str(path))
    else:
        # Fallback to fake image if no image generated
        fake_img = _fake_image(prompt_text, "CHARACTER")
        return _save(fake_img)

def generate_scene(reference_image: ImageRef, prompt_text: str) -> ImageRef:
    """
    Generate a new scene with the same character as reference.
    """
    global _character_seed
    
    # Load and encode reference image
    with open(reference_image.path, "rb") as f:
        ref_img_data = f.read()
    ref_img_b64 = base64.b64encode(ref_img_data).decode('utf-8')
    
    # Enhanced prompt with character consistency
    enhanced_prompt = f"Use the SAME character from the attached image. Preserve face, hair, outfit, proportions and art style. Now place them in this scene: {prompt_text}"
    
    # Create contents with both text and image
    contents = [
        {"text": enhanced_prompt},
        {"inline_data": {"mime_type": "image/png", "data": ref_img_b64}}
    ]
    
    response = client.models.generate_content(
        model=MODEL_NAME,
        contents=contents,
        config=GENERATION_CONFIG,
    )
    
    image_parts = [
        part.inline_data.data
        for part in response.candidates[0].content.parts
        if part.inline_data
    ]
    
    if image_parts:
        image = Image.open(BytesIO(image_parts[0]))
        img_id = str(uuid.uuid4())
        path = GENERATED_DIR / f"{img_id}.png"
        image.save(path)
        return ImageRef(id=img_id, path=str(path))
    else:
        # Fallback to fake image if no image generated
        fake_img = _fake_image(prompt_text, "SCENE")
        return _save(fake_img)


def edit_scene(reference_image: ImageRef, edit_text: str) -> ImageRef:
    """
    Apply an edit to the existing scene (add prop, modify environment).
    """
    global _character_seed
    
    # Load and encode reference image
    with open(reference_image.path, "rb") as f:
        ref_img_data = f.read()
    ref_img_b64 = base64.b64encode(ref_img_data).decode('utf-8')
    
    # Apply targeted edit to the existing scene while preserving everything else
    enhanced_prompt = f"Take the attached image and make ONLY this specific change: {edit_text}. Keep everything else exactly the same - same character, same pose, same background, same lighting, same art style. Only modify what is specifically requested."
    
    # Create contents with both text and image
    contents = [
        {"text": enhanced_prompt},
        {"inline_data": {"mime_type": "image/png", "data": ref_img_b64}}
    ]
    
    response = client.models.generate_content(
        model=MODEL_NAME,
        contents=contents,
        config=GENERATION_CONFIG,
    )
    
    image_parts = [
        part.inline_data.data
        for part in response.candidates[0].content.parts
        if part.inline_data
    ]
    
    if image_parts:
        image = Image.open(BytesIO(image_parts[0]))
        img_id = str(uuid.uuid4())
        path = GENERATED_DIR / f"{img_id}.png"
        image.save(path)
        return ImageRef(id=img_id, path=str(path))
    else:
        # Fallback to fake image if no image generated
        fake_img = _fake_image(edit_text, "EDIT")
        return _save(fake_img)

def reset_character_seed():
    """
    Reset character seed to generate a new character.
    """
    global _character_seed
    _character_seed = None

