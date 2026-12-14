from fastapi import APIRouter, Depends, HTTPException, status
from fastapi.security import OAuth2PasswordRequestForm
from sqlalchemy.orm import Session
from app.schemas.user import Token, UserCreate, UserResponse
from app.crud.user import create_user, get_user_by_username
from app.services.auth_service import login_service
from app.utils.dependencies import get_db

router = APIRouter()

@router.post("/token", response_model=Token)
def login_for_access_token(form_data: OAuth2PasswordRequestForm = Depends(), db: Session = Depends(get_db)):
    access_token = login_service(db, form_data.username, form_data.password)
    return {"access_token": access_token, "token_type": "bearer"}

@router.post("/create_user/", response_model=UserResponse)
def create_user_endpoint(user: UserCreate, db: Session = Depends(get_db)):
    db_user = get_user_by_username(db, user.username)
    if db_user:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Username already registered"
        )
    new_user = create_user(db=db, user=user)
    return UserResponse.from_orm(new_user)