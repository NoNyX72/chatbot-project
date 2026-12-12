from fastapi import APIRouter, HTTPException, Depends
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select
from datetime import datetime, timedelta, timezone
import jwt
from pwdlib import PasswordHash
from app.database import get_db
from app.models import User
from app.schemas import UserRegister, UserLogin, Token

router = APIRouter(prefix="/auth", tags=["Auth"])
password_hash = PasswordHash.recommended()
SECRET_KEY = "super-secret-key"
ALGORITHM = "HS256"

def get_password_hash(password: str) -> str:
    return password_hash.hash(password)

def verify_password(plain: str, hashed: str) -> bool:
    return password_hash.verify(plain, hashed)

@router.post("/register")
async def register(data: UserRegister, db: AsyncSession = Depends(get_db)):
    existing = await db.scalar(select(User).where(User.username == data.username))
    if existing:
        raise HTTPException(400, "Логин занят")
    user = User(username=data.username, hashed_password=get_password_hash(data.password))
    db.add(user)
    await db.commit()
    return {"message": "ok"}

@router.post("/login", response_model=Token)
async def login(data: UserLogin, db: AsyncSession = Depends(get_db)):
    user = await db.scalar(select(User).where(User.username == data.username))
    if not user or not verify_password(data.password, user.hashed_password):
        raise HTTPException(401, "Неверный логин или пароль")
    
    expire = datetime.now(timezone.utc) + timedelta(minutes=60)
    token = jwt.encode({"sub": str(user.id), "exp": expire}, SECRET_KEY, algorithm=ALGORITHM)
    return {"access_token": token}