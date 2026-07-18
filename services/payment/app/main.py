from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

app = FastAPI(title="DTR Payment Service", version="1.0.0")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.get("/health")
def health():
    return {"status": "healthy", "service": "payment"}

@app.post("/payments/intent")
def create_payment_intent(data: dict):
    return {
        "client_secret": "pi_123_secret",
        "amount": data.get("amount"),
        "currency": data.get("currency", "usd")
    }

@app.get("/payments/history")
def get_payment_history():
    return [
        {"id": "pay_1", "amount": 29.00, "status": "completed", "date": "2024-01-01"},
        {"id": "pay_2", "amount": 99.00, "status": "completed", "date": "2024-01-15"},
    ]

@app.post("/subscriptions")
def create_subscription(data: dict):
    return {"subscription_id": "sub_123", "status": "active", "plan": data.get("plan")}

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8005)
