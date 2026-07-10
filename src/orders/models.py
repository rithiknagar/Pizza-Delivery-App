from sqlalchemy import Column, Integer, String, Boolean, ForeignKey, Enum as SQLEnum
from sqlalchemy.orm import relationship
from src.db.database import Base
from src.orders.enums import PizzaSize,OrderStatus

class Order(Base):
    __tablename__="order"

    id=Column(Integer,primary_key=True)
    quantity=Column(Integer)
    order_status=Column(SQLEnum(OrderStatus),default=OrderStatus.PENDING,nullable=False)
    pizza_size=Column(SQLEnum(PizzaSize))
    flavour=Column(String)
    user_id=Column(Integer,ForeignKey("user.id",ondelete="CASCADE"))
    
    user=relationship('User',back_populates='orders')

    def __repr__(self):
        return f"<Order {self.id}"