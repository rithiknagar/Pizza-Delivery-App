from pydantic import BaseModel,ConfigDict
from src.orders.enums import PizzaSize,OrderStatus


class PlaceOrder(BaseModel):
    quantity: int
    pizza_size:PizzaSize
    flavour :str

class UpdateOrder(BaseModel):
    quantity: int| None = None
    pizza_size:PizzaSize | None = None
    flavour :str| None = None

class UpdateStatus(BaseModel):
    order_status : OrderStatus

class UserInfo(BaseModel):
    id:int
    username:str
    email:str

class ResponseOrder(BaseModel):
    id:int
    quantity: int
    flavour :str
    pizza_size:PizzaSize
    order_status:OrderStatus
 

    model_config=ConfigDict(from_attributes=True)

class OrderPlacedResponse(BaseModel):
    id:int
    quantity: int
    pizza_size:PizzaSize
    flavour :str
    order_status:OrderStatus
    user: UserInfo| None

    model_config=ConfigDict(from_attributes=True)