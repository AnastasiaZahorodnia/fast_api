from pydantic import BaseModel, EmailStr, Field
from typing import Optional

class User(BaseModel):
    id: Optional[str] = None
    username: str = Field(..., min_length=3)
    email: EmailStr
    hashed_password: str
    role: str = "manager"  # по умолчанию обычный менеджер
