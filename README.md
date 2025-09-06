# Nano Banana Game

A character-driven game powered by Google Gemini AI with dynamic storytelling and image generation.

## Features

- AI-powered character generation
- Dynamic scene creation
- Interactive storytelling
- Real-time image generation
- Character editing and customization
- Story recap and continuity

## Project Structure

```
nano-banana-game/
├─ README.md
├─ .gitignore
├─ .env.example
├─ requirements.txt
│
├─ backend/
│  ├─ main.py
│  ├─ prompts/
│  ├─ api/
│  ├─ services/
│  ├─ models/
│  └─ store/
│
└─ frontend/
   └─ streamlit_app.py
```

## Setup

1. Copy `.env.example` to `.env` and add your Google API key
2. Install dependencies: `pip install -r requirements.txt`
3. Run the application: `streamlit run frontend/streamlit_app.py`

## Technologies

- Python
- Streamlit (Frontend)
- FastAPI (Backend)
- Google Gemini AI
- Pydantic (Data validation)
