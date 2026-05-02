from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from app.core.config import settings
from app.db.mongodb import create_indexes
from app.routes.category_routes import router as category_router
from app.routes.product_routes import router as product_router
from app.routes.inquiry_routes import router as inquiry_router
from app.routes.order_routes import router as order_router

app = FastAPI(
    title=settings.APP_NAME,
    version="1.0.0",
    description="Python FastAPI backend with MongoDB for Technogym redesigned frontend"
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=[settings.FRONTEND_URL, "http://localhost:5173", "http://127.0.0.1:5173"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


@app.on_event("startup")
def startup_event():
    create_indexes()


@app.get("/api/health", tags=["Health"])
def health_check():
    return {
        "success": True,
        "message": "Technogym Python MongoDB backend is running"
    }


app.include_router(category_router, prefix="/api")
app.include_router(product_router, prefix="/api")
app.include_router(inquiry_router, prefix="/api")
app.include_router(order_router, prefix="/api")
