from fastapi import HTTPException, status
from sqlalchemy.orm import Session
from src.users.models import UserModel
from src.users.dtos import UserSchema, LoginSchema
from src.utils.settings import settings
import jwt
from jwt.exceptions import InvalidTokenError
from pwdlib import PasswordHash
from datetime import datetime, timedelta, timezone


password_hash = PasswordHash.recommended()

def get_password_hash(password):
    return password_hash.hash(password)

def verify_password(plain_password, hashed_password):
    return password_hash.verify(plain_password, hashed_password)

# REGISTER
def register(body:UserSchema, db:Session):

    clean_email = body.email.lower().strip()

    is_user_email = db.query(UserModel).filter(UserModel.email == clean_email).first()

    if is_user_email:
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail="Email already registered")

    hash_password = get_password_hash(body.password)


    new_user = UserModel(
        name = body.name.strip(),
        email = clean_email,
        hash_password = hash_password
    )

    db.add(new_user)
    db.commit()
    db.refresh(new_user)

    return new_user


# LOGIN
def login_user(body:LoginSchema, db:Session):

    clean_email = body.email.lower().strip()
    
    user_email = db.query(UserModel).filter(UserModel.email == clean_email).first()

    if not user_email or not verify_password(body.password, user_email.hash_password):
        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED,detail="Invalid email or password.")

    exp_time = datetime.now(timezone.utc) + timedelta(minutes=settings.ACCESS_TOKEN_EXPIRE_MINUTES)

    token = jwt.encode({"sub": str(user_email.id), "exp":exp_time}, settings.SECRET_KEY, settings.ALGORITHM)

    return {"token":token}
