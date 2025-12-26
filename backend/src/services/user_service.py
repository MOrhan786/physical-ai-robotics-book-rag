from typing import List, Optional
from sqlalchemy.orm import Session
from ..models.user import User
from ..models.user_progress import UserProgress
import uuid
from passlib.context import CryptContext

pwd_context = CryptContext(schemes=["bcrypt"], deprecated="auto")

class UserService:
    def __init__(self, db_session: Session):
        self.db_session = db_session

    def create_user(self, email: str, name: str, password: str, background: Optional[str] = None, preferences: Optional[str] = None) -> User:
        """Create a new user with hashed password"""
        # Hash the password
        password_hash = pwd_context.hash(password)

        # Create user instance
        user = User(
            email=email,
            name=name,
            password_hash=password_hash,
            background=background,
            preferences=preferences
        )

        # Add to database
        self.db_session.add(user)
        self.db_session.commit()
        self.db_session.refresh(user)

        return user

    def get_user_by_email(self, email: str) -> Optional[User]:
        """Get a user by email"""
        return self.db_session.query(User).filter(User.email == email).first()

    def get_user_by_id(self, user_id: str) -> Optional[User]:
        """Get a user by ID"""
        return self.db_session.query(User).filter(User.id == user_id).first()

    def authenticate_user(self, email: str, password: str) -> Optional[User]:
        """Authenticate user with email and password"""
        user = self.get_user_by_email(email)
        if not user:
            return None

        if not pwd_context.verify(password, user.password_hash):
            return None

        return user

    def update_user_background(self, user_id: str, background: str) -> Optional[User]:
        """Update user's background information"""
        user = self.get_user_by_id(user_id)
        if user:
            user.background = background
            self.db_session.commit()
            self.db_session.refresh(user)
        return user

    def update_user_preferences(self, user_id: str, preferences: str) -> Optional[User]:
        """Update user's preferences"""
        user = self.get_user_by_id(user_id)
        if user:
            user.preferences = preferences
            self.db_session.commit()
            self.db_session.refresh(user)
        return user