from fastapi import FastAPI, Header, HTTPException
import re
app = FastAPI()

@app.get("/headers")
async def get_headers(user_agent: str = Header(None), accept_language: str=Header(None)):
    if not user_agent:
        raise HTTPException(status_code=400, detail="Missing User-Agent header")
    if not accept_language:
        raise HTTPException(status_code=400, detail="Missing Accept-Language header")
    pattern = r'^[a-zA-Z\-]+(?:;q=\d\.\d)?(?:,[a-zA-Z\-]+(?:;q=\d\.\d)?)*$'
    if not re.match(pattern, accept_language):
        raise HTTPException(status_code=400, detail="Invalid Accept-Language format")
    return {"User-Agent": user_agent, "Accept-Language": accept_language}