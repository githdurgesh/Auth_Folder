from sqlalchemy import Boolean, Column, Integer, String
from auth.database import Base
from auth.database import Base

class User(Base):
    __tablename__ = "users1"
    
    id = Column(Integer, primary_key=True, index=True)
    username = Column(String, unique=True, index=True)
    hashed_password = Column(String)
    is_active = Column(Boolean, default=True)