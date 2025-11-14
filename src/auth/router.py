from fastapi import APIRouter, HTTPException, Depends
from passlib.context import CryptContext
from src.core.database import get_db
from src.auth.models import User
from bson import ObjectId
from fastapi.security import OAuth2PasswordRequestForm
from datetime import datetime, timedelta
import jwt
from src.core.config import settings


router = APIRouter(prefix="/auth", tags=["Auth"])
pwd_context = CryptContext(schemes=["bcrypt"], deprecated="auto")

@router.post("/register")
async def register_user(username: str, email: str, password: str):
    db = get_db()
    if db["users"].find_one({"email": email}):
        raise HTTPException(status_code=400, detail="Email already registered")

    hashed_pw = pwd_context.hash(password)
    user = User(username=username, email=email, hashed_password=hashed_pw)
    db["users"].insert_one(user.dict())
    return {"message": "User registered successfully"}


@router.post("/login")
async def login(form_data: OAuth2PasswordRequestForm = Depends()):
    db = get_db()
    user = db["users"].find_one({"username": form_data.username})
    if not user:
        raise HTTPException(status_code=400, detail="User not found")

    if not pwd_context.verify(form_data.password, user["hashed_password"]):
        raise HTTPException(status_code=400, detail="Incorrect password")

    # создаём JWT токен
    payload = {
        "sub": user["username"],
        "role": user["role"],
        "exp": datetime.utcnow() + timedelta(hours=3)
    }
    token = jwt.encode(payload, settings.JWT_SECRET, algorithm=settings.JWT_ALG)
    return {"access_token": token, "token_type": "bearer"}
