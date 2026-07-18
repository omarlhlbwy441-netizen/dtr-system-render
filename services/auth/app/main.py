from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
import os

app = FastAPI(title="DTR Auth Service", version="1.0.0")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.get("/health")
def health():
    return {"status": "healthy", "service": "auth"}

@app.post("/auth/register")
def register(user_data: dict):
    return {"message": "User registered", "user_id": "usr_123"}

@app.post("/auth/login")
def login(credentials: dict):
    return {"access_token": "jwt_token_here", "token_type": "bearer"}

@app.get("/auth/me")
def get_me():
    return {"id": "usr_123", "email": "user@example.com", "role": "admin"}

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8001)
