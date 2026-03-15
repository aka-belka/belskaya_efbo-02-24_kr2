from fastapi import FastAPI, Header, HTTPException, Response
from pydantic import BaseModel, field_validator, ValidationError
from datetime import datetime
from typing import Annotated
import re

app = FastAPI()

class CommonHeaders(BaseModel):
    user_agent: str
    accept_language: str

    @field_validator('accept_language')
    def validate_accept_language(cls, value):
        pattern = r'^[a-zA-Z\-]+(?:;q=\d\.\d)?(?:,[a-zA-Z\-]+(?:;q=\d\.\d)?)*$'
        if not re.match(pattern, value):
            raise ValueError('Invalid Accept-Language format')
        return value

@app.get("/headers")
async def get_headers(common_headers: Annotated[CommonHeaders, Header()]):
    return {"User-Agent": common_headers.user_agent, "Accept-Language": common_headers.accept_language}

@app.get("/info")
async def get_info(common_headers: Annotated[CommonHeaders, Header()], response: Response = None):
    response.headers["X-Server-Time"] = datetime.now().strftime("%Y-%m-%dT%H:%M:%S")
    return {
        "message": "Добро пожаловать! Ваши заголовки успешно обработаны.",
        "headers": {
            "User-Agent": common_headers.user_agent,
            "Accept-Language": common_headers.accept_language
        }
    }