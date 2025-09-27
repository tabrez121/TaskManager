from pydantic import BaseModel, Field
from typing import Optional, List
from datetime import datetime

# User schemas
class UserCreate(BaseModel):
    username: str = Field(..., min_length=3, max_length=150)
    password: str = Field(..., min_length=6)
    role: Optional[str] = "user"

class UserOut(BaseModel):
    id: int
    username: str
    role: str
    created_at: datetime

    model_config = {"from_attributes": True}  # pydantic v2 orm_mode equivalent

# Auth
class Token(BaseModel):
    access_token: str
    token_type: str = "bearer"

class TokenData(BaseModel):
    username: Optional[str] = None

# Task schemas
class TaskCreate(BaseModel):
    title: str
    description: Optional[str] = None
    assignee_id: Optional[int] = None

class TaskUpdate(BaseModel):
    title: Optional[str] = None
    description: Optional[str] = None
    completed: Optional[bool] = None
    assignee_id: Optional[int] = None

class PaginatedUsers(BaseModel):
    items: List[UserOut]
    total: int    

class TaskOut(BaseModel):
    id: int
    title: str
    description: Optional[str]
    completed: bool
    creator_id: Optional[int]
    creator_name: Optional[str] = None   # NEW
    assignee_id: Optional[int]
    assignee_name: Optional[str] = None  # NEW
    created_at: datetime

    model_config = {"from_attributes": True}


class PaginatedTasks(BaseModel):
    items: List[TaskOut]
    total: int
