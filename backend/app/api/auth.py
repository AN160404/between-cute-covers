from fastapi import APIRouter
from fastapi import HTTPException

from app.schemas.auth import SignUpRequest
from app.schemas.auth import LoginRequest

from app.services.supabase import supabase

router = APIRouter(
    prefix="/auth",
    tags=["Auth"]
)


@router.get("/health")
def auth_health():
    return {
        "message": "Auth Router Working"
    }


@router.post("/signup")
def signup(payload: SignUpRequest):
    try:
        result = supabase.auth.sign_up(
            {
                "email": payload.email,
                "password": payload.password
            }
        )

        return {
            "message": "User created",
            "user": result.user.id if result.user else None
        }

    except Exception as e:
        raise HTTPException(
            status_code=400,
            detail=str(e)
        )


@router.post("/login")
def login(payload: LoginRequest):
    try:
        result = supabase.auth.sign_in_with_password(
            {
                "email": payload.email,
                "password": payload.password
            }
        )

        return {
            "access_token": result.session.access_token,
            "refresh_token": result.session.refresh_token,
            "user_id": result.user.id
        }

    except Exception as e:
        raise HTTPException(
            status_code=400,
            detail=str(e)
        )