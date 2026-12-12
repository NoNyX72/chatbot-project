from fastapi import APIRouter, HTTPException, Depends, Header
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select
import jwt
from app.database import get_db
from app.models import Session, Message, User
from app.schemas import MessageIn, SessionOut, ChatMessageOut
from app.bot import get_bot_response

router = APIRouter(prefix="/chat", tags=["Chat"])
SECRET_KEY = "super-secret-key"

async def get_current_user(authorization: str = Header(None), db: AsyncSession = Depends(get_db)) -> User:
    if not authorization or not authorization.startswith("Bearer "):
        raise HTTPException(401, "Требуется авторизация")
    token = authorization.split(" ")[1]
    try:
        payload = jwt.decode(token, SECRET_KEY, algorithms=["HS256"])
        user_id = int(payload["sub"])
    except:
        raise HTTPException(401, "Невалидный токен")
    user = await db.get(User, user_id)
    if not user:
        raise HTTPException(401, "Пользователь не найден")
    return user

@router.post("/session", response_model=SessionOut)
async def create_session(db: AsyncSession = Depends(get_db), current_user: User = Depends(get_current_user)):
    session = Session(user_id=current_user.id)
    db.add(session)
    await db.commit()
    await db.refresh(session)
    return session

@router.post("/message", response_model=ChatMessageOut)
async def send_message(data: MessageIn, db: AsyncSession = Depends(get_db), current_user: User = Depends(get_current_user)):
    session = await db.get(Session, data.session_id)
    
    if not session:
        session = Session(user_id=current_user.id)
        db.add(session)
        await db.commit()
        await db.refresh(session)
    
    user_msg = Message(session_id=session.id, sender="user", text=data.text)
    bot_msg = Message(session_id=session.id, sender="bot", text=get_bot_response(data.text))
    
    db.add(user_msg)
    db.add(bot_msg)
    await db.commit()
    await db.refresh(user_msg)
    await db.refresh(bot_msg)
    
    return {"user_message": user_msg, "bot_message": bot_msg}