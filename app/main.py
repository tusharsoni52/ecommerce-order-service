from fastapi import FastAPI

from app.api.order import router as order_router
from app.config import settings
from app.db.database import Base, engine
from app.models.order import Order

Base.metadata.create_all(bind=engine)

app = FastAPI(
    title=settings.APP_NAME,
    version=settings.APP_VERSION
)

app.include_router(order_router)


@app.get("/health")
def health():
    return {
        "status": "UP",
        "service": "order-service"
    }