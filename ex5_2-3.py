from fastapi import FastAPI, Response, Cookie, HTTPException
from pydantic import BaseModel
import uuid, itsdangerous, time

app=FastAPI()

SECRET_KEY = "mysecretkey"
signer = itsdangerous.TimestampSigner(SECRET_KEY)

class LoginData(BaseModel):
    username: str
    password: str

USERS_DATA = {"user123" : "password123"}
active_sessions = {}

@app.post("/login")
async def login(response: Response, login_data: LoginData):
    if login_data.username in USERS_DATA and USERS_DATA[login_data.username] == login_data.password:
        user_id = str(uuid.uuid4())
        active_sessions[user_id] = login_data.username
        timestamp = int(time.time())
        session_token=signer.sign(f"{user_id}.{timestamp}").decode('utf-8')
        response.set_cookie(key="session_token", value=session_token, httponly=True, max_age=300)
        return {"session_token": session_token}
    raise HTTPException(status_code=401, detail="Invalid credentials")

@app.get("/profile")
async def get_user(response: Response, session_token: str = Cookie(None)):
    if not session_token:
        raise HTTPException(status_code=401, detail="Unauthorized")

    try:
        data=signer.unsign(session_token).decode('utf-8')
        user_id, timestamp=data.split(".")
    except itsdangerous.BadSignature:
        raise HTTPException(status_code=401, detail="Invalid session")

    if user_id not in active_sessions:
        raise HTTPException(status_code=401, detail="Invalid session")

    time_now=time.time()
    difference = time_now - int(timestamp)

    if difference > 300:
        raise HTTPException(status_code=401, detail="Session expired")
    if difference >= 180:
        session_token=signer.sign(f"{user_id}.{time_now}").decode('utf-8')
        response.set_cookie(key="session_token", value=session_token, httponly=True, max_age=300)

    username=active_sessions[user_id]
    return {"username": username, "password": USERS_DATA[username]}