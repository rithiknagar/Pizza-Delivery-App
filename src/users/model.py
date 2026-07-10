from sqlalchemy import Column, String, Integer, Boolean
from src.db.database import Base
from sqlalchemy.orm import relationship

class User(Base):
    __tablename__="user"

    id= Column(Integer, primary_key=True)
    username=Column(String,unique=True)
    email=Column(String,unique=True,nullable=False)
    hash_password=Column(String,nullable=False)
    is_active=Column(Boolean,default=False)
    is_staff=Column(Boolean,default=False)

    orders = relationship("Order", back_populates="user")

    def __repr__(self):
        return f"<User {self.username}"
    