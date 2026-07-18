# DTR System - Microservices Architecture

## Services
- **Auth** (Port 8001): Authentication & Authorization
- **Core** (Port 8002): Server & Template Management
- **Analytics** (Port 8003): Metrics & Dashboard
- **Notification** (Port 8004): Email & Push Notifications + WebSocket
- **Payment** (Port 8005): Stripe Integration
- **Gateway** (Port 8000): API Gateway & Routing

## Architecture
```
Client -> Gateway -> Services
              -> Auth (8001)
              -> Core (8002)
              -> Analytics (8003)
              -> Notification (8004)
              -> Payment (8005)
```

## Deployment
```bash
docker-compose up --build
```

## API Gateway Routes
- `GET /auth/health` -> Auth Service
- `GET /core/servers` -> Core Service
- `GET /analytics/metrics` -> Analytics Service
- `POST /payment/payments/intent` -> Payment Service
