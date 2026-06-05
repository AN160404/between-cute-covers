from fastapi import FastAPI

from app.config import settings

from app.api.books import router as books_router
from app.api.auth import router as auth_router

app = FastAPI(
    title=settings.APP_NAME,
    version="0.1.0"
)

app.include_router(books_router)
app.include_router(auth_router)


@app.get("/")
def home():
    return {
        "message": f"{settings.APP_NAME} API Running"
    }