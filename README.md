# AI-Native Textbook for Physical AI & Humanoid Robotics

A fully AI-native, interactive, intelligent textbook for Physical AI & Humanoid Robotics with RAG chatbot, user authentication, personalization features, and Urdu translation.

## Project Overview

This project implements a comprehensive AI-powered educational platform with:

- **4 Interactive Textbook Chapters**: Covering ROS 2, Digital Twins, AI-Robot Brains, and Vision-Language-Action systems
- **AI Q&A System**: Powered by RAG (Retrieval-Augmented Generation) for textbook content
- **User Authentication**: Registration, login, and profile management
- **Progress Tracking**: Monitor user learning progress through chapters
- **Personalization**: Content adaptation based on user background and preferences
- **Urdu Translation**: One-click translation of content to Urdu
- **Mobile-Friendly UI**: Responsive design for learning on any device

## Architecture

The application is built with a multi-service architecture:

- **Backend**: FastAPI server with PostgreSQL database
- **RAG System**: Qdrant vector store with embedding services
- **Frontend**: Docusaurus-based textbook interface with chat functionality
- **AI Agents**: Specialized agents for translation, personalization, and content generation

## Quick Start

### Prerequisites

- Python 3.8+
- Node.js 18+
- Access to Qdrant cloud (free tier available)
- PostgreSQL database (Neon recommended for free tier)

### Setup

1. **Clone the repository**
   ```bash
   git clone <repository-url>
   cd ai-textbook
   ```

2. **Set up Backend**
   ```bash
   cd backend
   pip install -r requirements.txt
   ```

3. **Set up Environment Variables**
   Create `.env` files in each service with your credentials:

   **Backend (.env)**:
   ```
   DATABASE_URL=postgresql://username:password@localhost/dbname
   QDRANT_URL=https://your-qdrant-cluster-url
   QDRANT_API_KEY=your-qdrant-api-key
   QDRANT_COLLECTION_NAME=rag-chatbot
   OPENROUTER_API_KEY=your-openrouter-api-key
   ```

4. **Set up Frontend**
   ```bash
   cd ../website
   npm install
   ```

5. **Set up RAG Service**
   ```bash
   cd ../rag
   pip install -r requirements.txt
   ```

6. **Run the Application**
   - Start backend: `cd backend && python run.py`
   - Start frontend: `cd website && npm start`

## Features

### Textbook Content
- 4 comprehensive chapters covering essential Physical AI & Robotics concepts
- Interactive navigation and search
- Section-based content organization

### AI Q&A
- Ask questions about textbook content
- Get accurate, sourced answers from the RAG system
- Confidence scoring for answer quality

### Personalization
- Content adaptation based on user background
- Reading time estimates
- Personalized chapter recommendations

### Progress Tracking
- Track completion status for each chapter
- Monitor learning progress over time
- Save reading position

### Translation
- One-click Urdu translation
- Translation caching for performance
- Preserves content formatting

## API Endpoints

### Authentication
- `POST /auth/register` - Register new user
- `POST /auth/login` - User login
- `GET /auth/profile/{user_id}` - Get user profile
- `PUT /auth/profile/{user_id}` - Update user profile

### Chapters
- `GET /chapters/` - Get all chapters
- `GET /chapters/{id}` - Get specific chapter
- `GET /chapters/{id}/personalized?user_id={user_id}` - Get personalized chapter

### Chat
- `POST /chat/` - Ask questions about textbook content

### Progress
- `GET /progress/user/{user_id}` - Get user progress
- `GET /progress/user/{user_id}/chapter/{chapter_id}` - Get progress for specific chapter
- `POST /progress/update` - Update progress
- `GET /progress/user/{user_id}/completed` - Get completed chapters

### Translation
- `POST /translation/{chapter_id}` - Translate chapter content

## Deployment

### Frontend (Vercel)
1. Connect your GitHub repository to Vercel
2. Set build command to `npm run build`
3. Set output directory to `build`

### Backend (Railway)
1. Create new Railway project
2. Connect to your repository
3. Add environment variables
4. Deploy

## Technologies Used

- **Backend**: FastAPI, PostgreSQL, SQLAlchemy
- **Frontend**: Docusaurus, React, CSS Modules
- **AI/ML**: Sentence Transformers, Qdrant, OpenRouter
- **Authentication**: Custom auth system
- **Database**: Neon PostgreSQL (free tier)
- **Vector Store**: Qdrant Cloud (free tier)

## Free Tier Usage

This application is designed to work on free tiers:
- Neon PostgreSQL: Generous free tier
- Qdrant Cloud: Free tier available
- Frontend: Deployable on Vercel free tier
- Backend: Deployable on Railway free tier

## Development

### Running Locally

1. **Backend**:
   ```bash
   cd backend
   python run.py
   ```

2. **Frontend**:
   ```bash
   cd website
   npm start
   ```

### Project Structure

```
ai-textbook/
├── backend/          # FastAPI backend
├── website/          # Docusaurus frontend
├── rag/             # RAG system
├── agents/          # AI agents
├── specs/           # Project specifications
└── docs/            # Documentation
```

## Contributing

1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Add tests if applicable
5. Submit a pull request

## License

[Specify your license here]

## Support

For support, please open an issue in the GitHub repository.