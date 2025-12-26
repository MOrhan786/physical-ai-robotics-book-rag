# AI-Native Textbook Backend

This is the backend service for the AI-Native Textbook for Physical AI & Humanoid Robotics.

## Features

- User authentication and management
- Chapter content management
- Progress tracking
- AI-powered Q&A through RAG system
- Content personalization
- Urdu translation with caching

## Requirements

- Python 3.8+
- PostgreSQL database (or compatible)
- Qdrant vector store

## Setup

1. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```

2. Set up environment variables in `.env`:
   ```env
   DATABASE_URL=postgresql://username:password@localhost/dbname
   QDRANT_URL=https://your-cluster-url
   QDRANT_API_KEY=your-api-key
   QDRANT_COLLECTION_NAME=rag-chatbot
   OPENROUTER_API_KEY=your-openrouter-key
   ```

3. Run the application:
   ```bash
   python run.py
   ```

## API Endpoints

- `GET /` - Health check
- `POST /auth/register` - User registration
- `POST /auth/login` - User login
- `GET /chapters/` - Get all chapters
- `GET /chapters/{id}` - Get specific chapter
- `GET /chapters/{id}/personalized?user_id={user_id}` - Get personalized chapter
- `POST /chat/` - Ask questions about textbook content
- `GET /progress/user/{user_id}` - Get user progress
- `POST /translation/{chapter_id}` - Translate chapter content

## Project Structure

```
backend/
├── src/
│   ├── api/          # API routes
│   ├── models/       # Database models
│   ├── services/     # Business logic
│   ├── utils/        # Utility functions
│   ├── database.py   # Database configuration
│   ├── init_db.py    # Database initialization
│   └── main.py       # Application entry point
├── requirements.txt  # Dependencies
├── run.py           # Run script
└── .env            # Environment variables
```