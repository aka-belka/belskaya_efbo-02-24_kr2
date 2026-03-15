from fastapi import FastAPI, Response, Cookie, HTTPException
from pydantic import BaseModel
import uuid

app=FastAPI()

class LoginData(BaseModel):
    username: str
    password: str

USERS_DATA = {"user123" : "password123"}
active_sessions = {}

@app.post("/login")
async def login(response: Response, login_data: LoginData):
    if login_data.username in USERS_DATA and USERS_DATA[login_data.username] == login_data.password:
        session_token = str(uuid.uuid4())
        active_sessions[session_token] = login_data.username
        response.set_cookie(key="session_token", value=session_token, httponly=True)
        return {"session_token": session_token}
    raise HTTPException(status_code=401, detail="Invalid credentials")

@app.get("/user")
async def get_user(session_token: str = Cookie(None)):
    if session_token in active_sessions:
        username=active_sessions[session_token]
        return {"username": username, "password": USERS_DATA[username]}
    raise HTTPException(status_code=401, detail="Unauthorized")