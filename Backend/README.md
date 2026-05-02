# Technogym Backend - Python + FastAPI + MongoDB

## 1. Create virtual environment

```bash
python3 -m venv venv
source venv/bin/activate
```

## 2. Install dependencies

```bash
pip install -r requirements.txt
```

## 3. Create `.env`

```bash
cp .env.example .env
```

## 4. Start MongoDB

Local service:

```bash
sudo systemctl start mongod
sudo systemctl status mongod
```

Docker option:

```bash
docker run -d --name technogym-mongo -p 27017:27017 mongo:7
```

## 5. Seed sample data

```bash
python -m app.seed.seed_data
```

## 6. Run backend

```bash
uvicorn app.main:app --host 0.0.0.0 --port 5000 --reload
```

Backend URL:

```text
http://localhost:5000
```

Swagger API Docs:

```text
http://localhost:5000/docs
```

## API Endpoints

### Health

```http
GET /api/health
```

### Products

```http
GET /api/products
GET /api/products/{slug}
POST /api/products
PUT /api/products/{id}
DELETE /api/products/{id}
```

Query examples:

```http
GET /api/products?category=Treadmills
GET /api/products?search=bike
GET /api/products?featured=true
```

### Categories

```http
GET /api/categories
GET /api/categories/{slug}
POST /api/categories
```

### Inquiries / Consultation

```http
POST /api/inquiries
GET /api/inquiries
PATCH /api/inquiries/{id}/status
```

### Orders

```http
POST /api/orders
GET /api/orders
GET /api/orders/{id}
PATCH /api/orders/{id}/status
```

## Frontend Integration

Frontend `.env`:

```env
VITE_API_BASE_URL=http://localhost:5000/api
```
