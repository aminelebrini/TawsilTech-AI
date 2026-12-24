from fastapi import APIRouter, Depends, status
from sqlalchemy.orm import Session
from app.core.database import get_db
from app.modules.user.dependencies import get_current_user
from app.modules.user.service import UserService
from app.modules.user.schemas import RegisterRequest, UserResponse , TokenResponse , LoginRequest
from app.modules.user.repository import UserRepository
from app.modules.user.mapper import to_user_response

router = APIRouter(prefix="/auth", tags=["Auth"])

def get_user_service(db: Session = Depends(get_db)):
    user_repository = UserRepository(db)
    return UserService(user_repository)

@router.post("/register", response_model=UserResponse, status_code=status.HTTP_201_CREATED)
def register(payload: RegisterRequest, service: UserService = Depends(get_user_service)):
    user = service.create_user(payload)
    return to_user_response(user)

@router.post("/login", response_model=TokenResponse)
def login(payload: LoginRequest, service: UserService = Depends(get_user_service)):
    return service.login(payload)

@router.get("/me", response_model=UserResponse)
def me(current_user: UserResponse = Depends(get_current_user)):
    return to_user_response(current_user)
