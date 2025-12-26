from fastapi import APIRouter, HTTPException, Depends
from typing import Dict, Any
from pydantic import BaseModel
from sqlalchemy.orm import Session
from ..services.user_service import UserService
from ..database import get_db
from ..utils.auth import create_access_token, get_password_hash, verify_password, Token
from ..api.dependencies import get_current_user
from datetime import timedelta
from ..models.user import User
import uuid

router = APIRouter()

# Pydantic models for request/response
class RegisterRequest(BaseModel):
    email: str
    name: str
    password: str
    background: str = None
    preferences: str = None

class LoginRequest(BaseModel):
    email: str
    password: str

class UpdateProfileRequest(BaseModel):
    background: str = None
    preferences: str = None

@router.post("/register", response_model=Token)
async def register(request: RegisterRequest, db: Session = Depends(get_db)):
    """Register a new user and return access token"""
    user_service = UserService(db)

    # Check if user already exists
    existing_user = user_service.get_user_by_email(request.email)
    if existing_user:
        raise HTTPException(status_code=400, detail="User with this email already exists")

    # Create new user
    user = user_service.create_user(
        email=request.email,
        name=request.name,
        password=request.password,
        background=request.background,
        preferences=request.preferences
    )

    # Create access token
    access_token_expires = timedelta(minutes=30)
    access_token = create_access_token(
        data={"sub": str(user.id)}, expires_delta=access_token_expires
    )

    return {
        "access_token": access_token,
        "token_type": "bearer"
    }

@router.post("/login", response_model=Token)
async def login(request: LoginRequest, db: Session = Depends(get_db)):
    """Authenticate user and return access token"""
    user_service = UserService(db)

    user = user_service.authenticate_user(request.email, request.password)
    if not user:
        raise HTTPException(status_code=401, detail="Invalid email or password")

    # Create access token
    access_token_expires = timedelta(minutes=30)
    access_token = create_access_token(
        data={"sub": str(user.id)}, expires_delta=access_token_expires
    )

    return {
        "access_token": access_token,
        "token_type": "bearer"
    }

@router.get("/profile")
async def get_profile(current_user: User = Depends(get_current_user)):
    """Get current user's profile information (requires authentication)"""
    return {
        "id": str(current_user.id),
        "email": current_user.email,
        "name": current_user.name,
        "background": current_user.background,
        "preferences": current_user.preferences
    }

@router.put("/profile")
async def update_profile(
    request: UpdateProfileRequest,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    """Update current user's profile information (requires authentication)"""
    user_service = UserService(db)

    updated_user = current_user

    # Update background if provided
    if request.background is not None:
        updated_user = user_service.update_user_background(str(current_user.id), request.background)
        if not updated_user:
            raise HTTPException(status_code=404, detail="User not found")

    # Update preferences if provided
    if request.preferences is not None:
        updated_user = user_service.update_user_preferences(str(current_user.id), request.preferences)
        if not updated_user:
            raise HTTPException(status_code=404, detail="User not found")

    return {
        "id": str(updated_user.id),
        "email": updated_user.email,
        "name": updated_user.name,
        "background": updated_user.background,
        "preferences": updated_user.preferences
    }