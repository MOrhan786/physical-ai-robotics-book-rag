from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from .models.user import Base
from .models.chapter import Chapter
from .services.content_service import ContentService
import os
from dotenv import load_dotenv

load_dotenv()

# Database URL from environment
DATABASE_URL = os.getenv("DATABASE_URL")

# Create engine
engine = create_engine(DATABASE_URL)

# Create session maker
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

def init_db():
    """Initialize the database and create tables"""
    Base.metadata.create_all(bind=engine)

def populate_chapters():
    """Populate the database with textbook chapters"""
    db = SessionLocal()
    try:
        content_service = ContentService(db)

        # Check if chapters already exist
        existing_chapters_count = db.query(Chapter).count()

        if existing_chapters_count == 0:
            # Generate and save all 4 textbook chapters
            chapters = content_service.generate_all_chapters()
            print(f"Successfully created {len(chapters)} textbook chapters")
        else:
            print(f"Database already contains {existing_chapters_count} chapters, skipping population")
    finally:
        db.close()

if __name__ == "__main__":
    init_db()
    populate_chapters()
    print("Database initialization complete!")