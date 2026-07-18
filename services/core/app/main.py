from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

app = FastAPI(title="DTR Core Service", version="1.0.0")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.get("/health")
def health():
    return {"status": "healthy", "service": "core"}

@app.get("/servers")
def get_servers():
    return [
        {"id": "srv_1", "name": "Server 1", "status": "running", "type": "nodejs"},
        {"id": "srv_2", "name": "Server 2", "status": "stopped", "type": "python"},
    ]

@app.post("/servers")
def create_server(server_data: dict):
    return {"id": "srv_new", "name": server_data.get("name"), "status": "pending"}

@app.get("/templates")
def get_templates():
    return [
        {"id": "tmp_1", "name": "Node.js + PM2", "type": "nodejs"},
        {"id": "tmp_2", "name": "Python FastAPI", "type": "python"},
        {"id": "tmp_3", "name": "Docker Compose", "type": "docker"},
    ]

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8002)
