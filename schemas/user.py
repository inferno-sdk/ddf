from datetime import datetime

from pydantic import BaseModel, Field

class User(BaseModel):
    id: int
    username: str = Field(max_length=100, min_length=2)
    created_at: datetime

class UserCreate(BaseModel):
    username: str = Field(max_length=100, min_length=2)
