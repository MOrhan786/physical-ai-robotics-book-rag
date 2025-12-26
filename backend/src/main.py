from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
import os
from dotenv import load_dotenv
from .init_db import init_db, populate_chapters

# Load environment variables
load_dotenv()

app = FastAPI(
    title="AI-Native Textbook API",
    description="API for the AI-Native Textbook for Physical AI & Humanoid Robotics",
    version="1.0.0"
)

# Add CORS middleware
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # In production, replace with specific origins
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Initialize database on startup
@app.on_event("startup")
def startup_event():
    print("Initializing database...")
    init_db()
    populate_chapters()
    print("Database initialization complete!")

@app.get("/")
def read_root():
    return {"message": "AI-Native Textbook API is running!"}

# Include API routes
from .api import auth, chapters, chat, progress, translation
app.include_router(auth.router, prefix="/auth", tags=["auth"])
app.include_router(chapters.router, prefix="/chapters", tags=["chapters"])
app.include_router(chat.router, prefix="/chat", tags=["chat"])
app.include_router(progress.router, prefix="/progress", tags=["progress"])
app.include_router(translation.router, prefix="/translation", tags=["translation"])

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)