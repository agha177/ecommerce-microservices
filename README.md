# 🛒 E-Commerce Microservices Backend

A production-style microservices backend built with Python Flask, MongoDB, Nginx, and Docker.

## 🏗️ Architecture
Client Request
↓
Nginx (API Gateway) — Port 80
├── /users    → Users Service (Flask) → users-db (MongoDB)
├── /products → Products Service (Flask) → products-db (MongoDB)
└── /orders   → Orders Service (Flask) → orders-db (MongoDB)

Each service is fully independent with its own database, Dockerfile, and codebase.

## 🚀 Tech Stack

| Technology | Purpose |
|---|---|
| Python Flask | REST API framework |
| MongoDB | Database (one per service) |
| Nginx | API Gateway / reverse proxy |
| Docker | Containerization |
| Docker Compose | Multi-container orchestration |

## 📁 Project Structure
ecommerce-microservices/
├── users-service/
│   ├── app.py
│   ├── Dockerfile
│   └── requirements.txt
├── products-service/
│   ├── app.py
│   ├── Dockerfile
│   └── requirements.txt
├── orders-service/
│   ├── app.py
│   ├── Dockerfile
│   └── requirements.txt
├── nginx/
│   └── nginx.conf
├── docker-compose.yml
└── README.md

## ⚙️ Running Locally

**Prerequisites:** Docker and Docker Compose installed.

```bash
git clone https://github.com/agha177/ecommerce-microservices.git
cd ecommerce-microservices
docker compose up --build
```

All services will be available at `http://localhost`.

## 📡 API Endpoints

### Users Service
| Method | Endpoint | Description |
|---|---|---|
| GET | /users/health | Health check |
| POST | /users | Create a user |
| GET | /users | Get all users |
| GET | /users/:id | Get user by ID |
| DELETE | /users/:id | Delete a user |

### Products Service
| Method | Endpoint | Description |
|---|---|---|
| GET | /products/health | Health check |
| POST | /products | Create a product |
| GET | /products | Get all products |
| GET | /products/:id | Get product by ID |
| PUT | /products/:id | Update product |
| DELETE | /products/:id | Delete a product |

### Orders Service
| Method | Endpoint | Description |
|---|---|---|
| GET | /orders/health | Health check |
| POST | /orders | Create an order |
| GET | /orders | Get all orders |
| GET | /orders/:id | Get order by ID |

## 🧪 Example Usage

**Create a user:**
```bash
curl -X POST http://localhost/users \
  -H "Content-Type: application/json" \
  -d '{"name": "Ahmed", "email": "ahmed@test.com"}'
```

**Create a product:**
```bash
curl -X POST http://localhost/products \
  -H "Content-Type: application/json" \
  -d '{"name": "Laptop", "price": 999, "stock": 10}'
```

**Place an order:**
```bash
curl -X POST http://localhost/orders \
  -H "Content-Type: application/json" \
  -d '{"user_id": "<user_id>", "product_id": "<product_id>", "quantity": 2}'
```

## 🔑 Key Concepts Demonstrated

- **Microservices Architecture** — independent services with separate databases
- **API Gateway Pattern** — single entry point via Nginx
- **Inter-service Communication** — orders service calls users and products services
- **Containerization** — every service runs in its own Docker container
- **Data Isolation** — each service owns its own MongoDB database
- **Docker Networking** — containers communicate using container names
