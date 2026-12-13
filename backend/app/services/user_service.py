import os
import uuid
from datetime import datetime, timedelta
from typing import Optional

from fastapi import Depends, HTTPException
from fastapi.security import OAuth2PasswordBearer
from jose import JWTError, jwt
from passlib.context import CryptContext

from app.db import get_db_session
from app.models.sqlalchemy import User
from app.schemas.user_schemas import LoginRequest, UserCreate, UserResponse

pwd_context = CryptContext(schemes=["bcrypt"], deprecated="auto")
SECRET_KEY = os.getenv("JWT_SECRET_KEY", "change-this-development-secret")
ALGORITHM = "HS256"
ACCESS_TOKEN_EXPIRE_MINUTES = 30
oauth2_scheme = OAuth2PasswordBearer(tokenUrl="/api/token")


class UserServices:
    @staticmethod
    def register(user_data: UserCreate) -> UserResponse:
        db = get_db_session()
        try:
            existing_user = db.query(User).filter(User.email == user_data.email).first()
            if existing_user:
                raise ValueError("Email already registered")

            hashed_password = pwd_context.hash(user_data.password)
            user_obj = User(
                email=user_data.email,
                first_name=user_data.first_name,
                last_name=user_data.last_name,
                hashed_password=hashed_password,
                salt="",
            )
            db.add(user_obj)
            db.commit()
            db.refresh(user_obj)
            return UserResponse(
                id=user_obj.uuid,
                email=user_obj.email,
                first_name=user_obj.first_name,
                last_name=user_obj.last_name,
                is_active=user_obj.is_active,
            )
        finally:
            db.close()

    @staticmethod
    def authenticate(login_request: LoginRequest) -> Optional[UserResponse]:
        db = get_db_session()
        try:
            user = db.query(User).filter(User.email == login_request.email).first()
            if not user or not pwd_context.verify(login_request.password, user.hashed_password):
                return None
            return UserResponse(
                id=user.uuid,
                email=user.email,
                first_name=user.first_name,
                last_name=user.last_name,
                is_active=user.is_active,
            )
        finally:
            db.close()

    @staticmethod
    def create_access_token(user_id: str, expires_delta: timedelta) -> str:
        expire = datetime.utcnow() + expires_delta
        return jwt.encode({"sub": user_id, "exp": expire}, SECRET_KEY, algorithm=ALGORITHM)

    @staticmethod
    def get_current_user(token: str = Depends(oauth2_scheme)) -> UserResponse:
        try:
            payload = jwt.decode(token, SECRET_KEY, algorithms=[ALGORITHM])
            user_id = payload.get("sub")
            if user_id is None:
                raise HTTPException(status_code=401, detail="Invalid token")
            uuid.UUID(user_id)
        except (JWTError, ValueError):
            raise HTTPException(status_code=401, detail="Invalid token")

        db = get_db_session()
        try:
            user = db.query(User).filter(User.uuid == user_id).first()
            if user is None:
                raise HTTPException(status_code=401, detail="Invalid token")
            return UserResponse(
                id=user.uuid,
                email=user.email,
                first_name=user.first_name,
                last_name=user.last_name,
                is_active=user.is_active,
            )
        finally:
            db.close()
