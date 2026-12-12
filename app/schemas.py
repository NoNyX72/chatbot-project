from pydantic import BaseModel, Field

class UserRegister(BaseModel):
    username: str = Field(min_length=2)
    password: str = Field(min_length=6)

class UserLogin(BaseModel):
    username: str
    password: str

class Token(BaseModel):
    access_token: str
    token_type: str = "bearer"

class MessageIn(BaseModel):
    session_id: int
    text: str = Field(min_length=1)

class MessageOut(BaseModel):
    id: int
    sender: str
    text: str
    class Config:
        from_attributes = True

class SessionOut(BaseModel):
    id: int
    class Config:
        from_attributes = True

class ChatMessageOut(BaseModel):
    user_message: MessageOut
    bot_message: MessageOut