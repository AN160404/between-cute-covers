from fastapi import APIRouter

router = APIRouter(
    prefix="/books",
    tags=["Books"]
)


@router.get("/")
def get_books():
    return [
        {
            "title": "The Love Hypothesis",
            "author": "Ali Hazelwood",
            "status": "Finished"
        }
    ]