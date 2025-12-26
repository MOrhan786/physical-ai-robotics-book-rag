# Quickstart Guide: AI-Native Textbook for Physical AI & Humanoid Robotics

## Overview
This guide provides a quick setup and deployment process for the AI-Native Textbook application. The application consists of a Docusaurus frontend, FastAPI backend, RAG services, and specialized AI agents.

## Prerequisites
- Node.js 18+ for Docusaurus frontend
- Python 3.11+ for backend services
- Access to Neon database (free tier)
- Access to Qdrant vector store (free tier)
- API keys for AI services (OpenAI/Anthropic)
- Git for version control

## Architecture Overview
```
┌─────────────────┐    ┌──────────────────┐    ┌─────────────────┐
│   Frontend      │◄──►│    Backend       │◄──►│   RAG Service   │
│  (Docusaurus)   │    │   (FastAPI)      │    │ (Vector Store)  │
└─────────────────┘    └──────────────────┘    └─────────────────┘
         │                       │                        │
         ▼                       ▼                        ▼
┌─────────────────┐    ┌──────────────────┐    ┌─────────────────┐
│    Website      │    │  Database        │    │  Vector Store   │
│   (Vercel)      │    │   (Neon)         │    │   (Qdrant)      │
└─────────────────┘    └──────────────────┘    └─────────────────┘
```

## Local Development Setup

### 1. Clone and Navigate
```bash
git clone <repository-url>
cd <repository-name>
```

### 2. Backend Setup
```bash
# Navigate to backend directory
cd backend

# Create virtual environment
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate

# Install dependencies
pip install -r requirements.txt

# Set environment variables
cp .env.example .env
# Edit .env with your database and API keys

# Run backend
python src/main.py
```

### 3. Frontend Setup
```bash
# Navigate to website directory
cd website

# Install dependencies
npm install

# Set environment variables
cp .env.example .env
# Edit .env with your backend API URL

# Run development server
npm start
```

### 4. RAG Service Setup
```bash
# Navigate to rag directory
cd rag

# Install dependencies
pip install -r requirements.txt

# Set environment variables
cp .env.example .env
# Edit .env with your Qdrant and API keys

# Initialize vector store
python src/vector_store.py --init
```

## Deployment

### Backend (Railway)
```bash
# Install Railway CLI
npm install -g @railway/cli

# Login to Railway
railway login

# Link to project
railway link

# Deploy backend
railway up
```

### Frontend (Vercel)
```bash
# Install Vercel CLI
npm install -g vercel

# Login to Vercel
vercel login

# Deploy website
cd website
vercel --prod
```

## API Endpoints

### Authentication
- `POST /auth/register` - Register new user
- `POST /auth/login` - Login user

### Chapters
- `GET /chapters` - Get all textbook chapters
- `GET /chapters/{id}` - Get specific chapter
- `POST /chapters/{id}/translate` - Get Urdu translation

### Chat & RAG
- `POST /chat` - Ask question about textbook content

### Progress Tracking
- `GET /progress` - Get user's reading progress
- `PUT /progress/{id}` - Update progress for chapter

## Testing the Application

### Unit Tests
```bash
# Backend tests
cd backend
python -m pytest tests/

# Frontend tests
cd website
npm test
```

### Integration Tests
```bash
# Run full integration test suite
cd backend
python -m pytest tests/integration/
```

## Environment Variables

### Backend (.env)
```env
DATABASE_URL=your_neon_database_url
QDRANT_URL=your_qdrant_url
QDRANT_API_KEY=your_qdrant_api_key
OPENAI_API_KEY=your_openai_api_key  # Or use ANTHROPIC_API_KEY
BETTER_AUTH_SECRET=your_auth_secret
```

### Frontend (.env)
```env
REACT_APP_API_BASE_URL=your_backend_url
```

## Troubleshooting

### Common Issues
1. **Database Connection**: Ensure Neon database is properly configured and accessible
2. **Vector Store**: Verify Qdrant is running and API key is correct
3. **API Keys**: Check all required API keys are set in environment variables
4. **CORS**: Verify backend allows frontend domain in CORS configuration

### Performance Tips
- Use caching for frequently accessed translations
- Optimize vector search with proper indexing
- Implement pagination for large datasets
- Monitor token usage to stay within free-tier limits