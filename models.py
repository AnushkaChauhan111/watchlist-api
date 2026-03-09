from sqlalchemy import Column, Integer, String, DateTime
from database import Base
from datetime import datetime

class User(Base):
    __tablename__ = "users"
    id = Column(Integer, primary_key = True, index = True)
    title = Column(String, nullable = False)
    url = Column(String, nullable = False)
    created_at = Column(DateTime, default = datetime.utcnow)