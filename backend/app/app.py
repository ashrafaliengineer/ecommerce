import os
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from app.routers.product_router import product_router
from app.routers.cart_router import cart_router
from app.routers.support_router import support_router
from app.routers.auth_router import router as auth_router

from app.db import create_tables
from app.models.sqlalchemy import *

from fastapi_pagination import Page, add_pagination, paginate

description = """
Ashraf Store API.

Provides product catalog, cart, support ticket, and user authentication operations.
"""
app = FastAPI(title="Ashraf Store API", description=description,
              summary="The backend for Ashraf Store",
              contact={
                  "name": "Ashraf",
                  "url": "https://github.com/ashrafaliengineer/ecommerce",
              },
              root_path="/api")


# User_Service.create_user(
#     {"username": "user", "hashed_password": "password", "is_active": False})

app.add_middleware(
    CORSMiddleware,
    allow_origins=[origin.strip() for origin in os.getenv("CORS_ORIGINS", "http://localhost").split(",")],
    allow_credentials=False,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(product_router)
app.include_router(cart_router)
app.include_router(support_router)
app.include_router(auth_router)
add_pagination(app)

create_tables()

@app.get("/")
async def root():
    return {"message": "Hello, world!"}
