from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

app = FastAPI(title="DTR Analytics Service", version="1.0.0")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.get("/health")
def health():
    return {"status": "healthy", "service": "analytics"}

@app.get("/metrics")
def get_metrics():
    return {
        "cpu_usage": 45.2,
        "memory_usage": 62.1,
        "disk_usage": 78.5,
        "network_io": 1024.5,
        "timestamp": "2024-01-01T00:00:00Z"
    }

@app.get("/dashboard")
def get_dashboard():
    return {
        "total_servers": 12,
        "active_servers": 8,
        "total_deployments": 156,
        "failed_deployments": 3,
        "uptime_percentage": 99.9
    }

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8003)
