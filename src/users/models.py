from sqlalchemy import Column, Integer, String, DateTime, func
from src.utils.db import Base

class  UserModel(Base):
    __tablename__ = "user_details"

    id = Column(Integer, primary_key=True)
    name = Column(String, nullable=False)
    email = Column(String, nullable=False, unique=True, index=True)
    hash_password = Column(String, nullable=False)
    created_at = Column(DateTime(timezone=True), server_default=func.now(), nullable=False)