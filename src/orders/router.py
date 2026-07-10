from fastapi import APIRouter, Depends,status
from src.orders.schema import PlaceOrder,ResponseOrder,OrderPlacedResponse,UpdateOrder,UpdateStatus
from sqlalchemy.orm import Session
from src.db.session import get_db
from src.orders.repository import placeorder,get_all_orders,get_order_by_id,get_users_orders,get_user_order_by_id, update_user_order,update_order_status, delete_order
from src.utils.auth import verify_token,is_admin
from typing import List

order_routes=APIRouter(prefix="/order",tags=["Order"])

@order_routes.post("/place_order",status_code=status.HTTP_201_CREATED,response_model=OrderPlacedResponse)
def make_order(order:PlaceOrder,db:Session=Depends(get_db),curr_user=Depends(verify_token) ):
    return placeorder(order,db,curr_user)

@order_routes.get("/orders",status_code=status.HTTP_200_OK,response_model=List[OrderPlacedResponse])
def fetch_all_orders(db:Session=Depends(get_db),is_user_allowed=Depends(is_admin)):
    return get_all_orders(db) 

@order_routes.get("/{id}",status_code=status.HTTP_200_OK )
def fetch_order_by_id(id:int,db:Session=Depends(get_db),user=Depends(is_admin)):
    return get_order_by_id(id,db)

@order_routes.get("/user/orders",status_code=status.HTTP_200_OK,response_model=List[ResponseOrder])
def fetch_user_orders(db:Session=Depends(get_db),user=Depends(verify_token)):
    return get_users_orders(db,user)

@order_routes.get("/user/order/{id}",status_code=status.HTTP_200_OK,response_model=ResponseOrder)
def fetch_user_order_by_id(id:int,db:Session=Depends(get_db),user=Depends(verify_token)):
    return get_user_order_by_id(id,db,user)

@order_routes.put("/update/order/{id}",status_code=status.HTTP_201_CREATED,response_model=ResponseOrder)
def update_order(body:UpdateOrder,id:int,db:Session=Depends(get_db),user=Depends(verify_token)):
    return update_user_order(body,id,db,user)

@order_routes.patch("/update/status/{id}",status_code=status.HTTP_201_CREATED)
def update_status(body:UpdateStatus,id:int,db:Session=Depends(get_db),user=Depends(is_admin)):
    return update_order_status(body,id,db)

@order_routes.delete("/delete/{id}",status_code=status.HTTP_204_NO_CONTENT)
def delete_an_order(id:int,db:Session=Depends(get_db),user:Session=Depends(verify_token)):
    print(user)
    return delete_order(id,db,user)