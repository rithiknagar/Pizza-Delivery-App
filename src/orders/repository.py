from src.orders.schema import PlaceOrder, UpdateOrder,UpdateStatus
from src.orders.models import Order
from sqlalchemy.orm import Session
from src.users.model import User
from fastapi import HTTPException

def placeorder(order:PlaceOrder, db:Session,curr_user :User):
    new_order=Order(
        quantity=order.quantity,
        pizza_size=order.pizza_size,
        flavour=order.flavour,
        user=curr_user 

    )
    db.add(new_order)
    db.commit()
    db.refresh(new_order)
    print(new_order.user)

    return new_order

def get_all_orders(db:Session):
    orders=db.query(Order).order_by(Order.id.desc()).all()
    return orders

def get_order_by_id(order_id:int,db:Session):
    order=db.query(Order).filter(Order.id==order_id).first()
    if not order :
        raise HTTPException(status_code=404,detail="Order Not found") 
    return order

def get_users_orders(db:Session,cur_user:User):
    orders=db.query(Order).filter(Order.user_id==cur_user.id).all()
    return orders

def get_user_order_by_id(order_id:int,db:Session,cur_user:User):
    order=db.query(Order).filter(Order.id==order_id,Order.user_id==cur_user.id).first()
    if not order :
        raise HTTPException(status_code=404,detail="Order Not found")
    return order

def update_user_order(body:UpdateOrder, order_id:int, db:Session,cur_user:User):
    order=db.query(Order).filter(Order.id==order_id,Order.user_id==cur_user.id).first()
    if not order:
        raise HTTPException(status_code=404, detail="Order not found")
    body=body.model_dump(exclude_unset=True)
    
    for key,value in body.items():
        setattr(order,key,value)

    db.commit()
    db.refresh(order)

    return order

def update_order_status(body:UpdateStatus, order_id:int, db:Session):
    order=db.query(Order).filter(Order.id==order_id).first()
    if not order:
        raise HTTPException(status_code=404, detail="Order not found")
    body=body.model_dump(exclude_unset=True)
    
    for key,value in body.items():
        setattr(order,key,value)

    db.commit()
    db.refresh(order)

    return order

def delete_order(order_id:int,db:Session,cur_user:User):
    order=db.query(Order).filter(Order.id==order_id, Order.user_id==cur_user.id).first()
    if not order:
        raise HTTPException(status_code=404,detail="Order Not Found")
    
    db.delete(order)
    db.commit()
    return None