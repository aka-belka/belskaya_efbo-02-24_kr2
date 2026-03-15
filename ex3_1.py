from fastapi import FastAPI
from pydantic import BaseModel, Field, EmailStr

app= FastAPI()

class UserCreate(BaseModel):
    name: str = Field(..., min_length=1)
    email: EmailStr = Field(...)
    age: int = Field(None, ge=1)
    is_subscribed: bool = Field(False)

@app.post("/create_user", response_model=UserCreate)
async def create_user(user: UserCreate):
    return user