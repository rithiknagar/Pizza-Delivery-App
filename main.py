from fastapi import FastAPI
from src.users.router import user_router
from src.db.database import Base, engine
from src.users.model import User
from src.orders.router import order_routes


app=FastAPI(title="Pizza Delivery App")
Base.metadata.create_all(engine)


app.include_router(user_router)
app.include_router(order_routes)
